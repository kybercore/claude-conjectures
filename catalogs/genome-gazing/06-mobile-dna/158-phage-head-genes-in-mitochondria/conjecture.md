---
id: 158
title: "The mitochondria of some truffles and morels may have acquired capsid genes from tailed bacteriophages"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Phages", "Fungi", "Mobile elements", "Horizontal transfer", "Organelles and symbiosis", "Gene evolution", "Soil", "Phages and archaeal viruses", "Mobile genetic elements", "Horizontal gene transfer", "Gene gain and loss", "Gene transfer", "Mitochondria", "Domesticated genes", "Evolutionary genomics", "Virology", "horizontal gene transfer", "mitochondrial DNA", "bacteriophage head genes", "Microbes", "Evolution", "Genes and RNA", "DNA reads", "Genomes", "Structures", "RNA reads"]
related: [254, 239, 321, 67]
version: 1
released_at: "2026-12-17T16:20:35Z"
source: "https://conjectures.claude.com/genome-gazing/158"
---

# 158. The mitochondria of some truffles and morels may have acquired capsid genes from tailed bacteriophages

## Teaser

Long reads place phage capsid genes inside two fungal mitochondrial genomes, and related genes occur in *Moeniiplasma*, a bacterium that lives within other fungi.

## Significance if true

Tailed phages use head genes to build a capsid and fill it with DNA. Mitochondria usually lack such genes, yet some truffles and morels carry them in their mitochondrial DNA. If the conjecture is correct, these exceptions would reflect repeated gene transfer from a phage of a bacterium that lives inside fungi. Because this bacterium and these mitochondria share a variant genetic code, the genes would remain translatable. Thus, long after evolving from bacteria, some mitochondria could still acquire genes from bacterial viruses.

## Summary

Besides hosting mitoviruses and plasmids [1][2][3], mitochondria can incorporate foreign DNA [4], some of it known or suspected to be viral [5][6][7][8][9]. Public long-read data from one truffle and one morel now show that such foreign DNA can include the head genes (capsid, portal, and packaging ATPase) of a tailed phage. The mitochondrial genomes of both fungi contain an intact capsid gene, and in the morel, 124 reads crossed the entire phage insert and continued into mitochondrial DNA on each side (Fig. 1a, b). The phage genes also occur in related fungal species, and a search of prokaryote genomes found close matches only in *Moeniiplasma*, a bacterium that lives inside other fungi. In phylogenetic trees, head proteins from several fungi branched at four separate positions among their bacterial counterparts, instead of forming the single clade expected from one transfer (Fig. 1c). Truffle and morel mitochondria may thus have acquired head genes more than once from a phage of *Moeniiplasma*.

![A typical mitochondrion lacks the phage head genes drawn in morel and truffle mitochondrial DNA, dashed arrows propose repeated transfer from a phage of the bacterium Moeniiplasma, and bars show 124 morel and at least 36 truffle reads with the insert against none without it, and four separate fungal branches in the capsid and portal trees against the one expected from a single transfer.](figures/figure.svg)

**Fig. 1.** Some morel and truffle mitochondria carry phage head genes, possibly acquired repeatedly from a phage of *Moeniiplasma*, an endobacterium of other fungi. (a) Unlike typical mitochondrial DNA, morel (strain 2015-Win8) and truffle mitochondrial DNA contains inserts with head genes (capsid, portal and, in the morel, packaging ATPase). Solid outlines mark observations, and dashed lines mark proposals or expectations. Gene order and sizes are arbitrary, and arrows do not count transfers. (b) In the morel, 124 long DNA reads span the insert. In the truffle, at least 36 join the insert to mitochondrial DNA, and 7 span the insert. No read from either fungus shows the site without its insert (contamination control); such reads would be expected if the head genes were contaminants. (c) In trees of 28 capsid and 25 portal proteins, fungal copies (morels not included) branch at four separate positions among bacterial copies, rather than forming the single clade expected from one transfer (*P* < 0.005 for each tree).

## Outcome

_None._

## Evidence

### E1. Sequence profiles and predicted structures identify the head genes of a tailed phage (capsid, portal, and packaging ATPase) in truffles and their relatives.

Candidate head proteins from three truffles (*Picoa*, *Terfezia boudieri*, and *Tuber shii*) and the false morel *Gyromitra* resembled phage proteins in sequence. The *Gyromitra* capsid protein matched the Pfam capsid family of the tailed phage phi29 (E = 4 × 10⁻²⁹). Similarly, the portals and packaging ATPases matched profiles built only from phage proteins (E ≤ 10⁻⁵), whereas reversed or shuffled control sequences did not. The resemblance extended to predicted structures (Fig. 2a), which were compared with solved ones by TM-score, a measure of fold similarity. In *Gyromitra*, the capsid protein was much closer to that of phi29 (TM-score 0.80) than to noncapsid proteins (at most 0.32; Fig. 2b). The phi29 protein was the *Gyromitra* protein’s best match among the capsid-type proteins compared (next best, 0.77). The portal was likewise closer to its phi29 counterpart (0.50) than to nonportal proteins (at most 0.28). In *Terfezia*, the ATPase domain scored higher against a phi29-type packaging ATPase (0.76) than against seven control ATPases (Fig. 2b). Two proteins from a true morel (strain 2015-Win8) were also predicted to have capsid and portal folds, and their sequences matched prophage proteins of the endobacterium *Moeniiplasma* (32% and 39% amino acid identity). Sequence and fold thus point to a phi29-type capsid and to a phage origin for all three genes.

![(a) Predicted fungal capsid, portal and ATPase structures are superposed on their solved phage counterparts, with TM-scores of 0.79, 0.48 and 0.74. (b) Three rows set a false morel or truffle against a phage, with bars showing that the fungal capsid, portal and ATPase each come closer in predicted fold to their phage counterpart than to any control.](figures/ev-folds-chart.svg)

**Fig. 2.** Predicted structures of three fungal proteins resemble the phage head proteins highlighted in the drawings. (a) ESMFold2 models (orange) of the *Gyromitra* capsid, *Gyromitra* portal (last 62 residues omitted) and *Terfezia* ATPase are superposed on solved structures (gray) of the phi29 capsid (PDB 6QYD, residues 60–350), phi29 portal (PDB 1FOU) and a lactococcal phage ATPase (PDB 7JQ6, residues 5–250). Unaligned parts are pale. TM-scores, normalized by whole model length, are 0.79, 0.48 and 0.74, respectively. These scores are from US-align, whereas those in (b) are from Foldseek. (b) Bars give TM-scores, which measure fold similarity to solved structures and, when above 0.5, generally indicate a shared fold. The *Gyromitra* capsid protein scores 0.80 against its phage phi29 counterpart and 0.32 against the best noncapsid control. The *Gyromitra* portal scores 0.50 against the phi29 portal and 0.28 against the best nonportal control. The *Terfezia* ATPase domain scores 0.76 against a phi29-type packaging ATPase and lower against seven control ATPases (not plotted). Portals and packaging ATPases of other phages scored similarly to those of phi29.

**Limitations.** The head genes could come from a capsid-forming phage satellite rather than an autonomous phage. Their phi29 link is less certain than their phage origin, because other phages’ portals and packaging ATPases gave similar structural matches.

- **Data:** Protein Data Bank structures; Pfam; RefSeq viral proteins
- **Inputs:** Structures were predicted for the capsid and portal proteins of *Gyromitra* and of morel 2015-Win8, and for the packaging ATPases of the three truffles. They were compared with 62 solved chains, including the phi29 capsid protein (6QYD), portal (1FOU), and packaging ATPase (5HD9). The sequence references were Pfam and 23,905 RefSeq virion proteins of prokaryotic viruses.
- **Method:** Sequences and their reversed or shuffled controls were searched with Pfam, hhsearch, and phage-only jackhmmer profiles. The 2015-Win8 proteins were also searched with profiles built from the 28 capsid and 25 portal proteins in the gene trees, which did not include morels. Structures were predicted with ESMFold2 and compared by TM-align in Foldseek, with scores normalized to the predicted structure. The ATPase thresholds (a score of 0.60 and a margin of 0.10 over the control ATPases) were specified in advance but were not set blind. Each ATPase structure was the best of 25 predictions by whole-chain confidence, rather than the best of five by domain confidence as specified.
- **Outputs:** E-values and hhsearch probabilities for each protein, and a TM-score for each pair of predicted and solved structures.

### E2. Long DNA reads show that capsid and portal genes lie within the mitochondrial genomes of one morel and one truffle.

To distinguish true insertion from contamination by a bacterium or virion, single reads were searched for phage genes joined to mitochondrial DNA. In morel strain 2015-Win8, 124 reads crossed an 18.0-kb insert from one mitochondrial flank to the other, and no read showed the insertion site empty (Fig. 3). This insert carries intact capsid and portal genes but a disrupted packaging ATPase gene, and it assembled within a circular, 514-kb mitochondrial genome. At the same site, a second strain (2016-57) had a different, shorter insert whose only head gene encodes a packaging ATPase. Both inserts had about the same read depth as mitochondrial DNA, whereas nuclear depth was 7–10 times lower. Similar evidence came from the truffle *Tirmania nivea*, whose reads assembled into a closed, 1.17-Mb mitochondrial genome containing an intact capsid gene and a disrupted portal gene. At least 36 reads joined the *Tirmania* capsid gene to the mitochondrial gene *nad4*, and again no read showed an empty site (Fig. 3). In the related truffle *Terfezia boudieri*, one end of an insert with head genes likewise adjoined the mitochondrial gene *nad2* in all 15 sampled reads that covered this position. In these morels and truffles, therefore, phage genes and mitochondrial sequence lie on the same DNA molecules. A public mitochondrial record of the plant *Euphorbia lathyris* (OY755230.1) also contains portal and major head genes.

![Under the circular mitochondrial genomes of a morel and a truffle, 124 and at least 36 long reads run from mitochondrial DNA into the phage insert, against no reads with the empty site expected from contamination.](figures/ev-longreads-chart.svg)

**Fig. 3.** Long reads place phage genes within the mitochondrial genomes of a morel (left) and a truffle (right). Both inserts (top) carry capsid and portal genes, but the morel’s packaging ATPase gene and the truffle’s portal gene are disrupted. In the morel, 124 reads cross the whole insert (middle). In the truffle, at least 36 join the capsid gene to mitochondrial *nad4*, although only 7 cross both insert borders. No read shows an empty site (bottom), meaning mitochondrial DNA without the insert; such reads would be expected if the phage genes were contaminants. Gene order and drawn lengths are arbitrary.

**Limitations.** Linkage to mitochondrial DNA does not exclude nuclear copies of head genes, which other morel strains appear to carry. Fewer long reads than expected linked the morel insert to the distant mitochondrial gene *nad5*.

- **Data:** Morel long-read study (D3); *Terfezia* genome and reads (D2); PacBio truffle reads
- **Inputs:** Public data included Nanopore, Illumina, and RNA reads from morel strains 2015-Win8 and 2016-57 (PRJNA635772, including SRR11908113 and SRR11908123) and PacBio reads from *Tirmania nivea* G3 (SRR8529726, SRR8529727). The data for *Terfezia boudieri* were an assembly (GCA_003788615.2), 12 PacBio runs, three short-read libraries (SRR3928116 and the size-selected SRR3750631 and SRR3928117), and stranded RNA reads (SRR4051876).
- **Method:** Long reads (460,707 for 2015-Win8, 336,750 for 2016-57, and a random sample for *Terfezia*) were screened with 16-, 18-, or 24-nucleotide k-mers from the flanks, phage genes, mitochondrial exons, and 12 nuclear genes. Matching reads were then classified by the order of their k-mers with custom programs, mostly in a single unblinded analysis. Read depth was measured with minimap2, and the expected number of linking reads was derived from read lengths. The length given for the morel insert includes 1.9 kb of possible host DNA. Criteria were specified in advance for two of three *Tirmania* read counts, for the far end of the *Terfezia* insert, and for *nad5* linkage. However, criteria defined for the first exons of *nad5* were applied to its last exon.
- **Outputs:** Counts of reads showing an occupied site, an empty site, or a link to a mitochondrial gene in each strain, and insert depth relative to mitochondrial and nuclear depth in each library.

### E3. Sequencing reads from one sample of the truffle *Tuber shii* reveal head genes on a free DNA circle, which may also lie in mitochondria.

Nanopore and Illumina reads assembled separately into the same 17,218-bp circle, which carries intact capsid, portal, and packaging ATPase genes (Fig. 4a). RNA reads covered 96–100% of each gene, although at low depth. The circle did not show any junction with mitochondrial DNA, but it resembled this DNA in three ways. First, its Illumina read depth (108×) was closer to mitochondrial depth (146×) than to nuclear depth (44×; Fig. 4b). Second, it yielded similarly short Nanopore reads, of which only 0.4% reached 10 kb (compared with 2.4% of mitochondrial and 43% of nuclear reads; Fig. 4b). Third, it contained a mitochondrial promoter (one copy, compared with 0.02 expected by chance), at which RNA reads started 7–17 times as often as upstream. An exact copy of this promoter also occurred in the false morel *Gyromitra*, on a circle with capsid and portal genes, but not near any of 181 bacterial loci with head genes. Moreover, a k-mer search of the truffle sample did not detect *Moeniiplasma*, an endobacterium that might otherwise host the circle (0 of 55 million reads, compared with 47 reads in a positive control). Together, this indirect evidence suggests that the circle lies in mitochondria.

![Beside a truffle's DNA circle, marked with three head genes and a mitochondrial promoter, two bar charts show that the circle and mitochondrial DNA both have greater read depth and a far smaller share of reads reaching 10 kb than nuclear DNA.](figures/ev-ring-chart.svg)

**Fig. 4.** Indirect evidence from one *Tuber shii* sample suggests that a free DNA circle (one showing no junction with mitochondrial DNA) may lie in mitochondria. (a) The assembled circle carries three phage head genes (capsid, portal and packaging ATPase) and a mitochondrial promoter, shown with arbitrary positions and sizes. (b) In Illumina read depth and the percentage of Nanopore reads reaching 10 kb, the circle (108×, 0.4%) is closer to mitochondrial DNA (146×, 2.4%) than to the control, nuclear DNA from the same sample (44×, 43%). The dashed outline marks the circle’s proposed location.

**Limitations.** The circle could come from free virions or an endobacterium rather than mitochondria, because cells were not fractionated. Translated sequencing reads matched several proteins of the endobacterium *Moeniiplasma*, although most matches appear spurious.

- **Data:** *Tuber shii* sample runs (D4); False morel element (D5); *Moeniiplasma* genomes (D6)
- **Inputs:** The Nanopore DNA (SRR41478670), Illumina DNA (SRR41478672), and RNA (SRR41478657) reads all came from one *Tuber shii* sample of unknown tissue (SAMN64580615, study SRP751327). The circle was compared with the sample’s 230-kb mitochondrial genome, the 18,059-bp companion plasmid, and two ordinary mitochondrial plasmids. The promoter was also sought in the 13.3-kb false morel circle, around the bacterial loci with head genes, and in five *Moeniiplasma* genomes.
- **Method:** The promoter motif (12 nucleotides, from the mitochondrial large rRNA gene) was an exploratory choice, and its chance frequency was estimated from base composition and a third-order Markov model. The RNA library, which was sparse and unstranded, was scored for distinct read starts per kb. To detect *Moeniiplasma*, reads were searched for its DNA k-mers and for 1,039 peptide 8-mers from five of its core genes. Peptide matches in two or more genes were specified in advance as the criterion for its presence. *Jafnea*, a fungus that harbors the bacterium, served as the positive control, and a negative control for the peptide search was added post hoc.
- **Outputs:** DNA depth, RNA depth, read length, and promoter copies for the circle and its comparators, and a count of *Moeniiplasma* matches for each library.

### E4. Genome comparisons suggest that fungal mitochondria acquired the head genes more than once, possibly from a phage of the endobacterium *Moeniiplasma*.

In the truffle *Picoa*, an assembly placed three intact head genes among the tRNA genes of the mitochondrial genome, or possibly of a mitochondrial plasmid. More broadly, assemblies of 7 of 79 species in the Pezizales (the order of truffles and morels) contained at least three of the phage’s seven core genes. Among prokaryotes, one search of 8,300 genomes found close matches only in *Moeniiplasma*, a member of the Mollicutes-related endobacteria, several of which contain phage regions [10]. Like truffle and morel mitochondria, *Moeniiplasma* reads the stop codon TGA as tryptophan, so the TGA-containing head genes would remain translatable after transfer. If transfer had occurred only once, the fungal copies should form a single clade and have diverged about as much as silent mitochondrial sites. Instead, the fungal copies branched at four separate positions among bacterial copies in maximum-likelihood trees of each head protein (a single clade was rejected in each case, *P* < 0.005; Fig. 1c). Moreover, between the truffles *Terfezia boudieri* and *Tirmania nivea*, the capsid proteins were only 57% identical, compared with 99.1% for mitochondrial proteins, and the capsid gene had diverged 18 times as much as the silent sites (Fig. 5). Finally, 18 of 19 yellow morel mitochondrial genomes shared an apparently inherited remnant of the packaging ATPase gene, but strain 2016-57 also had a second mitochondrial copy. This copy’s amino acid identity to the remnant was only 26–32%, and a common origin within morels was rejected (*P* < 0.001). All three results are consistent with multiple acquisitions.

![Gene maps of the truffles Terfezia boudieri and Tirmania nivea show 99.1% identical mitochondrial proteins but only 57% identical capsid proteins, and bars show that the capsid gene diverged 18 times as much as silent mitochondrial sites, where a single acquisition predicts about equal divergence.](figures/ev-assemblies-chart.svg)

**Fig. 5.** Capsid gene divergence between two truffles is consistent with multiple acquisitions. At top, *Terfezia boudieri* and *Tirmania nivea* share 99.1% identity in mitochondrial proteins but only 57% in the phage capsid protein. Gene sizes and positions are arbitrary. Below, bars show divergence between these truffles relative to silent mitochondrial sites (third codon positions, the control, set to 1). A single transfer predicts about equal divergence in the capsid gene (dashed bar, 1), but this gene diverged 18 times as much as the silent sites. Whether these two species acquired the gene separately remains undecided.

**Limitations.** The head genes could be decaying DNA, as in a fern’s mitochondria [11], captured from lysed endobacteria rather than a phage. Unrooted trees allow transfer from fungi to bacteria, and truffle capsid divergence could reflect gene replacement or mutation-rate differences.

- **Data:** *Picoa* genome assembly (D1); False morel element (D5); *Moeniiplasma* genomes (D6)
- **Inputs:** Fungal sequences included those of *Picoa* (GCA_047301335.1, SRR31099112), *Terfezia boudieri* (ML121749.1, SRR3750631), *Tirmania nivea* (WHUY01000373.1, SRR8529727), a false morel (JBAMAC010000199.1, SRR25428682), *Pseudorhizina* (JBAMAG010000634.1), *Phymatotrichopsis* (GCA_016880775.1 and WGS projects JABYPX01 and JABYPZ01), and *Jafnea* (SRR35184254). The *Moeniiplasma* references were CP125275.1 and NZ_LN828718.1. Morel data were long reads of 46 samples (PRJNA635772, PRJNA1148795, PRJNA1201137, PRJNA478366, PRJNA1034038, PRJNA655985, PRJNA1443680, PRJDB26220, and Joint Genome Institute projects) and Hi-C runs (SRR11911111, SRR28618645, SRR30282548, SRR11911110). Of these runs, SRR30282548 is filed as whole-genome sequencing, and SRR28618645 is from the false morel *Paragyromitra xinjiangensis*.
- **Method:** Genomes were searched for the phage’s seven core genes, and DNA from *Picoa*, *Terfezia*, and the false morel was searched for *Moeniiplasma* with exact 16S k-mers. Morel mitochondrial genomes were assembled de novo, and the remnant’s location was examined in raw reads and Hi-C data. An approximately unbiased test compared each tree (LG+F+G4) with one in which the fungal copies were constrained to a single clade. Corrected capsid divergence was measured relative to that at mitochondrial third codon positions, and dN/dS was estimated with a Goldman–Yang branch model. The criteria for divergence (a fivefold excess), selection (dN/dS below 0.3 in at least three of four genes) and *Terfezia* 16S were specified in advance. However, *Terfezia* and *Tirmania* were compared under criteria other than those specified, and the decision to use long-read consensus sequences was post hoc.
- **Outputs:** Gene order, ORF integrity, and relative read depth for each fungus, and sequence identity, tree placement, and dN/dS for each gene.

## Validation

_None._

## Follow-ups

*If some truffle and morel mitochondria repeatedly acquired head genes from an endobacterium’s phage…*

### Q1. Has the phage become a mitochondrial virus that still builds heads and packages its own DNA?

Mitochondria could be a bridge by which viruses of bacteria become viruses of eukaryotes. Fungal mitoviruses lack capsids [12], but a free DNA circle in the truffle *Tuber shii*, possibly inside mitochondria, carries three intact head genes. The packaging step might not need a bacterium, since *Bacillus* phage phi29 packages its protein-bound DNA into preformed heads in vitro without host proteins [13]. Tails may be unnecessary in fungi, whose viruses generally spread without leaving cells [14]. DNA-filled heads could show how much of a phage’s life cycle an organelle can support.

### Q2. Does a shared genetic code let mitochondria, rather than nuclei, adopt the endobacterium’s own genes?

The genetic code may decide which of a cell’s genomes can use a foreign gene. Mismatched codes limited gene transfer [15] in engineered *Escherichia coli*, and the endobacterium *Moeniiplasma* reads the stop codon TGA as tryptophan, matching truffle and morel mitochondria but not nuclei. These mitochondrial genomes, over a megabase in one truffle, might have collected working *Moeniiplasma* genes, much as a katablepharid protist’s mitochondria acquired a functional bacterial restriction–modification system [16]. Such genes could show that mitochondria gain functions from younger endosymbionts.

## Data sources

### D1. *Picoa* genome assembly

*Picoa* sp. assembly and short reads; head genes within the mitochondrial tRNA gene cluster

- [GCA_047301335.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047301335.1/)
- [JBISWP010000003.1](https://www.ncbi.nlm.nih.gov/nuccore/JBISWP010000003.1)
- [JBISWP010000010.1](https://www.ncbi.nlm.nih.gov/nuccore/JBISWP010000010.1)
- [JBISWP010001218.1](https://www.ncbi.nlm.nih.gov/nuccore/JBISWP010001218.1)
- [JBISWP010003575.1](https://www.ncbi.nlm.nih.gov/nuccore/JBISWP010003575.1)
- [SRR31099112](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31099112)

### D2. *Terfezia* genome and reads

*Terfezia boudieri* ATCC MYA-4762 assembly, short DNA reads, and stranded RNA reads; head-gene block beside *nad2*

- [GCA_003788615.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003788615.2/)
- [ML121749.1](https://www.ncbi.nlm.nih.gov/nuccore/ML121749.1)
- [ML122005.1](https://www.ncbi.nlm.nih.gov/nuccore/ML122005.1)
- [ML121986.1](https://www.ncbi.nlm.nih.gov/nuccore/ML121986.1)
- [SRR3750631](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3750631)
- [SRR3928116](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3928116)
- [SRR3928117](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3928117)
- [SRR4051876](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4051876)

### D3. Morel long-read study

Nanopore, Illumina, and RNA runs of *Morchella* strains 2015-Win8 and 2016-57

- [PRJNA635772](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA635772)
- [SRR11908113](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11908113)
- [SRR11908123](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11908123)

### D4. *Tuber shii* sample runs

Nanopore DNA, Illumina DNA, and RNA runs of one *Tuber shii* sample with the circular element

- [SAMN64580615](https://www.ncbi.nlm.nih.gov/biosample/SAMN64580615)
- [SRP751327](https://www.ncbi.nlm.nih.gov/sra/?term=SRP751327)
- [SRR41478670](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41478670)
- [SRR41478672](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41478672)
- [SRR41478657](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41478657)

### D5. False morel element

Contig and reads of a false morel (*Gyromitra* sp.) with a 13.3-kb circular element

- [JBAMAC010000199.1](https://www.ncbi.nlm.nih.gov/nuccore/JBAMAC010000199.1)
- [SRR25428682](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25428682)

### D6. *Moeniiplasma* genomes

Genomes of the endobacterium *Moeniiplasma* carrying related head genes

- [CP125275.1](https://www.ncbi.nlm.nih.gov/nuccore/CP125275.1)
- [NZ_LN828718.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_LN828718.1)
- [GCA_001017685.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001017685.1/)

### D7. Structures shown

Experimental structures and predicted models drawn in the figures

- [6QYD](https://www.rcsb.org/structure/6QYD)
- [1FOU](https://www.rcsb.org/structure/1FOU)
- [7JQ6](https://www.rcsb.org/structure/7JQ6)

## References

1. Ezawa et al. 2023, mBio. “Structurally distinct mitoviruses: are they an ancestral lineage of the Mitoviridae exclusive to arbuscular mycorrhizal fungi (Glomeromycotina)?” Mitoviruses, capsid-less mitochondrial RNA replicons encoding only RdRp and likely derived from levivirus phages, included large duamitoviruses in arbuscular mycorrhizal fungi forming the most basal clade. [Link](https://doi.org/10.1128/mbio.00240-23)
2. Haro et al. 2025, Journal of General Virology. “Endogenized polinton-like viruses in the dinoflagellate *Oxyrrhis marina* uncover novel PolB fusion.” Characterizing an endogenized polinton-like virus in *Oxyrrhis marina*, the study’s pPolB phylogeny grouped mitochondrial linear plasmid polymerases with phages, consistent with tectivirus ancestry. [Link](https://doi.org/10.1099/jgv.0.002200)
3. Redrejo-Rodríguez et al. 2017, Cell Reports. “Primer-Independent DNA Synthesis by a Family B DNA Polymerase from Self-Replicating Mobile Genetic Elements.” Identified pipolins, diverse mobile elements encoding a primer-independent family B DNA polymerase, integrated in bacterial genomes and also present as circular plasmids in mitochondria. [Link](https://doi.org/10.1016/j.celrep.2017.10.039)
4. Feng & Wicke 2025, Plant and Cell Physiology. “Systemic organellar genome reconfiguration along the parasitic continuum in the broomrape family (Orobanchaceae).” Across 30 broomrape species, mitogenome expansion accompanied plastome reduction, driven by transferred DNA, short repeats and unique sequences lacking detectable homology. [Link](https://doi.org/10.1093/pcp/pcaf131)
5. Sakuta et al. 2026, Virus Evolution. “A single-stranded DNA virus replicates in the mitochondria of a marine oomycete.” A circular ssDNA virus of *Halophytophthora thermoambigua* co-purified with mitochondria, replicated episomally, lacked a canonical capsid gene, and had homologs in oomycete mitogenomes suggesting recurrent endogenization. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13499601/)
6. Milani et al. 2013, Genome Biology and Evolution. “A Comparative Analysis of Mitochondrial ORFans: New Clues on Their Origin and Role in Species with Doubly Uniparental Inheritance of Mitochondria.” Seventeen mitochondrial ORFans from nine species, mostly bivalves with doubly uniparental inheritance, were analyzed, and many clues suggested that they arose from endogenized viral genes. [Link](https://doi.org/10.1093/gbe/evt101)
7. Mitchell et al. 2016, BMC Genomics. “In silico analyses of mitochondrial ORFans in freshwater mussels (Bivalvia: Unionoida) provide a framework for future studies of their origin and function.” In silico searches of unionoid mitochondrial ORFans returned viral hits including phage capsid proteins (e.g. PRD1 P3 for *Solenaia carinatus* F-ORF), though generally with low probabilities and short similarity regions. [Link](https://doi.org/10.1186/s12864-016-2986-6)
8. Giosa et al. 2023, Communications Biology. “Mitochondrial DNA is a target of HBV integration.” Integration sequencing of liver tissue from seven HCC patients found 20 clonal HBV integrations of 49–187 bp in mtDNA, mainly in OXPHOS genes and the D-loop. [Link](https://doi.org/10.1038/s42003-023-05017-4)
9. Hammar & Miller 2023, Genes. “Genetic Diversity in the mtDNA of *Physarum polycephalum*.” This review of *Physarum polycephalum* mitochondrial DNA suggested that an 18-kb region derives from a linear mitochondrial plasmid or a related phage such as phi29; it names no phage head gene there. [Link](https://doi.org/10.3390/genes14030628)
10. Longley et al. 2023, Communications Biology. “Comparative genomics of Mollicutes-related endobacteria supports a late invasion into Mucoromycota fungi.” Four complete Mollicutes-related endobacterial genomes from *Linnemannia* and *Benniella* hosts were reduced, carried fungal-derived genes, and, except *Linnemannia* symbionts, contained phage regions with XerC/D recombinases. [Link](https://doi.org/10.1038/s42003-023-05299-8)
11. Zumkeller et al. 2023, Communications Biology. “Rickettsial DNA and a trans-splicing rRNA group I intron in the unorthodox mitogenome of the fern Haplopteris ensiformis.” Assembling the fern *Haplopteris ensiformis* mitogenome revealed 30 variably degenerated Rickettsiales-derived protein-coding inserts, PCR-verified, mostly pseudogenized, suggesting repeated horizontal transfers. [Link](https://doi.org/10.1038/s42003-023-04659-8)
12. Bruenn et al. 2015, PeerJ. “Widespread mitovirus sequences in plant genomes.” Mitoviruses, whose sequences were also found in plant mitochondrial genomes, were described as unencapsidated fungal RNA viruses that encoded only a polymerase. [Link](https://doi.org/10.7717/peerj.876)
13. Guo et al. 1986, Proceedings of the National Academy of Sciences. “A defined system for in vitro packaging of DNA-gp3 of the Bacillus subtilis bacteriophage phi 29.” The purified packaging protein of *Bacillus subtilis* phage phi29 loaded phage DNA bound to protein gp3 into preformed heads in a defined system that required no host proteins. [Link](https://doi.org/10.1073/pnas.83.10.3505)
14. Ghabrial et al. 2015, Virology. “50-plus years of fungal viruses.” Fungal viruses were reported to spread through cell division, spores, or cell fusion, generally without an extracellular phase, although most known fungal viruses packaged their RNA in particles. [Link](https://doi.org/10.1016/j.virol.2015.02.034)
15. Zürcher et al. 2022, Science. “Refactored genetic codes enable bidirectional genetic isolation.” In *Escherichia coli* with refactored genetic codes, engineered systems permitted gene transfer between cells using the same code but restricted it between cells using different codes. [Link](https://doi.org/10.1126/science.add8943)
16. Milner et al. 2021, PLoS Biology. “A functional bacteria-derived restriction modification system in the mitochondrion of a heterotrophic protist.” The mitochondrial genome of a marine katablepharid protist encoded a restriction–modification system acquired from bacteria, and the system’s two proteins were functional when expressed in other cells. [Link](https://doi.org/10.1371/journal.pbio.3001126)

## Related conjectures

- [254. *Mortierellaceae* soil fungi may inherit and transcribe the needle genes of a bacterial contractile injection system](../../06-mobile-dna/254-bacterial-needle-genes-in-fungi/conjecture.md)
- [239. Some root bacteria may use T-DNAs tipped with telomere repeats to transform fungi in nature](../../06-mobile-dna/239-telomere-tipped-t-dnas-in-root-bacteria/conjecture.md)
- [321. Telomerase protein and RNA genes may travel together on mobile elements and help build host telomeres](../../06-mobile-dna/321-telomerase-on-mobile-dna/conjecture.md)
- [67. Valine tRNAs may routinely skip stop codons to continue translation in some fungal mitochondria](../../01-genetic-codes/067-stop-codons-after-valine/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). The mitochondria of some truffles and morels may have acquired capsid genes from tailed bacteriophages (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/158

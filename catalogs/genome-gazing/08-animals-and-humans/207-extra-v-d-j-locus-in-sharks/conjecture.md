---
id: 207
title: "An extra V-D-J locus in some sharks may encode a fifth T-cell receptor-like chain"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "animals-and-humans"
topics: ["Vertebrates", "Genome rearrangement", "Gene evolution", "Immunity and defense", "Marine", "Gene gain and loss", "Immunity", "Recombination", "Fishes", "Immunology", "Evolution", "T-cell receptors", "V(D)J recombination", "Sharks", "Sharks: eleven species by genome, frilled shark by RNA", "Animals", "Genes and RNA", "Genomes", "DNA reads", "RNA reads", "Single-cell data"]
related: [52, 79, 14, 80]
version: 3
released_at: "2026-12-17T16:21:01Z"
source: "https://conjectures.claude.com/genome-gazing/207"
---

# 207. An extra V-D-J locus in some sharks may encode a fifth T-cell receptor-like chain

## Teaser

Eleven shark species carry the complete locus, whose predicted chain combines an antibody-like constant domain with a T-cell receptor-like membrane anchor.

## Significance if true

T cells recognize antigens through receptors whose genes are assembled by rearranging variable (V), diversity (D), and joining (J) segments. Most jawed vertebrates, including sharks, are thought to build these receptors from just four types of chain: alpha, beta, gamma, and delta. If the conjecture is correct, an extra V-D-J locus in some sharks, one that other sharks have lost, would encode a fifth type. Sharks of five orders, including white, sevengill, and Greenland sharks, carry the locus, so it may date back to their common ancestor.

## Summary

T-cell receptor (TCR) chains other than the conventional four have been reported in marsupials, monotremes, and squamate reptiles [1][2][3]. Sharks also make unusual chains, which have antibody-like V domains but still use conventional constant genes [4][5][6]. Genome assemblies of 11 shark species now reveal an extra V-D-J locus whose distinct constant gene encodes an antibody-like domain on a TCR alpha-like membrane anchor. This architecture resembles that of pre-T alpha, a chain of immature T cells. The extra locus was rearranged in 14 of 447 DNA molecules sequenced across its J segment, and it yielded rearranged transcripts in at least seven species. In single-nucleus RNA-seq of spiny dogfish skin, RNA from the locus accompanied T-cell rather than B-cell markers. Lymphocytes of some sharks may therefore rearrange this locus somatically to encode either a fifth TCR-like chain or a relative of pre-T alpha that has a V domain (Fig. 1a).

![Four usual T-cell receptor chains stand on a membrane beside a dashed fifth chain that an extra V-D-J locus found in 11 shark species may encode, above bars showing that the locus rearranges rarely and that its RNA accompanies T-cell rather than B-cell markers in dogfish skin.](figures/figure.svg)

**Fig. 1.** An extra shark locus may encode a fifth T-cell receptor (TCR)-like chain. (a) Its variable (V), diversity (D), joining (J), and constant (C) segments yield rearranged RNA (locus in 11 species; RNA in at least 7). The proposed protein (dashed), shown beside the four conventional chains (also present in sharks), could instead be related to pre-T alpha, a chain of immature T cells. (b) In sevengill shark DNA, 7 of 59 molecules were rearranged at the extra locus, compared with 27 of 56 at a known TCR locus (control). Extra-locus rearrangements, mostly partial, occurred in 14 of 447 molecules from eight species (rearranged molecules in six of them), including sevengill, but in none of 243 further reads (155 from runs without detectable rearrangement of known TCRs). (c) In single-nucleus RNA-seq of spiny dogfish skin (4 animals, pooled), droplets with extra-locus RNA contained 205 T-cell marker transcripts and 1 B-cell marker transcript, compared with 30.1 and 7.9 expected by chance for their sequencing depth. These data do not separate T cells from other leukocytes.

## Outcome

_None._

## Evidence

### E1. Genome assemblies of 11 shark species contain an extra V-D-J locus whose constant gene encodes an immunoglobulin domain on a TCR alpha-like membrane anchor.

Searches of cartilaginous fish genomes recovered the complete locus from sharks of five orders. It comprises one to seven TCR-type V genes, one or two D segments, a J segment, and a constant gene (Fig. 2a). The membrane anchor encoded by this gene is TCR alpha-like in two respects. Its connecting peptide is closer in length to that of shark TCR alpha than to that of shark TCR delta, and its transmembrane segment has the arginine and lysine through which human TCRs bind the CD3 and zeta signaling chains (Fig. 2a). By contrast, the extracellular constant domain retains a core tryptophan that alpha and delta almost always lack (Fig. 2b), and in most phylogenetic trees it grouped with the CH1 domain of antibody heavy chains. In 1,260 bony vertebrate genomes, this combination of domain and anchor was found only in genes automatically assigned to the family of pre-T alpha, a chain of immature T cells. Such genes were common even in ray-finned fishes, where an earlier search of five species had not found pre-T alpha [7]. Whatever its ancestry, the shark constant gene shows evidence of purifying selection across seven species of four orders (dN/dS 0.48, 95% interval 0.36–0.64).

![An extra V-D-J locus in 11 shark species encodes a predicted chain whose membrane anchor shares an arginine and a lysine with TCR alpha, and bars show a core tryptophan in 7 of 7 shark species, 1 of 82 TCR alpha, delta, and mu domains, and 300 of 301 other constant domains.](figures/ev-locus-chart.svg)

**Fig. 2.** An extra shark locus encodes an immunoglobulin domain on a T-cell receptor (TCR) alpha-like membrane anchor. (a) The locus comprises variable (V), diversity (D), and joining (J) segments and a constant gene. This gene’s predicted product shares with TCR alpha the arginine and lysine through which human TCRs bind signaling chains. (b) The immunoglobulin core tryptophan occurs in the extra-locus constant domain in all seven species examined, in 1 of 82 constant domains from TCR alpha, delta, and mu (a marsupial and monotreme chain), and in 300 of 301 constant domains from other chains (control).

**Limitations.** The locus could be decaying, since sharks have lost it at least four times. Five further tests, seeking either selection on its V or constant genes or rearrangement in additional DNA reads, all failed.

- **Data:** NCBI GenBank; NCBI RefSeq; Vertebrate genome assemblies
- **Inputs:** GenBank and RefSeq genomes of 46 cartilaginous fishes (57 assemblies) and 1,260 bony vertebrate genomes, plus six newer shark assemblies. Among species with the locus, the Vertebrate Genomes Project sequenced the white (GCF_017639515.1), sevengill (GCF_035084215.1), sand tiger (GCA_055471145.1), and prickly sharks (GCA_057876775.1, GCA_057877045.1) and the Pacific spiny dogfish (GCA_050613895.1). The others were the shortfin mako (GCA_026770705.1; Cornell University), basking shark (GCF_964194155.1; Darwin Tree of Life, Wellcome Sanger Institute), tope (GCA_977071755.1; Ocean Genomes), Greenland shark (GCA_052327205.1; Leibniz Institute on Aging), Atlantic spiny dogfish (GCA_030390025.1; Nord University), and black dogfish (GCA_051313645.2; Canada’s national platform for genome sequencing and analysis).
- **Method:** Assemblies were searched, independently of annotation, for constant-gene exons of every receptor type or, in the six newer assemblies, for known sequences of the locus. A custom program scored a locus as complete if intact V and constant genes lay in order with D and J on one strand. Bony vertebrates were searched for a constant domain of the classic immunoglobulin fold that had an alpha/delta-type transmembrane exon within 12.5 kb downstream. Trees were inferred by maximum likelihood. The five tests and the completeness criteria for the newer assemblies were specified in advance, whereas one search step was exploratory.
- **Outputs:** Completeness and segment counts of the locus in each species, tryptophan presence and tree placement of each domain, architecture matches in each genome, dN/dS with 95% intervals, and the automatic gene models (including XP_078413805.1) found in a search for earlier reports.

### E2. Long DNA reads reveal rare rearrangements of the locus in six of eight shark species, in a pattern that suggests a somatic origin.

Of 447 DNA molecules that spanned the J segment of the locus, 14 contained a complete (V to J) or partial junction between gene segments (Fig. 1b). These rearranged molecules came from the Atlantic spiny dogfish and from tope, sand tiger, Greenland, white, and sevengill sharks. Across five sevengill sequencing runs, the locus was rearranged less often (7 of 59 reads) than a known cluster of TCR J segments (27 of 56 reads; Fig. 1b). With a sixth run, in which that cluster showed only one junction, the locus count was 7 of 78 reads. Two observations suggest that the junctions were somatic rather than inherited. First, the junctions lay among many unrearranged molecules, whereas an inherited junction would be present in all reads of its haplotype. Second, a single sevengill shark had seven different junctions, too many for two alleles to explain. The junctions were not copies of spliced RNA either, because every rearranged read continued into the intron after J. Instead, they resembled those made by the RAG recombinase at known receptor loci, in that each had lost both recombination signal sequences and the DNA between them.

**Limitations.** Lymphocytes could rearrange the locus without using its protein, since most junctions were partial, like apparently untranscribed antibody-gene junctions [8]. Separate counts gave weak support: 344 molecules yielded only two already-known junctions; breakpoints were not significantly enriched upstream of J.

- **Data:** NCBI SRA; ENA; Long-read DNA sequencing
- **Inputs:** Long DNA reads in SRA and ENA from one animal per species: sevengill (SRR28576687, SRR28576688, SRR28576693 to SRR28576696), tope (ERR15948676 to ERR15948685), Greenland (SRR32218636), white (SRR25746018 to SRR25746024), sand tiger (six runs, including SRR37317002), and prickly sharks (six runs, including SRR38966316), Atlantic spiny dogfish (SRR24822414), and Pacific spiny dogfish (the runs used for its assembly). A further search used 243 reads covering J.
- **Method:** Reads that spanned J and the following intron were aligned to the locus of the same animal or, for the Greenland shark, of another individual. Junctions were called by partly exploratory criteria, some chosen post hoc, and noisy Atlantic spiny dogfish and white shark reads (about 10% error) were scored separately. Rearrangements at the known sevengill J cluster were identified by sequence patterns. In three species, a separate program counted breaks at least 50 nucleotides long, both upstream of J and in a control region 150–1,250 nucleotides downstream. The comparison of rates per chromosome in the further reads was specified in advance for the white shark and exploratory for the Greenland shark.
- **Outputs:** Numbers of rearranged and unrearranged molecules in each species, the segments joined at each junction, and its reading frame where readable.

### E3. Bulk RNA-seq shows that at least seven shark species transcribe the rearranged locus and that in-frame junctions are overrepresented in some samples.

Rearranged transcripts of the locus were found in the Pacific spiny dogfish and in mako, white, Greenland, sevengill, sand tiger, and frilled sharks (Fig. 1a). By chance, about one-third of their V(D)J junctions would preserve the reading frame. However, in a reanalysis of reads from the frilled shark [9], whose locus is known from RNA alone, two-thirds of the distinct junctions (22 of 33) were in frame without a stop codon. In-frame junctions also predominated in the white shark (4 of 4), in the sevengill shark (15 of 18), and, less clearly, in Greenland sharks, where one animal supplied most of the junctions. Such an excess of in-frame junctions would be expected if cells that use the protein were selected.

**Limitations.** The in-frame excess could arise without a functional protein, because cells degrade out-of-frame transcripts. If degradation matched that of known shark chains, even an unused locus would show 48–85% in-frame junctions in spliced RNA.

- **Data:** NCBI SRA; Shark RNA-seq; DDBJ BioProject
- **Inputs:** Bulk RNA-seq of mako liver (SRR20245707; Cornell University), white shark blood (SRR7771833; California State University, Monterey Bay), sevengill shark (SRR28796420; Vertebrate Genomes Project), Greenland sharks (including SRR33286430, SRR33286446, SRR33286462; Leibniz Institute on Aging and University of Tokyo), and frilled sharks (17 libraries, PRJDB14248; RIKEN Laboratory for Phyloinformatics). Further libraries included Pacific spiny dogfish kidneys (SRR11629753 to SRR11629767), sand tiger and basking sharks, and the seven runs used for the spiny dogfish fit (PRJEB14721, PRJNA628965).
- **Method:** Distinct junctions were counted in each species and scored for reading frame. Frilled shark junctions had to include the J segment of the locus, and sevengill junctions had to include any 10 nucleotides of J. These two criteria and the reported mako counts were exploratory. In spiny dogfish, counts for the locus were fitted to those for TCR and B-cell genes with a Poisson model, as specified in advance.
- **Outputs:** Distinct junctions and their in-frame fraction in each species, the splicing state of each mako transcript, and the share of bulk RNA from the locus attributed to T-cell genes.

### E4. Single-nucleus RNA-seq of dogfish skin links transcription of the locus to T-cell rather than B-cell markers.

Droplet-based data pooled from four Atlantic spiny dogfish [10] were reanalyzed to determine which cells of this shark transcribe the locus. Droplets with RNA from the locus contained a total of 205 T-cell marker transcripts (counted as unique molecular identifiers), compared with 30.1 expected for their sequencing depth (Fig. 1c). By contrast, they contained only 1 B-cell marker transcript, compared with 7.9 expected (*P* = 0.02–0.03 in depth-matched draws), a deficit that droplets with epithelial or fibroblast transcripts often also showed. All 159,419 droplets, most of them nonimmune, were also classified by their markers. The class defined by T-cell markers comprised only 1,183 nuclei, yet it contained 40 of the 178 transcripts from the locus. Compared with droplets that had the leukocyte marker *PTPRC* but no T-cell or B-cell markers, this class was enriched 4.5- to 9.2-fold for RNA from the known TCR constant genes and 3.3-fold for RNA from the locus (*P* = 0.0003; Fig. 3).

![A spiny dogfish leads to three marker classes, whose bars show 0.107 extra-locus transcripts per 10,000 in 1,183 nuclei with T-cell markers, 0.032 in 1,957 control droplets and none in 120 nuclei with B-cell markers.](figures/ev-nuclei-chart.svg)

**Fig. 3.** In single-nucleus RNA-seq of spiny dogfish skin, RNA from the extra V-D-J locus accompanies T-cell markers. Droplets used to capture single nuclei are classified by markers, and bars show extra-locus RNA per 10,000 transcripts. Nuclei with T-cell markers (0.107) are enriched for extra-locus RNA 3.3-fold over control droplets (0.032), which have the leukocyte marker *PTPRC* but no T-cell or B-cell markers. However, RNA from pan-leukocyte genes is nearly as enriched (median 3.2-fold), so these data do not separate T cells from other leukocytes. Nuclei with B-cell markers show no extra-locus RNA but are too few for a conclusive comparison.

**Limitations.** Transcription could reflect an accessible but unused locus. In nuclei with T-cell markers, pan-leukocyte RNA was nearly as enriched as locus RNA (3.2-fold versus 3.3-fold), so these data do not separate T cells from other leukocytes.

- **Data:** NCBI GEO; Single-nucleus RNA-seq; Dogfish genome assembly
- **Inputs:** Single-nucleus RNA-seq (10x 5′) of *Squalus acanthias* skin at days 0, 1, and 14 (GEO GSE313154, PRJNA1378720), comprising 159,419 droplets with at least 500 reads and 300 UMIs, and genome assembly GCA_030390025.1.
- **Method:** Reads were identified by unique 22-mers and checked with blastn, and the locus was counted on both strands from J through the transmembrane exon. The T-cell panel was *CD3E*, *CD247*, *ZAP70*, *ITK*, *UBASH3A*, *SKAP1*, *CD2*, *CD96*, *LCK*, and *DOCK10*, and the B-cell panel was *CD79B*, *PAX5*, *BLNK*, and *BANK1*. Marker counts in droplets with RNA from the locus were compared with 10,000 depth-matched draws. A nucleus was classed if it had two markers of one panel and a fourfold UMI excess over the other, and classes were compared by one-sided exact conditional binomial tests. Classes, thresholds, and control criteria were fixed with knowledge of the marker counts and pooled locus counts, but before locus UMIs were counted per nucleus. The depth-matched test of B-cell marker depletion was exploratory, as was the count of five further leukocyte genes (*ITGB2*, *SYK*, *LYN*, *PIK3AP1*, and *CIITA*: 37 UMIs against 23.1 expected; *ITGB2* gave 23 of the 37; *SYK*, *LYN*, and *PIK3AP1*, richest in nuclei with B-cell markers, gave 12 against 8.8 expected).
- **Outputs:** UMIs of the locus and control genes in each nucleus, their rates per 10,000 UMIs by class, and coexpression of the locus with known TCR constant genes.

## Validation

_None._

## Follow-ups

*If an extra locus in some sharks encodes a fifth T-cell receptor-like chain…*

### Q1. Does the fifth chain pair with TCR beta?

Some sharks may break an ancient pairing rule that shapes what T cells recognize. V-D-J chains normally take partners without D segments: marsupial TCR mu pairs with gamma [11], and a putative lizard chain is predicted to pair with alpha [3]. Yet the shark chain’s constant domain and alpha-like anchor together resemble pre-T alpha, which in humans and mice binds beta [7], itself a V-D-J chain. Pairing with beta rather than gamma could define a T-cell lineage whose D segments diversify both halves of the antigen-binding site.

### Q2. Did sharks that lost the fifth chain also lose a molecule that it recognizes?

Immunity may evolve in modules, discarding a receptor and its target together. Mammals without the V gene *TRAV1* also lack its MHC-like target, MR1 [12], and laboratory rodents lost one gamma-delta receptor along with butyrophilin-3 [13], which helps activate that receptor in humans. Sharks have lost the extra locus at least four times, and its few V genes may likewise favor one target despite varied junctions. An MHC-like or butyrophilin gene missing from the same sharks could point to what the fifth chain detects.

## Data sources

### D1. Shark genome assemblies

Assemblies of the eleven carrier species, including *Squalus acanthias* and *Carcharias taurus*

- [GCF_017639515.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_017639515.1/)
- [GCA_026770705.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_026770705.1/)
- [GCF_964194155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964194155.1/)
- [GCA_977071755.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977071755.1/)
- [GCF_035084215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_035084215.1/)
- [GCA_052327205.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_052327205.1/)
- [GCA_050613895.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050613895.1/)
- [GCA_030390025.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030390025.1/)
- [GCA_057876775.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_057876775.1/)
- [GCA_057877045.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_057877045.1/)
- [GCA_051313645.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051313645.2/)
- [GCA_055471145.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_055471145.1/)

### D2. Long DNA reads

Long DNA reads of sevengill, tope, Greenland, sand tiger, prickly, and white sharks and *Squalus acanthias*

- [SRR28576687](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576687)
- [SRR28576688](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576688)
- [SRR28576693](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576693)
- [SRR28576694](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576694)
- [SRR28576695](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576695)
- [SRR28576696](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28576696)
- [ERR15948676](https://www.ebi.ac.uk/ena/browser/view/ERR15948676)
- [ERR15948677](https://www.ebi.ac.uk/ena/browser/view/ERR15948677)
- [ERR15948678](https://www.ebi.ac.uk/ena/browser/view/ERR15948678)
- [ERR15948679](https://www.ebi.ac.uk/ena/browser/view/ERR15948679)
- [ERR15948680](https://www.ebi.ac.uk/ena/browser/view/ERR15948680)
- [ERR15948681](https://www.ebi.ac.uk/ena/browser/view/ERR15948681)
- [ERR15948682](https://www.ebi.ac.uk/ena/browser/view/ERR15948682)
- [ERR15948683](https://www.ebi.ac.uk/ena/browser/view/ERR15948683)
- [ERR15948684](https://www.ebi.ac.uk/ena/browser/view/ERR15948684)
- [ERR15948685](https://www.ebi.ac.uk/ena/browser/view/ERR15948685)
- [SRR32218636](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32218636)
- [SRR37317002](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37317002)
- [SRR37317005](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37317005)
- [SRR37317010](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37317010)
- [SRR37317013](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37317013)
- [SRR37317018](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37317018)
- [SRR37317027](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37317027)
- [SRR38966316](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38966316)
- [SRR38966317](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38966317)
- [SRR38966319](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38966319)
- [SRR38966321](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38966321)
- [SRR38966324](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38966324)
- [SRR38966326](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38966326)
- [SRR24822414](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24822414)
- [SRR25746021](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25746021)

### D3. Shark RNA reads

RNA of mako, white, Greenland, and sevengill sharks and the frilled shark *Chlamydoselachus anguineus*

- [SRR20245707](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20245707)
- [SRR7771833](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7771833)
- [SRR33286430](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33286430)
- [SRR33286446](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33286446)
- [SRR33286462](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33286462)
- [SRR28796420](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28796420)
- [DRR400780](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400780)
- [DRR400781](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400781)
- [DRR400765](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400765)
- [DRR400766](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400766)
- [DRR400767](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400767)
- [DRR400768](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400768)
- [DRR400769](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400769)
- [DRR400770](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400770)
- [DRR400771](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400771)
- [DRR400772](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400772)
- [DRR400773](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400773)
- [DRR400774](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400774)
- [DRR400775](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400775)
- [DRR400776](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400776)
- [DRR400777](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400777)
- [DRR400778](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400778)
- [DRR400779](https://www.ncbi.nlm.nih.gov/sra/?term=DRR400779)

### D4. Dogfish skin nuclei

Single-nucleus RNA of *Squalus acanthias* skin, four animals

- [GSE313154](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE313154)
- [PRJNA1378720](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1378720)

### D5. Dogfish bulk RNA

Bulk RNA of *Squalus acanthias* organs and *Squalus suckleyi* kidneys

- [ERR1519479](https://www.ebi.ac.uk/ena/browser/view/ERR1519479)
- [ERR1521838](https://www.ebi.ac.uk/ena/browser/view/ERR1521838)
- [ERR1525379](https://www.ebi.ac.uk/ena/browser/view/ERR1525379)
- [ERR1530319](https://www.ebi.ac.uk/ena/browser/view/ERR1530319)
- [SRR11629754](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11629754)
- [SRR11629756](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11629756)
- [SRR11629759](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11629759)

## References

1. Parra et al. 2007, Proceedings of the National Academy of Sciences. “A unique T cell receptor discovered in marsupials.” Identified an additional marsupial T cell receptor chain, TCRmu, using somatically recombined or germline-prejoined V, D, and J segments, lacking eutherian homologs but resembling a shark TCRdelta isoform. [Link](https://doi.org/10.1073/pnas.0609106104)
2. Morrissey et al. 2023, Immunogenetics. “Comparative genomics of the T cell receptor μ locus in marsupials and monotremes.” Compared the TCRμ locus across opossum, Tasmanian devil, and platypus genomes, finding lineage-specific duplications and results consistent with an ancestral cluster organization in γμ T cells unique to non-eutherian mammals. [Link](https://doi.org/10.1007/s00251-023-01320-w)
3. Sampson et al. 2025, Frontiers in Immunology. “Squamate reptiles may have compensated for the lack of γδTCR with a duplication of the TRB locus.” Genomic analysis of the skink *Tiliqua rugosa* and other squamates identified a recombining TCR epsilon locus, absent from tuatara and alligator, apparently derived from ancient *TRB* duplication. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11754216/)
4. Criscitiello et al. 2010, The Journal of Immunology. “Evolutionarily Conserved TCR Binding Sites, Identification of T Cells in Primary Lymphoid Tissues, and Surprising Trans-Rearrangements in Nurse Shark.” Characterized nurse shark TCR alpha, beta, gamma, and delta genes and found cDNAs with IgM or IgW V segments rearranged to TCRdelta and alpha segments. [Link](https://doi.org/10.4049/jimmunol.0902774)
5. Criscitiello et al. 2006, Proceedings of the National Academy of Sciences. “An evolutionarily mobile antigen receptor variable region gene: Doubly rearranging NAR-TcR genes in sharks.” Described shark NAR-TcR chains in which a separately rearranged IgNAR V-like domain sits membrane-distal to a supportive TcRdelta V domain, giving two V domains. [Link](https://doi.org/10.1073/pnas.0507074103)
6. Ott et al. 2021, Immunogenetics. “Lost structural and functional inter-relationships between Ig and TCR loci in mammals revealed in sharks.” Examined structural and functional inter-relationships between immunoglobulin and T-cell receptor loci in sharks, relationships described as lost in mammals. [Link](https://doi.org/10.1007/s00251-020-01183-5)
7. Smelty et al. 2010, Proceedings of the National Academy of Sciences. “Identification of the pre–T-cell receptor α chain in nonmammalian vertebrates challenges the structure–function of the molecule.” Pre-T alpha was found in three birds and one reptile but not in *Xenopus* or five teleost fishes. [Link](https://doi.org/10.1073/pnas.1010166107)
8. Malecek et al. 2008, PLoS Biology. “Immunoglobulin Heavy Chain Exclusion in the Shark.” In nurse shark thymocytes, most IgH miniloci were partially rearranged (1R/2R) in nearly every cell, yet no IgH transcripts were detected, unlike B cells. [Link](https://doi.org/10.1371/journal.pbio.0060157)
9. Ohishi et al. 2023, Genome Biology and Evolution. “Egg Yolk Protein Homologs Identified in Live-Bearing Sharks: Co-Opted in the Lecithotrophy-to-Matrotrophy Shift?” Tissue-by-tissue RNA-seq libraries were generated and assembled for *Chlamydoselachus anguineus* and *Mustelus griseus*, revealing vitellogenin expression beyond the liver, including in the uterus. [Link](https://doi.org/10.1093/gbe/evad028)
10. Bachar-Wikström et al. 2026, Scientific Reports. “Wound healing in Atlantic spiny dogfish sharks.” Pooled single-nucleus RNA sequencing of intact and wounded *Squalus acanthias* skin identified epithelial, stromal, vascular, pigment, neural, and immune populations, with leukocytes rising at Day 1. [Link](https://doi.org/10.1038/s41598-026-67205-6)
11. Morrissey et al. 2021, Science. “The molecular assembly of the marsupial γμ T cell receptor defines a third T cell lineage.” In marsupials, a three-domain mu chain paired with a two-domain gamma chain, forming a receptor that defined a third T-cell lineage. [Link](https://doi.org/10.1126/science.abe7070)
12. Boudinot et al. 2016, Proceedings of the National Academy of Sciences. “Restricting nonclassical MHC genes coevolve with TRAV genes used by innate-like T cells in mammals.” Among mammals, *TRAV1*, a V gene of mucosal-associated invariant T cells, was absent only from species lacking MR1, which presents microbial metabolites to those cells. [Link](https://doi.org/10.1073/pnas.1600674113)
13. Karunakaran and Herrmann 2014, Frontiers in Immunology. “The Vγ9Vδ2 T Cell Antigen Receptor and Butyrophilin-3 A1: Models of Interaction, the Possibility of Co-Evolution, and the Case of Dendritic Epidermal T Cells.” The Vγ9, Vδ2, and butyrophilin-3 genes were all lost in laboratory rodents and lagomorphs but tended to be conserved together in other species, suggesting coevolution. [Link](https://doi.org/10.3389/fimmu.2014.00648)

## Related conjectures

- [52. Sharks and their relatives may delete CD3 genes in somatic cells by excising a piggyBac transposon](../../05-genome-rearrangement/052-transposon-excision-in-sharks/conjecture.md)
- [79. Some deep-sea bristlemouth fishes may inherit just one heavy-chain and one light-chain antibody gene, both preassembled](../../08-animals-and-humans/079-joined-antibody-genes-in-bristlemouths/conjecture.md)
- [14. Unlike other mammals, some jerboas may lack gamma-delta T cells through loss of their receptor genes](../../08-animals-and-humans/014-jerboas-that-may-lack-gamma-delta-t-cells/conjecture.md)
- [80. A brook lamprey may somatically rebuild incomplete immunoglobulin V-type genes from donor segments](../../05-genome-rearrangement/080-antibody-like-genes-in-lampreys/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). An extra V-D-J locus in some sharks may encode a fifth T-cell receptor-like chain (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/207

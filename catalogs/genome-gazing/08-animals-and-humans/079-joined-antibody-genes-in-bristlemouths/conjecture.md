---
id: 79
title: "Some deep-sea bristlemouth fishes may inherit just one heavy-chain and one light-chain antibody gene, both preassembled"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "animals-and-humans"
topics: ["Vertebrates", "Genome rearrangement", "Gene evolution", "Immunity and defense", "Marine", "Gene gain and loss", "Immunity", "Recombination", "Gene loss", "Fishes", "Comparative immunology", "Evolutionary genomics", "germline-joined antibody genes", "V(D)J recombination", "deep-sea fishes", "Cyclothone bristlemouths (Stomiiformes) and relatives", "Animals", "Evolution", "Genes and RNA", "DNA reads", "RNA reads", "Genomes"]
related: [207, 111, 14, 80]
version: 2
released_at: "2026-12-17T02:17:31Z"
source: "https://conjectures.claude.com/genome-gazing/79"
---

# 79. Some deep-sea bristlemouth fishes may inherit just one heavy-chain and one light-chain antibody gene, both preassembled

## Teaser

Pooled DNA reads from ten of these deep-sea fish revealed unjoined gene segments for T-cell receptors but not for antibodies.

## Significance if true

Nearly all jawed vertebrates inherit their antibody genes as separate segments, which B cells join in different combinations to generate a vast repertoire. If the conjecture is correct, bristlemouths (*Cyclothone*), deep-sea fishes that are among the most numerous vertebrates, would be a new exception. Most of those sampled would inherit just one heavy-chain gene and one light-chain gene, each with its segments already joined, so that their entire repertoire would be a single antibody. Evolution could thus turn part of adaptive immunity into a fixed, inherited trait.

## Summary

Adaptive immunity is reduced in some anglerfishes [1], and a clingfish appears to lack antibody genes altogether [2]. Several other fishes inherit some antibody genes with their variable (V), diversity (D), and joining (J) segments already joined [3][4][5][6]. Sharks can express such germline-joined genes [7][8], even pairing joined heavy and light chains [7], but also keep unjoined segments [9][10]. In *Cyclothone*, by contrast, pooled low-coverage DNA reads from ten fish did not reveal any unjoined antibody segments, although they contained unjoined T-cell receptor segments (Fig. 1b). The reads instead revealed one joined heavy-chain gene and one joined light-chain gene, which together matched all 18 distinct read pairs recovered with antibody V probes (including one from a disrupted copy). These two genes showed signs of purifying selection, and the heavy-chain V-D-J junction encoded nearly the same sequence in two *Cyclothone* species, as expected if the junction is inherited. Most sampled *Cyclothone* may thus inherit one pair of germline-joined antibody genes and lack any antibody segments that rearrange (Fig. 1a).

![Most jawed vertebrates rearrange separate gene segments into many antibodies, whereas most sampled Cyclothone may inherit two already joined genes that would encode a single antibody, above bars that show fragments with unjoined T-cell receptor V segments but none with unjoined antibody V segments in Cyclothone and all 18 probe-recovered antibody V read pairs matching the two joined genes.](figures/figure.svg)

**Fig. 1.** Most sampled *Cyclothone* fish may inherit one pair of antibody genes with already joined variable (V), diversity (D, heavy chain only), and joining (J) segments. (a) In most jawed vertebrates, B cells rearrange separate segments to generate many antibodies. In *Cyclothone*, joined genes (one heavy chain, top, and one light chain, bottom) were observed (solid outlines), whereas their inheritance and expression without rearrangement are proposed (dashed). (b) Pooled low-coverage DNA reads from ten *Cyclothone* fish yielded no fragments with unjoined antibody V segments (those flanked by a recombination signal) after one read pair was reassigned, whereas reads from related fishes yielded 82. Unjoined T-cell receptor V segments, the detection control, appeared in 86 fragments from *Cyclothone* and 127 from related fishes. (c) All 18 distinct *Cyclothone* read pairs recovered with antibody V probes, including one from a disrupted copy, matched the two joined genes. A third V gene shared by these fish and recovered at the same rate would have added about nine read pairs (dashed bar).

## Outcome

_None._

## Evidence

### E1. DNA reads from *Cyclothone* reveal a heavy-chain and a light-chain antibody gene whose segments are already joined, apparently in the germline.

In low-coverage reads from ten *Cyclothone* fish of several species, two DNA fragments spanned a heavy-chain V-D-J junction, and three spanned a light-chain V-J junction. The genes containing these junctions retain introns, so they are not retrocopies of mRNA. Both junctions lack recombination signals, the flanking sequences that the RAG recombinase cuts away when it joins segments. By contrast, the close relatives *Sigmops* and *Gonostoma atlanticum* have the same J segments in unjoined form, and their heavy-chain J still lies beside the intact heptamer motif of such a signal. If the *Cyclothone* segments had been joined in B cells, their junctions would vary from cell to cell, whereas a junction formed in the germline would recur across individuals and species. Consistent with a germline origin, the loop encoded by the heavy-chain junction (CDR3) differed by only one amino acid between *C. atraria* and *C. pallida*. Together, these observations suggest that RAG joined the segments (as inferred for shark light-chain genes [9]) in the germline of *Cyclothone*, the only genus found to have such joined genes for both chains in a search of more than 3,500 bony fish species.

**Limitations.** Somatic rearrangement in B cells could explain the junctions, although nearly identical CDR3s in two species argue against it. Each junction, expected in at least three species, was fully sequenced in only two identified species.

- **Data:** Museum Cyclothone DNA skims (D1); Second-laboratory Cyclothone runs (D2); Stomiiform relative DNA runs (D3); Tara Oceans plankton runs (D4); Ray-finned fish genome assemblies
- **Inputs:** DNA reads from ten *Cyclothone* fish (PRJNA720393, PRJNA801405), from their relatives *Sigmops* and *G. atlanticum*, and from one Tara Oceans plankton-net sample (ERR599259). For the search of bony fishes, raw reads or contigs from more than 2,900 species, and over 1,100 ray-finned fish assemblies that added more than 650 species.
- **Method:** Reads were matched to the joined exons with a custom program, and the four further fish (PRJNA801405) were matched to the six museum fish by mitochondrial 12S sequences (three match *C. acclinidens*; the fourth matches no museum fish exactly). The expectation that the same junction would occur in three species was exploratory. In other fishes, joined exons were sought as peptide motifs that run in frame from V into J. Matches were discarded if they were laboratory antibody sequences, resembled novel immune-type receptors, or came from lymphocyte clones. A species counted as a case if it had joined exons for both chains, each passing a criterion specified in advance.
- **Outputs:** Junction-spanning fragments per fish and species, the matching unjoined J segments and their signals in each relative, and presence of both joined chains in each bony fish species.

### E2. In pooled DNA reads from ten *Cyclothone* fish, every antibody V sequence recovered with probes matched one of the two joined genes.

To test whether an antibody repertoire remains alongside the joined genes, the *Cyclothone* reads were searched for additional V genes with k-mer probes derived from related fishes. These probes recovered 24 heavy-chain and 58 light-chain read pairs from one sample of the close relative *Gonostoma atlanticum*. From the ten *Cyclothone* fish, they recovered only 12 heavy-chain and 10 light-chain read pairs, despite five to eight times the sequencing depth (Fig. 2). Once duplicates were removed, 18 *Cyclothone* read pairs remained, all of which matched the two joined genes (Fig. 1c). A third V gene, if shared by these fish and recovered at the same rate, would have contributed about nine more distinct read pairs. Although these counts are pooled, seven of the ten fish individually had reads from exons of both joined genes (six had reads from both V exons). A few of these seven also had reads across the junctions, and the same junctions were not found in reads from 61 related species. Together, the counts suggest that, in most sampled *Cyclothone*, a single recognizable V gene remains for each chain.

![Bars show 24 heavy-chain and 58 light-chain antibody V read pairs from one control sample of the close relative Gonostoma atlanticum against 12 and 10 from ten pooled, more deeply sequenced Cyclothone fish, with all 18 distinct Cyclothone read pairs matching the two joined genes and none a third V gene, which would have added about nine.](figures/ev-probes-chart.svg)

**Fig. 2.** Every antibody variable (V) read that probes recovered from pooled *Cyclothone* DNA matched one of two genes with already joined V, diversity (D, heavy chain only), and joining (J) segments. Solid bars show 24 heavy-chain and 58 light-chain read pairs from the related positive control *Gonostoma atlanticum* (top), compared with 12 and 10 from *Cyclothone* (bottom). Removing duplicates left 18 distinct *Cyclothone* pairs, including one from a disrupted copy. No third V gene was found, although one shared by these fish and recovered at the same rate would have added about nine distinct pairs (dashed bar).

**Limitations.** The probes could have missed a small, divergent antibody repertoire in *Cyclothone*. Generic V probes detected no V sequence in 11 of 61 related species, including three from a genus that retains IgM.

- **Data:** Museum Cyclothone DNA skims (D1); Second-laboratory Cyclothone runs (D2); Stomiiform relative DNA runs (D3); Relatives’ V gene sequences
- **Inputs:** DNA reads from ten *Cyclothone* fish (PRJNA720393, PRJNA801405), a sequence-capture run of *C. microdon* (SRR30622723), one *G. atlanticum* genome skim (1.8 Gb) and DNA reads from the hatchetfish *Polyipnus clarus* (SRR34496096). Genome skims of 61 other species of the same order (Stomiiformes), including *P. asteroides* (SRR37037833). 574 eight-residue peptide probes built from V-gene core sequences of related fishes, and generic V probes.
- **Method:** Read pairs that matched the k-mer probes were collected and assigned to V genes with a custom program, and were scanned for J-like motifs. The number of distinct reads from the joined genes gave the yield expected of an undetected V gene. The reads of related species were searched for the *Cyclothone* junctions, which were predicted in advance to be absent. All other analyses were exploratory.
- **Outputs:** V read pairs per gene in *Cyclothone* and per chain in *G. atlanticum*, and presence of the *Cyclothone* junctions in reads of the other species.

### E3. Pooled DNA reads from the same *Cyclothone* fish did not reveal any unjoined antibody segments, although they contained unjoined T-cell receptor V segments.

A probe-free search of the raw *Cyclothone* reads did not find any heavy-chain J, heavy-chain D, or light-chain V segment flanked by the recombination signal needed for rearrangement (two motifs separated by a 12- or 23-nucleotide spacer). Nor did any read show a J segment of either antibody chain beside a signal with the longer spacer, although sequencing depth predicted about 23 such reads (Fig. 3). In the first search, however, a run of the relative *Gonostoma atlanticum* with one-fifth to one-eighth of the pooled depth also gave few unjoined segments (3 J, 0 D, and 3 V reads). A separate count of longer-spacer J segments in nine of the ten *Cyclothone* fish, restricted to near-perfect signals, likewise did not find any, whereas the yields of two relatives predicted 61–105 fragments (5–9 of them from the heavy chain). T-cell receptor segments also have recombination signals, and in a classification of V fragments with such signals, blind at first and repeated after its reference genes were relabeled, relatives yielded 127 fragments from T-cell receptors and 82 from antibodies. By contrast, *Cyclothone* yielded 86 fragments from T-cell receptors but none from antibodies, after reassignment of one read pair classified as antibody (Fig. 3). The pooled reads therefore suggest that these fish, despite retaining the recombinase genes *RAG1* and *RAG2*, have lost their rearranging antibody segments.

![Bars show unjoined T-cell receptor V fragments in both related fishes (127) and Cyclothone (86), unjoined antibody V fragments only in the relatives (82), and no unjoined antibody J reads in Cyclothone where about 23 were expected.](figures/ev-segments-chart.svg)

**Fig. 3.** Pooled DNA from ten *Cyclothone* fish revealed unjoined segments from T-cell receptors but not from antibodies. Unjoined variable (V) and joining (J) segments are those flanked by recombination signals (top). Related control fishes yielded 127 T-cell receptor and 82 antibody fragments with unjoined V segments (middle). *Cyclothone* yielded 86 and none, respectively, after reassignment of one read pair classified as antibody (bottom). T-cell receptor segments carry similar signals and serve as the detection control. A separate *Cyclothone* search found no antibody J reads with 23-nucleotide-spacer signals, whereas sequencing depth predicted about 23 reads (dashed bar).

**Limitations.** Low sequencing coverage could have hidden a small or divergent set of unjoined antibody segments. Other tests classified enough *Cyclothone* sequences as antibody V segments to count against the conjecture, although most were reassigned.

- **Data:** Museum Cyclothone DNA skims (D1); Second-laboratory Cyclothone runs (D2); Stomiiform relative DNA runs (D3); RefSeq and Ensembl annotations
- **Inputs:** Six museum genome skims (PRJNA720393) and four further DNA runs (PRJNA801405), from ten *Cyclothone* fish in all (18.4 Gb, summed depth 4.65-fold). Six runs from two relatives (13.2 Gb), including *Sigmops elongatus* SRR33529926 and two runs with almost no fish DNA (SRR38094819 and SRR38094823, 4.9 Gb). As further controls for classifying V fragments, the first 5 million read pairs of SRR22396889 (*Gonostoma atlanticum*), SRR33529926 and SRR38094779 (*S. elongatus*), and three runs of the lanternfish *Stenobrachius* (PRJNA801405). A reference library of 3,979 V domains, taken from the NCBI RefSeq and Ensembl annotations of 171 ray-finned fishes.
- **Method:** Raw reads with unjoined J, D, or V segments were counted without probes from relatives, and J reads with 23-nucleotide-spacer signals were counted separately. The nine-fish count required signals to match at 15 or more of 16 positions and took its expectation from *Sigmops* and *G. atlanticum*. Custom programs scanned six-frame translations for conserved V-framework motifs and compared the matches with reference V domains. A further antibody V gene required either three reads (from two fish) that were over 15% divergent from both joined genes, or one read beside a complete signal. One rule for classifying V fragments was specified in advance, whereas a stricter rule and the reassignments were exploratory.
- **Outputs:** Reads with unjoined J, D, or V segments per taxon, and receptor class and signal presence per V-like sequence.

### E4. Coding sequences from three *Cyclothone* species suggest that the joined genes have been maintained by selection, whereas several other genes of the antibody response have decayed.

To test whether the joined genes are unused, like one germline-joined exon in channel catfish [11], they were compared with other *Cyclothone* genes for signs of decay. Several genes that normally support antibody responses had decayed (AID, BAFF, and CD79a) or were nearly absent from the reads (C1q, C1r, APRIL, BALM, and CD79b), although B-cell identity genes such as *PAX5* were unexpectedly retained. The decayed genes had 4.0 stop codons or frameshifts per 100 codons, mostly from one species, compared with 0.22–0.26 for two sets of retained genes. By contrast, the joined genes did not have any such lesion in 1,642 codons sequenced from three species, excluding the IgM heavy-chain membrane exon (Fig. 4a). This preservation would be rare under neutral drift, which produced stop codons in all but 8 of 5,000 simulations. The joined genes also had fewer nonsynonymous substitutions than drift predicts: between *C. pallida* and the other two species, their dN/dS was 0.44 (95% interval 0.29–0.69) before correction for transition bias (Fig. 4b). This uncorrected ratio places the joined genes at the fast-evolving end of 25 retained immune genes (pooled ratio 0.35) but is lower than in any drift simulation (mean ratio 0.89). Together, these results indicate purifying selection on the joined genes.

![Bars show no stop codons or frameshifts in the joined Cyclothone antibody genes, against 0.26 per 100 codons in retained immune genes and 4.0 in decayed AID, BAFF and CD79a, and in a dot plot the dN/dS of the joined genes (0.44, 95% interval 0.29 to 0.69) lies nearer to the pooled retained genes (0.35) than to simulated drift (0.89).](figures/ev-constraint-chart.svg)

**Fig. 4.** The antibody genes with joined variable (V), diversity (D), and joining (J) segments in three *Cyclothone* species appear to be maintained by selection. (a) Stop codons or frameshifts per 100 codons number 4.0 in decayed antibody-response genes (17 in 422 codons, mostly from one species), 0.26 in retained genes (36 pooled immune genes, the control), and zero in joined genes (IgM membrane exon excluded). (b) The ratio of nonsynonymous to synonymous substitution rates (dN/dS) is 0.44 for joined genes (95% interval 0.29–0.69), compared with 0.35 for retained genes and 0.89 under simulated neutral drift. Transition-bias correction raises the joined-gene ratio to 0.52.

**Limitations.** The joined genes could be a relic, because their conservation could reflect past function or a non-antibody product. Corrected dN/dS was 0.52 (interval 0.34–0.82), slightly above the 0.5 limit expected for a functional antibody.

- **Data:** Museum Cyclothone DNA skims (D1); Second-laboratory Cyclothone runs (D2); Stomiiform relative DNA runs (D3); Tara Oceans plankton runs (D4); Atlantic herring RNA runs (D5)
- **Inputs:** DNA reads from *C. acclinidens* (SRR22396776, SRR17816072 to SRR17816074), *C. atraria* (SRR22396616), and *C. pallida* (SRR22396918), which covered 57–84% of the 821 codons of the joined genes, depending on the species. As comparators, 25 immune genes with extracellular domains and 14 conserved intracellular genes for dN/dS (36 and 18 for lesion rates), three decayed genes, and reads from *Sigmops elongatus*. For expression, 20 Tara Oceans RNA runs containing bristlemouth larvae (including ERR1719357, ERR1711888), 65 further RNA runs (1,070 Gb), and herring RNA (PRJNA1112117).
- **Method:** Codon alignments were built from raw reads, and the codons checked for lesions were summed over the three species. A custom program computed Nei–Gojobori dN/dS (over 392 codons for the joined genes), with 2,000 bootstrap replicates. The transition-bias correction and drift simulations used a transition-to-transversion rate ratio of 2.2. Gene loss was assessed by comparing read counts in *Cyclothone* and *Sigmops*. RNA runs were searched for the joined genes, with expected yields in the larval runs scaled from herring. The dN/dS threshold, the expected loss of the whole B-cell system, and the 65-run search were specified in advance. The correction, per-exon rates, comparison genes, gene-loss counts, and a mismatch-tolerant search of the larval runs were exploratory.
- **Outputs:** The dN/dS and 95% interval of each exon class, stop codons or frameshifts per 100 codons in each gene class, and read counts for each immune gene in *Cyclothone* and *Sigmops*.

## Validation

_None._

## Follow-ups

*If most sampled Cyclothone fish inherit just one pair of already joined antibody genes…*

### Q1. Does the single antibody recognize a conserved sugar or lipid, as innate immune proteins do?

The last antibody a vertebrate keeps could reveal which antibody function is hardest to lose. In mice, some germline-encoded antibodies recognize the sugar N-acetylglucosamine on viral glycoproteins [12], and a natural antibody to the lipid head group phosphorylcholine binds dying cells [13]. The *Cyclothone* antibody apparently cannot diversify but seems maintained by selection, so its target may be similarly widespread and unchanging. Identifying the target could show whether fish and mammals converged on the same specificity, for defense or for clearing damaged cells.

### Q2. Have innate signals replaced the antigen receptor in controlling the B-cell genes that *Cyclothone* retains?

Antibody responses work by selecting useful B cells, but a single antibody leaves nothing to select. *Cyclothone* keeps B-cell identity genes despite apparently losing the antigen receptor’s signaling subunits (CD79) and the survival factor BAFF. Other signals can drive the B-cell lineage, since mouse B cells develop when a constantly signaling viral protein replaces the receptor [14], and normal trout B cells divide and secrete antibody in response to interleukin-6 [15]. The answer might reveal an antibody-secreting counterpart of natural killer cells, which lack antigen receptors.

## Data sources

### D1. Museum Cyclothone DNA skims

Low-coverage genome reads of six *Cyclothone* fish of several species, from NOAA’s and the Smithsonian’s genome skimming of vouchered museum specimens (Hoban et al. 2022, PeerJ 10:e13790)

- [PRJNA720393](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA720393)
- [SRR22396776](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22396776)
- [SRR22396616](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22396616)
- [SRR22396918](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22396918)
- [SRR22396892](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22396892)
- [SRR22396769](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22396769)
- [SRR22396850](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22396850)

### D2. Second-laboratory Cyclothone runs

Four *Cyclothone* DNA runs filed as fish metagenomes (Breusing et al. 2022, ISME Communications 2:117); species names here follow mitochondrial 12S, whereas the collectors name three fish *C. atraria* and one *C. signata*

- [PRJNA801405](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA801405)
- [SRR17816071](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17816071)
- [SRR17816072](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17816072)
- [SRR17816073](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17816073)
- [SRR17816074](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17816074)

### D3. Stomiiform relative DNA runs

*Sigmops elongatus* (filed as *Gonostoma elongatum*) and *Gonostoma atlanticum* control runs, three lanternfish (*Stenobrachius*, not stomiiform) gut runs (PRJNA801405), and two *Polyipnus* hatchetfish runs: a long-read run of *P. clarus* made by the Canadian BioGenome Project (PRJNA1257902) and a museum genome skim of *P. asteroides*

- [SRR33529926](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33529926)
- [SRR17816090](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17816090)
- [SRR17816091](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17816091)
- [SRR17816093](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17816093)
- [SRR22396889](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22396889)
- [SRR38094819](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38094819)
- [SRR25465041](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25465041)
- [SRR38094779](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38094779)
- [SRR38094823](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38094823)
- [PRJNA1257902](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1257902)
- [SRR34496096](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34496096)
- [SRR37037833](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37037833)

### D4. Tara Oceans plankton runs

Plankton-net RNA runs holding bristlemouth larvae and one DNA run from station 68

- [ERR1719357](https://www.ebi.ac.uk/ena/browser/view/ERR1719357)
- [ERR1711888](https://www.ebi.ac.uk/ena/browser/view/ERR1711888)
- [ERR599259](https://www.ebi.ac.uk/ena/browser/view/ERR599259)

### D5. Atlantic herring RNA runs

Larval and adult kidney RNA of herring used as an expression control

- [PRJNA1112117](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1112117)
- [SRR29065011](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065011)
- [SRR29065012](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065012)
- [SRR29065013](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065013)
- [SRR29065014](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065014)
- [SRR29065015](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065015)
- [SRR29065052](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065052)
- [SRR29065056](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065056)
- [SRR29065059](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065059)
- [SRR29065062](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29065062)

## References

1. Swann et al. 2020, Science. “The immunogenetics of sexual parasitism.” Comparing anglerfish species whose males fuse with females, the study found progressively reduced immune responses, including loss of supposedly essential vertebrate adaptive functions. [Link](https://doi.org/10.1126/science.aaz9445)
2. Mirete-Bachiller et al. 2019, bioRxiv (published 2021, Molecular Immunology 132:102). “*Gouania willdenowi* is a teleost fish without immunoglobulin genes.” Genomic analysis suggested that the clingfish *Gouania willdenowi* lacks immunoglobulin genes and *CD79a*/*CD79b*, leaving it without B-cell receptors or antibodies. [Link](https://doi.org/10.1101/793695)
3. Guselnikov et al. 2018, Frontiers in Immunology. “Diversity of Immunoglobulin Light Chain Genes in Non-Teleost Ray-Finned Fish Uncovers IgL Subdivision into Five Ancient Isotypes.” Analysis of the spotted gar genome found two sigma-2 light-chain genes with germline-joined V and J segments flanking the heavy-chain locus on linkage group 5. [Link](https://doi.org/10.3389/fimmu.2018.01079)
4. Saha et al. 2014, Journal of Experimental Zoology Part B: Molecular and Developmental Evolution. “Genome complexity in the coelacanth is reflected in its adaptive immune system.” Coelacanth genome and transcriptome analysis identified four distinct Ig light-chain gene sets, including a sigma-2 type, previously known only from cartilaginous fishes, whose four clusters have germline-joined V and J segments. [Link](https://doi.org/10.1002/jez.b.22558)
5. Findly et al. 2025, Developmental & Comparative Immunology. “Channel catfish TCRβ and IGH receptor repertoires - Public clonotypes complement a highly diverse repertoire.” Rearranged heavy-chain VDJ genes of three V families are present in the channel catfish germline, beside a highly diverse repertoire with public clonotypes. [Link](https://www.sciencedirect.com/science/article/pii/S0145305X25001326)
6. Ghaffari & Lobb 1999, The Journal of Immunology. “Structure and Genomic Organization of a Second Cluster of Immunoglobulin Heavy Chain Gene Segments in the Channel Catfish.” In a second cluster of channel catfish heavy-chain gene segments, found a germline-joined VDJ downstream of several V segments of different families. [Link](https://doi.org/10.4049/jimmunol.162.3.1519)
7. Pettinello & Dooley 2014, Biomolecules. “The Immunoglobulins of Cold-Blooded Vertebrates.” This review reported that neonatal nurse sharks predominantly express IgM1gj, a fully germline-joined VDJ heavy chain preferentially pairing with a germline-joined sigma-2 light chain, giving a predetermined binding site. [Link](https://doi.org/10.3390/biom4041045)
8. Rumfelt et al. 2001, Proceedings of the National Academy of Sciences. “A shark antibody heavy chain encoded by a nonsomatically rearranged VDJ is preferentially expressed in early development and is convergent with mammalian IgG.” A nurse shark IgM subclass with a germline-joined heavy-chain VDJ was preferentially expressed in neonates, persisting in adults only in the epigonal organ. [Link](https://doi.org/10.1073/pnas.98.4.1775)
9. Lee et al. 2000, The Journal of Experimental Medicine. “Rearrangement of Immunoglobulin Genes in Shark Germ Cells.” In shark light chain loci, some germline-fused VJ genes arose recently through RAG-like rearrangement with hairpin intermediates in germ cells, coexisting with rearranging clusters and expressed mainly early in ontogeny. [Link](https://doi.org/10.1084/jem.191.10.1637)
10. Kokubu et al. 1988, The EMBO Journal. “Diverse organization of immunoglobulin VH gene loci in a primitive vertebrate.” Sequencing of 12 genomic heavy-chain clusters in horned shark *Heterodontus francisci* revealed partially (VHDH-JH) and fully (VHDHJH) germline-joined configurations, apparently not pseudogenes, alongside unjoined clusters. [Link](https://doi.org/10.1002/j.1460-2075.1988.tb03215.x)
11. Yu et al. 2020, Frontiers in Immunology. “Immunoglobulins, Mucosal Immunity and Vaccination in Teleost Fish.” This review of teleost immunoglobulins reported that channel catfish secreted IgD comes from a gene whose germline-recombined VDJ is bypassed by splicing the signal sequence directly to Cδ1. [Link](https://doi.org/10.3389/fimmu.2020.567941)
12. Yang et al. 2024, Science Immunology. “A B cell screen against endogenous retroviruses identifies glycan-reactive IgM that recognize a broad array of enveloped viruses.” In naive mice, B-1 cells expressed germline-encoded IgM that targeted terminal N-acetylglucosamine on endogenous retroviruses and also recognized glycoproteins of other enveloped viruses. [Link](https://doi.org/10.1126/sciimmunol.add6608)
13. Shaw et al. 2000, Journal of Clinical Investigation. “Natural antibodies with the T15 idiotype may act in atherosclerosis, apoptotic clearance, and protective immunity.” IgM antibodies from apoE-deficient mice bound oxidized phospholipids and apoptotic cells and were structurally and functionally identical to natural T15 antiphosphorylcholine antibodies, reported to protect against pneumococcal infection. [Link](https://doi.org/10.1172/jci8472)
14. Casola et al. 2004, Nature Immunology. “B cell receptor signal strength determines B cell fate.” Mice carrying LMP2A, a constitutively active viral surrogate for the antigen receptor, in place of *Igh* developed B-1 or follicular and marginal zone B cells. [Link](https://doi.org/10.1038/ni1036)
15. Abós et al. 2016, Scientific Reports. “Distinct Differentiation Programs Triggered by IL-6 and LPS in Teleost IgM+ B Cells in The Absence of Germinal Centers.” In trout, interleukin-6 induced naive spleen B cells to proliferate and increased their secretion of IgM. [Link](https://doi.org/10.1038/srep30004)

## Related conjectures

- [207. An extra V-D-J locus in some sharks may encode a fifth T-cell receptor-like chain](../../08-animals-and-humans/207-extra-v-d-j-locus-in-sharks/conjecture.md)
- [111. Common hippos may make heavy-chain-only IgG antibodies that evolved independently of those in camelids](../../08-animals-and-humans/111-hippo-heavy-chain-only-antibodies/conjecture.md)
- [14. Unlike other mammals, some jerboas may lack gamma-delta T cells through loss of their receptor genes](../../08-animals-and-humans/014-jerboas-that-may-lack-gamma-delta-t-cells/conjecture.md)
- [80. A brook lamprey may somatically rebuild incomplete immunoglobulin V-type genes from donor segments](../../05-genome-rearrangement/080-antibody-like-genes-in-lampreys/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Some deep-sea bristlemouth fishes may inherit just one heavy-chain and one light-chain antibody gene, both preassembled (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/79

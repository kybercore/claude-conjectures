---
id: 170
title: "A naturally split jelly-roll domain may enable one protein to bind dozens of exported bacterial proteins"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Bacteria", "Protein structure", "Protein folds", "Protein targeting", "Microbiology", "Structural biology", "strand complementation", "C-terminal tags", "jelly-roll domains", "Xanthomonadales and Acidobacteriota bacteria", "Microbes", "Proteins", "Evolution", "Genomes", "Structures", "Protein databases"]
related: [188, 65, 181, 128]
version: 3
released_at: "2026-12-17T16:20:40Z"
source: "https://conjectures.claude.com/genome-gazing/170"
---

# 170. A naturally split jelly-roll domain may enable one protein to bind dozens of exported bacterial proteins

## Teaser

Hundreds of bacterial genomes encode a protein predicted to lack a β-strand, along with dozens of proteins that end in a motif resembling that strand.

## Significance if true

Many bacteria mark sets of exported proteins with a shared C-terminal tag, usually a sorting signal. If the conjecture is correct, such a tag in some species would be one β-strand of a domain whose other strands lie in a separate protein. This partner would complete its fold by binding the tag, giving each tagged protein either a stable dock or a carrier during export. A naturally split domain could thus allow one protein to recognize dozens of others, and could yield a new protein tagging tool.

## Summary

One protein can bind another by donating a β-strand, as shown or proposed for pili and other complexes [1][2][3][4][5][6], and some proteins accept strands from many donors [7][8]. Genome searches now identify a candidate acceptor protein, termed the socket, which occurs mostly in Xanthomonadales and Acidobacteriota and is predicted to contain a jelly roll without its first strand. The candidate donors are exported proteins, often dozens per genome, whose C-terminal tag (an IFxDGFE-like motif) resembles that strand. Tags and sockets tend to occur together, as 478 of 546 genomes with a socket had at least three tags, compared with only 250 of 198,668 genomes without a socket. Tags and sockets are also usually complementary, with longer tags where the socket lacks more of the domain, and structure models place tags in the missing strand’s position. The tags may thus supply this strand and complete the fold, allowing one socket to bind dozens of exported proteins (Fig. 1a).

![A usual jelly roll with its own first strand is compared with a socket protein whose missing first strand may be supplied by the tag of any of dozens of exported proteins, above bars showing that tags tend to occur in genomes with a socket and that tags are usually longer where the socket lacks more of the domain, with one predicted structure superposed on a solved one.](figures/figure.svg)

**Fig. 1.** C-terminal tags of exported bacterial proteins may complete the socket, a protein predicted from its observed gene to contain a jelly roll lacking its first β-strand. (a) Tags are IFxDGFE-like motifs, often on dozens of proteins, that resemble this strand and may replace it, letting one socket bind these proteins. The completed fold would comprise two proteins rather than the usual one. Broad arrows represent selected strands, solid outlines mark observed features, and dashes mark proposed folds and binding. One example of a predicted whole domain, not a socket (orange, AlphaFold DB A0A7C5G353), is superposed on a solved structure (gray, PDB 8Q2A chain A), with TM-score 0.65 normalized by the solved structure’s length. (b) At least three tags occur in 478 of 546 genomes with a socket, compared with 250 of 198,668 control genomes without one. (c) Long tags include a conserved tryptophan of the jelly roll, whereas short tags end before it. Genomes whose socket keeps this tryptophan (smaller gap) encode 12,769 short and 61 long tags, whereas genomes whose socket lacks it (larger gap) encode 34 short and 6,887 long tags. Tags of neither type are omitted. The patterns in (b) and (c) could both reflect shared descent.

## Outcome

_None._

## Evidence

### E1. Genome searches show that bacteria with many proteins ending in an IFxDGFE-like tag usually also encode a socket.

Of 199,214 bacterial and archaeal genomes surveyed, 546 (mostly Xanthomonadales and Acidobacteriota) encoded a socket, a protein predicted to contain a jelly roll without its first strand. Of these 546 genomes, 478 also encoded at least three proteins ending in a tag, an IFxDGFE-like motif that resembles the missing strand. Among the other 198,668 genomes, only 250 did so (Fig. 1b). A separate analysis of nine clades showed that the motif is indeed concentrated at C termini. In 508 socket-encoding genomes from these clades, 21,187 motifs ended within 19 residues of a stop codon, compared with 421 in the preceding window of equal length. The same genomes had a median of 36 tagged proteins, most of them with a predicted export signal (76%, compared with 35% of all proteins). Across the nine clades, with metagenomes excluded, all 40 tag-rich genomes (eight or more tags; all Xanthomonadales) encoded a socket, compared with only 5 of 710 tag-poor genomes (at most one tag; Fig. 2). The association also appeared in phylogenetic contrasts, which compare tag-rich genomes with their tag-poor relatives: the socket accompanied the tags in 17 of 20 contrasts, and the pattern was not reversed in any.

![Bar chart of genomes encoding a socket: 100% of 40 with eight or more tags, drawn as a cell holding eight tagged proteins and a socket, against 0.7% of 710 with at most one tag, drawn as a cell holding a single tagged protein.](figures/ev-cooccurrence-chart.svg)

**Fig. 2.** Bacteria with many tags (C-terminal IFxDGFE-like motifs) usually encode a socket, a protein predicted to lack the jelly-roll strand that tags resemble. Cells on the left depict the encoded proteins, with the missing strand dashed. Bars show that across nine clades, excluding metagenomes, all 40 tag-rich genomes (eight or more tags, all Xanthomonadales) encoded a socket, compared with 5 of 710 tag-poor control genomes (at most one tag). By contrast, 162 of 576 tag-rich genomes, mostly from metagenomes, lacked a detected socket.

**Limitations.** Tags and sockets could co-occur through shared descent or within a larger system, without binding. Only about two-thirds of phylogenetic contrasts supported the association when repeated with other genomes or looser definitions, below the expected 70%.

- **Data:** GTDB genome set (D1); Ahniella affigens chromosome (D2)
- **Inputs:** The survey covered one genome for each of 199,214 species in the Genome Taxonomy Database (GTDB), and the nine clades comprised 3,414 genomes. Other clades supplied 450 whole domains as training sequences. The reference locus came from *Ahniella affigens* (GCF_003015185.1).
- **Method:** Sockets were detected with three hidden Markov models (HMMs) that start after the first strand. In the nine clades, candidates with the motif upstream were excluded as whole domains, and motifs were scored with a nine-position matrix trained only on whole domains. Contrasts were drawn on a species tree of 1,046 genomes (a sample of 170 for C25 proteases). The test was repeated with genomes outside this tree, and with genomes carrying 2–7 tags counted as tag-poor. The expected maxima for other protein families and a ten-genus minimum for the comparison within genera were specified in advance. Xanthomonadales denotes the GTDB order, which NCBI’s taxonomy divides in two.
- **Outputs:** The analysis gave motif counts for each 20-residue window and each genome, and socket presence by tag count and genus.

### E2. Sequence comparisons further show that a genome’s tags and its socket usually carry complementary parts of one jelly-roll domain.

Where the jelly-roll domain occurs whole, in a single chain, a tryptophan nearly always lies 4–11 residues after the IFxDGFE-like motif (445 of 450 domains examined). This conserved residue served as a landmark for the cut point that divides the domain between tag and socket: if the two parts are complementary, only one of them should carry the tryptophan (Fig. 3). Indeed, in genomes whose socket keeps the tryptophan, tags were usually short and ended before it (12,769 short tags compared with 61 long ones). In genomes whose socket lacks the tryptophan, tags were instead usually long enough to include it (6,887 long tags compared with 34 short ones; Figs. 1c, 3). The match between the parts extended to coevolutionary couplings, which indicate contacts between residues. In whole domains, 7 of the motif’s 25 strongest couplings were to the last strand, which sockets retain, compared with 1.4 expected by chance. Moreover, at the most strongly coupled positions, tags and sockets from the same genome had more compatible residues than did pairs shuffled within taxonomic families (z = 3.5). Both lines of evidence thus link a genome’s tags to its socket, and the matching cut points suggest that tag and socket interact.

![Four tag and socket pairings, aligned under a whole jelly-roll domain, stand beside bars showing that the complementary pairing dominates, with 12,769 short against 61 long tags where the socket keeps the tryptophan, and 6,887 long against 34 short tags where it lacks it.](figures/ev-complementarity-chart.svg)

**Fig. 3.** A genome’s tags (C-terminal motifs of exported proteins) and socket (their candidate acceptor protein) usually carry complementary parts of one jelly-roll domain, meaning that only one part includes the conserved tryptophan (Trp). Diagrams align both parts with the whole domain. Short tags end before Trp, whereas long tags include it. Bars (right) compare these two types, omitting other tags. Where the socket keeps Trp, 12,769 tags (99.5%) are short and 61 are long. Where it lacks Trp, 6,887 (99.5%) are long and 34 are short. This complementarity could reflect shared descent.

**Limitations.** Shared descent could explain the match without any binding, because the cut point has rarely changed. The socket’s predicted part of the domain overlaps the median tag’s part in 112 of 163 genomes with short tags.

- **Data:** Bacterial genome protein sequences
- **Inputs:** Genomes from nine clades supplied 536 sockets and the accompanying tags. The tryptophan was located in 450 whole domains, and couplings were inferred from 765 whole domains and scored in 454 genomes.
- **Method:** Tags were classified as short, long, or other, and sockets were classified by the presence of a cysteine followed by a tryptophan ahead of the core. For the comparison by position, a tag’s end was its length from the motif’s first residue, and a socket’s start was found by aligning the chain after its predicted signal peptide to a socket HMM whose first column is position 11 of the whole domain. The 20 strongest couplings were scored in same-genome pairs and in pairs shuffled within taxonomic families or within genera.
- **Outputs:** The analysis gave tag counts by cut point and socket type, and a z-score for each shuffling scheme.

### E3. Structure models predict that the socket is a jelly roll missing its first strand, and that a tag can take this strand’s place.

When AlphaFold models were compared with solved structures, whole domains best matched TtX122B [9], a jelly roll similar to Cip1 [10], and aligned with it from its first residue (Fig. 1a). Sockets matched structures of the same fold (E ≤ 4 × 10⁻⁵) but appeared to lack its beginning (Fig. 4), as three of four socket models aligned with TtX122B only from a point between its residues 39 and 50 (the fourth did not align). The unmatched segment includes the first strand, and a reanalysis of the TtX122B crystal structure showed that this strand carries the IFxDGFE-like motif and lies against the last strand. Because sockets retain the last strand, a tag could fill the gap beside it. Sockets were therefore co-folded with tags from the same genome using ESMFold2. Long tags, which include the conserved tryptophan, fit the gap with the correct register in 33 of 34 tag–socket pairs (three models each), and short tags did so in 14 of 17. Reversed or shuffled control tags also reached the gap, but never with confidence (none of 48 pairs). These predictions suggest that a socket can accommodate its tags, much as the jelly rolls of archaeal filaments accept a neighboring subunit’s strand [11][12].

![A predicted socket and the solved TtX122B jelly roll are shown separately and superposed, with no part of the socket taking the place of TtX122B’s first strand.](figures/ev-fold-structure.svg)

**Fig. 4.** A socket is predicted to form a jelly roll without the first strand of TtX122B. One example, the clearest of three models (orange, AlphaFold DB A0A357KMR9, residues 24–230 of 428), is superposed on solved *Teredinibacter turnerae* TtX122B (gray, PDB 8Q2A). The first strand of TtX122B is yellow, and other unaligned parts are pale. The TM-score is 0.71 normalized by the 207 residues shown and 0.38 by all 428. In the other two models, the chain’s own low-confidence N-terminal residues lie in the strand’s place.

**Limitations.** Binding is experimentally untested, and modeled tags could fit sockets merely by resembling the missing strand. Long tags from other genera fit just as readily (33 of 33), and most tags with single-residue changes still fit.

- **Data:** AlphaFold structure models (D5); Reference crystal structures (D6)
- **Inputs:** The AlphaFold models included three whole domains (A0A7C5G353, D9PLQ0, and A0A0Q9L7W7) and four sockets, among them A0A357KMR9 and A0A1G6YD17. The reference was the crystal structure of *Teredinibacter turnerae* TtX122B (PDB 8Q2A).
- **Method:** Models were compared with PDB structures in Foldseek, using 3Di structural-alphabet strings. Residues within 6 Å of the first strand of TtX122B were counted as its contacts. The ESMFold2 controls were tags from other genera, reversed or shuffled tags, and tags with single-residue changes. For the second predictor, OpenDDE, the controls were tags of the other candidate pairs (at most 10% expected to be placed) and untagged protein ends (at most 15%). In related whole domains, the motif and an exploratory looser motif were sought in the 30 residues before the socket-like region.
- **Outputs:** Each single-chain model gave a best fold match, an E-value, and a first aligned TtX122B residue. Each pair was modeled three times, and each class of peptide gave the fraction of pairs with the peptide confidently in place and, where it carries the motif, in register.

### E4. Domain searches also show that homologs of some tagged proteins carry the whole jelly roll, and that a minority of sockets end in potential anchors.

To test whether the tag derives from a jelly roll, homologs of tagged proteins were searched for the whole domain in place of the tag. Homologs with the whole domain at the corresponding position existed for 771 of 3,744 tagged proteins, compared with 79 of 7,200 untagged exported proteins (Fig. 5a). The sockets, in turn, were searched for anchors that could allow them to function as docks for tagged proteins. Most sockets (325 of 536) lacked a known anchor, but 42 ended in S-layer homology (SLH) domains, which bind the cell wall (Fig. 5b). The other 169 ended in a dockerin, which attaches to the cohesin domains of scaffold proteins, so these sockets were expected to be accompanied by a cohesin. Indeed, a neighboring gene encoded a cohesin for 135 of the 169 dockerin sockets, compared with none of the SLH sockets and only 8 of the unanchored ones. Some sockets could thus be anchored to the cell wall or to a scaffold protein (Fig. 5b).

![Under small protein drawings, two bars show that 21% of tagged proteins and 1.1% of untagged exported proteins have a homolog with the whole jelly roll, and one divided bar shows that 169 of 536 sockets end in a dockerin, 42 end in SLH domains and 325 have no known anchor.](figures/ev-neighbours-chart.svg)

**Fig. 5.** Homologs of some tagged proteins carry the whole jelly roll, whose first strand the C-terminal tag resembles, and a minority of sockets end in potential anchors. (a) Such homologs existed for 771 of 3,744 tagged proteins, compared with 79 of 7,200 untagged exported proteins (an unsuitable control). (b) Sockets are proteins predicted to contain a jelly roll lacking its first strand. Of 536 sockets, 169 ended in dockerins, which may bind scaffold cohesins; 42 ended in S-layer homology (SLH) domains, which may bind the cell wall; and 325 lacked a known anchor. Dashes mark the missing strand and proposed binding.

**Limitations.** Shared C-terminal tags are usually sorting signals [13][14], so this tag might not bind the socket. The sorting enzyme exosortase H occurred in all tag-rich Xanthomonadales genomes but very few tag-poor ones.

- **Data:** GTDB genome set (D1); Ahniella affigens chromosome (D2)
- **Inputs:** The searches covered 536 sockets from nine clades, 3,744 tagged proteins and 7,200 untagged exported proteins. The reference operon came from *A. affigens* (GCF_003015185.1, NZ_CP027860.1, positions 538,902–542,286). Libraries labeled as RNA came from 41 species, and public proteomic (mass spectrometry) data included one tagged isolate (PXD021036).
- **Method:** Domains were assigned with Pfam, and dockerins were also identified by their calcium-binding loop motif. Cohesins were sought in the two genes after each socket gene with Pfam and a custom HMM, and genomes were searched for exosortase H genes. The closest untagged homologs were required to have at least 40% identity. RNA read depth of the socket gene was compared with that of tagged genes, and tagged proteins were sought in the proteomic data.
- **Outputs:** The analysis gave the whole-domain homologs of each protein, the anchor class and neighboring cohesins of each socket, and the sorting enzymes of each genome.

## Validation

_None._

## Follow-ups

*If C-terminal tags on some exported bacterial proteins complete the fold of one socket protein…*

### Q1. Did the socket let many proteins independently shrink a whole domain to a single strand?

Protein interaction networks might arise through loss of sequence, without new binding sites evolving. Homologs of some tagged proteins carry the whole jelly roll, and a stop codon after its first strand could leave a tag that borrows the rest from a socket. Some *Arabidopsis* RNA editing factors are likewise proposed to borrow a domain from one shared partner [15], and theory suggests such dependence is unlikely to reverse [16]. Finding repeated truncations, not copies of one tag, could reveal a socket-driven evolutionary ratchet.

### Q2. Does a cohesin tether dozens of proteins to the cell indirectly, using dockerin-bearing sockets as adaptors?

Bacterial surface anchors may determine the location of far more proteins than they bind. About a third of sockets bear a dockerin, and the cohesin protein encoded beside most of these sockets might anchor them, thereby holding their tagged partners. In *Ruminococcus flavefaciens*, a cohesin protein with a sortase signal appears to help anchor the cellulosome [17], an enzyme complex to which a dockerin-bearing adaptor seems to attach further proteins [18]. An answer could reveal one control point for keeping or releasing dozens of exported proteins.

## Data sources

### D1. GTDB genome set

199,214 genomes, one per species, bacteria and archaea, searched for sockets, tags, and whole domains

### D2. Ahniella affigens chromosome

Closed *Ahniella affigens* chromosome with the socket operon and 87 tagged genes

- [GCF_003015185.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003015185.1/)
- [NZ_CP027860.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP027860.1)

### D3. Multivoradales tag, socket

Multivoradales contigs with a Trp-carrying tag and a Trp-less socket

- [JALCBJ010000087.1](https://www.ncbi.nlm.nih.gov/nuccore/JALCBJ010000087.1)
- [JALCBJ010000144.1](https://www.ncbi.nlm.nih.gov/nuccore/JALCBJ010000144.1)

### D4. Fen-336 whole domain

Fen-336 contig carrying a whole jelly-roll domain

- [JBGPBV010000002.1](https://www.ncbi.nlm.nih.gov/nuccore/JBGPBV010000002.1)

### D5. AlphaFold structure models

Predicted models of whole domains, sockets, and the cohesin-like partner

- [A0A7C5G353](https://www.uniprot.org/uniprotkb/A0A7C5G353)
- [D9PLQ0](https://www.uniprot.org/uniprotkb/D9PLQ0)
- [A0A0Q9L7W7](https://www.uniprot.org/uniprotkb/A0A0Q9L7W7)
- [A0A357KMR9](https://www.uniprot.org/uniprotkb/A0A357KMR9)
- [A0A1G6YD17](https://www.uniprot.org/uniprotkb/A0A1G6YD17)
- [A0A7W8FZL3](https://www.uniprot.org/uniprotkb/A0A7W8FZL3)

### D6. Reference crystal structures

Cip1, TtX122B, one socket model’s best match (6SXT), and a cohesin (2Y3N)

- [3ZYP](https://www.rcsb.org/structure/3ZYP)
- [8Q2A](https://www.rcsb.org/structure/8Q2A)
- [6SXT](https://www.rcsb.org/structure/6SXT)
- [2Y3N](https://www.rcsb.org/structure/2Y3N)

## References

1. Sauer et al. 1999, Science. “Structural Basis of Chaperone Function and Pilus Biogenesis.” The 2.4 Å PapD-PapK structure showed the chaperone donating its G1 strand to complete the subunit’s immunoglobulin-like fold, suggesting subunits complete neighbors’ folds in pili. [Link](https://doi.org/10.1126/science.285.5430.1058)
2. Denic et al. 2026, bioRxiv. “A short C-terminal plug motif in a conserved type 4 pilus component controls pilus-tip localisation and filament biogenesis.” In *Neisseria meningitidis*, crystallography showed PilC’s 12-residue C-terminal plug binding minor pilin PilK by β-strand augmentation, stabilizing PilK and enabling pilus-tip localization and biogenesis. [Link](https://doi.org/10.64898/2026.09.18.752573)
3. Zakeri et al. 2012, Proceedings of the National Academy of Sciences. “Peptide tag forming a rapid covalent bond to a protein, through engineering a bacterial adhesin.” Splitting an isopeptide-bonded *Streptococcus pyogenes* FbaB domain yielded SpyTag and SpyCatcher, which formed an irreversible covalent amide bond within minutes across diverse conditions. [Link](https://doi.org/10.1073/pnas.1115485109)
4. Shultis et al. 2006, Science. “Outer Membrane Active Transport: Structure of the BtuB:TonB Complex.” Solved the BtuB–TonB C-terminal domain structure, showing the BtuB Ton-box forming a beta strand added to TonB’s beta sheet, consistent with mechanical pulling. [Link](https://doi.org/10.1126/science.1127694)
5. Shibata et al. 2020, Nature Microbiology. “Structure of polymerized type V pilin reveals assembly mechanism involving protease-mediated strand exchange.” Structure of polymerized type V pilin reveals assembly by protease-mediated strand exchange. [Link](https://doi.org/10.1038/s41564-020-0705-1)
6. Roske et al. 2023, Proceedings of the National Academy of Sciences. “TapA acts as specific chaperone in TasA filament formation by strand complementation.” Proposed that TapA starts TasA filament formation by strand complementation. [Link](https://doi.org/10.1073/pnas.2217070120)
7. Gu et al. 2023, Science. “The midnolin-proteasome pathway catches proteins for ubiquitination-independent degradation.” AlphaFold predictions and mutagenesis indicated that midnolin’s Catch domain captured hydrophobic, otherwise unstructured regions of diverse nuclear substrates as a beta strand completing a five-stranded antiparallel sheet. [Link](https://doi.org/10.1126/science.adh5021)
8. Fenn et al. 2026, Nature Communications. “BAM-BepA complexes in outer membrane protein quality control.” Notes that BamA’s first strand pairs with the C-terminal β-signal of incoming outer-membrane proteins. [Link](https://doi.org/10.1038/s41467-026-75227-x)
9. Rajagopal et al. 2024, IUCrJ. “Structural dissection of two redox proteins from the shipworm symbiont *Teredinibacter turnerae*.” Crystal structures of two X122 domains from *Teredinibacter turnerae* proteins, including TtX122B at 2.2 Å, revealed β-jelly-roll folds resembling Cip1, PL20 lyases and lectins. [Link](https://doi.org/10.1107/s2052252524001386)
10. Jacobson et al. 2013, PLoS ONE. “The Crystal Structure of the Core Domain of a Cellulose Induced Protein (Cip1) from *Hypocrea jecorina*, at 1.5 Å Resolution.” The 1.5 Å structure of *Hypocrea jecorina* Cip1 revealed a jelly-roll fold with a structural calcium coordinated by Asp5 and Asn40 main chains, Glu7, Ser37, and bidentate Asp206. [Link](https://doi.org/10.1371/journal.pone.0070562)
11. Sleutel et al. 2025, Nature Communications. “Donor strand complementation and calcium ion coordination drive the chaperone-free polymerization of archaeal cannulae.” CryoEM of archaeal cannulae showed subunits polymerized by inserting donor β-strands into neighbors’ acceptor grooves, reinforced by calcium coordination; crystallography of a monomer suggested calcium also unblocks the grooves. [Link](https://doi.org/10.1038/s41467-025-64120-8)
12. Sleutel et al. 2026, bioRxiv. “From fibril to framework: *P. abyssi* AbpX illuminates a calcium-responsive family of microbial biomatrix proteins that form thermostable hydrogels.” CryoEM of *Pyrodictium abyssi* AbpX fibrils showed donor strand complementation polymerization without chaperones, with calcium ions sequestered at the donor strand–acceptor groove interface between protomers. [Link](https://doi.org/10.64898/2026.01.04.697558)
13. Haft et al. 2006, BMC Biology. “Exopolysaccharide-associated protein sorting in environmental organisms: the PEP-CTERM/EpsH system. Application of a novel phylogenetic profiling heuristic.” Comparative genomics identified a C-terminal PEP-CTERM sorting-like domain on diverse, unrelated proteins in outer-membrane bacteria, co-occurring with EpsH, proposed as a sortase-like exosortase. [Link](https://doi.org/10.1186/1741-7007-4-29)
14. Guo et al. 2025, mBio. “Myxosortase: an intramembrane protease that sorts MYXO-CTERM proteins to the cell surface.” In *Myxococcus xanthus*, the intramembrane protease MrtX cleaved the C-terminal MYXO-CTERM tag of TraA and MXAN_4924, and sufficed for cleavage in *Escherichia coli*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11980579/)
15. Andrés-Colás et al. 2017, Proceedings of the National Academy of Sciences. “Multiple PPR protein interactions are involved in the RNA editing system in Arabidopsis mitochondria and plastids.” In *Arabidopsis* mitochondria, DYW2 interacted with the RNA editing factor SLO2 and was proposed to provide the catalytic domain for SLO2-type factors in both mitochondria and chloroplasts. [Link](https://doi.org/10.1073/pnas.1705815114)
16. Lukeš et al. 2011, IUBMB Life. “How a neutral evolutionary ratchet can build cellular complexity.” A theoretical article argued that if mutations can make a self-sufficient component depend on a preexisting partner in multiple ways, dependence will arise and is unlikely to reverse. [Link](https://doi.org/10.1002/iub.489)
17. Rincon et al. 2005, Journal of Bacteriology. “Unconventional Mode of Attachment of the Ruminococcus flavefaciens Cellulosome to the Cell Surface.” *Ruminococcus flavefaciens* ScaE carried a sortase anchoring signal and a cohesin that bound the dockerin of ScaB, and appeared to help anchor the cellulosome to the cell envelope. [Link](https://doi.org/10.1128/jb.187.22.7569-7578.2005)
18. Rincón et al. 2004, Journal of Bacteriology. “ScaC, an Adaptor Protein Carrying a Novel Cohesin That Expands the Dockerin-Binding Repertoire of the Ruminococcus flavefaciens 17 Cellulosome.” Binding results suggested that *Ruminococcus flavefaciens* ScaC is an adaptor that attaches to the scaffold ScaA through its dockerin and expands the range of proteins bound. [Link](https://doi.org/10.1128/jb.186.9.2576-2585.2004)

## Related conjectures

- [188. Peptide repeats in a *Bifidobacterium* protein family may pair by a one-to-one code, like DNA bases](../../07-cellular-complexity/188-complementary-repeats-in-protein-hairpins/conjecture.md)
- [65. Repeated RSEΦR motifs may mark linkers or protease cleavage sites in large proteins of *Omnitrophales* bacteria](../../07-cellular-complexity/065-motif-in-large-bacterial-proteins/conjecture.md)
- [181. A ciliate may have turned an aerobic bacterium into an organelle using an N-terminal targeting sequence](../../07-cellular-complexity/181-candidate-organelle-in-a-ciliate/conjecture.md)
- [128. A reverse transcriptase in gut *Alistipes* bacteria may mutate surface-protein genes by recopying their 3′ ends](../../05-genome-rearrangement/128-hypervariable-bacterial-gene-ends/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). A naturally split jelly-roll domain may enable one protein to bind dozens of exported bacterial proteins (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/170

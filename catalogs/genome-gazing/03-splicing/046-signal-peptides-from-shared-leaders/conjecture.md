---
id: 46
title: "Trans-splicing may provide hundreds of unrelated proteins with signal peptides in acantharians or their symbionts"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Protists and algae", "RNA processing", "Protein structure", "Marine", "Splicing and RNA processing", "Trans-splicing", "Protein targeting", "Protists", "spliced-leader trans-splicing", "signal peptide", "marine protists", "Acantharian radiolarians (Rhizaria); paddle worms (Phyllodoce)", "Microbes", "Genes and RNA", "Proteins", "RNA reads", "DNA reads", "Single-cell data", "Genomes"]
related: [17, 169, 114, 226]
version: 3
released_at: "2026-12-17T16:19:17Z"
source: "https://conjectures.claude.com/genome-gazing/46"
---

# 46. Trans-splicing may provide hundreds of unrelated proteins with signal peptides in acantharians or their symbionts

## Teaser

Unrelated mRNAs from marine plankton begin with variants of the same coding sequence, yet this sequence is rarely found just upstream of their genes.

## Significance if true

A secreted protein and the signal peptide that directs its export are normally encoded by the same gene. If the conjecture is correct, many unrelated proteins in some acantharians (single-celled marine plankton), or in a symbiont that lives inside them, would instead obtain their signal peptides from separate genes. Trans-splicing, which joins exons from different RNA molecules, would add the predicted peptide’s coding sequence systematically rather than in isolated cases. This sequence is found on hundreds of different mRNAs and, unlike control sequences, is nearly always in frame. Gaining or losing a single splice site could thus change whether a protein is secreted.

## Summary

Trans-splicing adds a short noncoding 5′ exon, the spliced leader, to mRNAs in several lineages [1][2][3] and can also supply a start codon [4] or coding exons [5]. Signal peptides in particular have been supplied by engineered trans-splicing [6] and predicted in human chimeric RNAs [7], and DNA recombination probably supplies them to many msg genes in *Pneumocystis* [8][9]. Tara Oceans seawater metatranscriptomes and single-cell RNA-seq of acantharians now reveal a family of longer leaders that encode a predicted signal peptide. These leaders are joined to hundreds of unrelated mRNAs, nearly always in frame (Fig. 1a). The reading frame stayed open for 50 codons after the leader in 97% of 3,717 seawater mRNAs, compared with 27% after decoy (control) sequences (Fig. 1b). In DNA, however, the leaders were rarely found just upstream of the genes for these mRNAs (Fig. 1c). Some acantharians, or a symbiont inside them, may thus trans-splice the leaders from separate donor genes, providing hundreds of unrelated proteins with a start codon and a predicted signal peptide (Fig. 1a).

![A typical gene encodes its own signal peptide, whereas in an acantharian or its symbiont a leader from a separate donor gene is joined to many unrelated mRNAs, with trans-splicing, signal peptides and secretion dashed as proposed, above bars showing that the leaders are nearly always in frame in RNA but rarely found just upstream of recipient genes in DNA.](figures/figure.svg)

**Fig. 1.** Some acantharians (single-celled marine plankton), or a symbiont, may trans-splice leaders (5′ sequences encoding a predicted signal peptide) onto hundreds of unrelated mRNAs. (a) Typically, one gene encodes both a secreted protein and its signal peptide (blue). Trans-splicing would instead join the leader (orange) from a separate donor gene to mRNAs of recipient genes (A–C). Solid lines mark observations, and dashes mark proposed steps and products. (b) The reading frame stayed open for 50 codons after the leader in 97% of 3,717 seawater mRNAs, compared with 27% after decoys, which are control sequences from the same scan but were counted more loosely (up to three mismatches near an end, or one anywhere in a contig). (c) In seawater DNA, a leader exon was found upstream of only 1 of 60 candidate recipient genes with over 2.4 kb of upstream sequence. In the positive control, this exon was found on 15 of 16 reads selected for nearby donor sequence. However, other known exons were detected less reliably, so some leader exons could have been missed.

## Outcome

_None._

## Evidence

### E1. Seawater metatranscriptomes reveal a family of leaders that encode a predicted signal peptide and are joined in frame to hundreds of unrelated mRNAs.

A search of Tara Oceans assemblies found variants of one leader, about 140 nucleotides long, at the 5′ ends of different recipient mRNAs. One mixed sample contained about 500 recipients, and each of nine single acantharian cells contained 90–251. The leader itself was traced to the 5′ ends of intron-containing genes, termed donors. As expected of a coding sequence, its variants showed most of the possible synonymous changes (30 of 37) but only one-quarter of the nonsynonymous ones (29 of 116). The leader’s reading frame also continued into the recipient, staying open for 50 codons in 97% of 3,717 seawater mRNAs, compared with 27% after decoy sequences (Fig. 2a). Translation from the leader’s start codon would therefore place a 17-residue peptide at the N terminus of the recipient protein. A custom weight matrix classed all ten tested variants of this peptide as signal peptides. Consistent with this prediction, 59% of 204 annotated recipients belonged to protein families that are secreted in other eukaryotes (Fig. 2b). The corresponding share was 9–39% among the recipients of four control leaders from other organisms, with the highest value coming from a small sample. Many unrelated proteins could thus begin with variants of one predicted signal peptide.

![Beside a drawing of leaders joined in frame to unrelated mRNAs and of their predicted signal peptide, two bars show 59% of 204 annotated recipients in secreted protein families, against 9–39% for four control leaders.](figures/ev-rna-chart.svg)

**Fig. 2.** In seawater metatranscriptomes, 5′ leader sequences encoding a predicted signal peptide are joined to unrelated mRNAs, termed recipients. (a) The reading frame stays open for 50 codons more often after leaders than after decoys, which are control sequences from the same scan counted under looser match rules. Dashes mark proposed translation. (b) Of 204 annotated recipients, 59% belong to protein families secreted in other eukaryotes (42% when each family is counted once). The corresponding share is 9–39% for recipients of four control leaders from other organisms, with the highest value from a small sample.

**Limitations.** Sequence predictions alone do not show that the peptide is translated or directs export. With each protein family counted once, the recipients’ secreted share falls to 42%, versus at most 19% for the four controls.

- **Data:** Tara Oceans metatranscriptomes (D1); Pfam-A; Swiss-Prot
- **Inputs:** Assemblies of 236 public Tara Oceans metatranscriptome runs (986 for the secreted shares), including the sample richest in recipients (ERR1719483 and ERR1719196), and deep RNA-seq of nine single acantharian cells. For checking leader–recipient junctions, 169 TruSeq runs and long (Nanopore) cDNA reads. Pfam-A profiles and eukaryotic Swiss-Prot entries, with 378 known signal peptides used to train the weight matrix and 379 held out.
- **Method:** In an exploratory analysis, a custom program located 16-nucleotide leader sequences or decoys in the assemblies, and the downstream frame was checked for stop codons. Leaders were counted at up to one mismatch near a contig’s 5′ end, excluding donors, and decoys at up to three mismatches near an end or one anywhere (27–35% open across the three frames; 83% of 753 for leaders farther inside contigs). Separately, leaders in 240 runs were extended upstream along assembly graphs to read the encoded peptide. For the secreted shares, contigs bearing a leader or control leader in 986 runs were extended downstream, and the longest protein starting at a methionine within about 70 codons of the leader was clustered (MMseqs2, 90% identity) and annotated (pyhmmer; 180,000 of 528,518 clusters). The stricter single-cell count required five reads per recipient. Peptides were scored with a von Heijne-type weight matrix (positions −13 to +2, threshold 6.5). A Pfam family was counted as secreted if at least half of its eukaryotic Swiss-Prot members (minimum five) had signal peptides.
- **Outputs:** Recipient counts for each cell and sample (8,338 contigs across 168 Tara Oceans runs), the percentage of open frames, and each leader’s share of recipients in secreted families. For each leader variant, its substitutions and signal peptide score.

### E2. Single-cell RNA-seq and intron structure favor acantharians as the source of the leaders, but codon usage and closest homologs leave open a symbiont origin.

In single-cell RNA-seq from three studies of acantharians, the leader was detected in 86 of 103 libraries of isolated cells, although not in every lineage. By contrast, cultured algae, including known symbionts of acantharians, contained at most traces of it. Because RNA from an isolated cell could still come from a symbiont, recipient genes were compared with the presumed host genome, the most abundant one in amplified acantharian DNA. Recipient introns were short, like those of this genome, and usually ended in the same motif, TGAG. This ending occurred in 75% of 93 recipient introns and in 83% of all introns in the amplified DNA, compared with 0–10% of introns in foraminiferan, dinoflagellate, and haptophyte genomes (Fig. 3a). These results favor a host origin and argue against the known dinoflagellate and haptophyte symbionts. Unlike their introns, however, the coding sequences of recipients differed from those of host genes. A codon usage classifier assigned only 25% of recipients to the host, compared with 72% of host genes that were held out as a control (Fig. 3b). Likewise, only 9% of 140 recipient mRNAs had their closest non-acantharian homolog in Rhizaria, the group to which acantharians belong, compared with 26% and 42% of cysteine-rich proteins from the acantharians *Phyllostaurus* and *Astrolonche*, respectively. However, this comparison was not matched by protein family. In another count against 39 transcriptomes, six of them from other radiolarians, the shares were 48% of 119 recipients and 74% of 258 acantharian-like control proteins selected for conservation. In family-matched controls with those radiolarians omitted, the closest match was in Rhizaria for 15 of 41 recipients and 12 of 40 radiolarian homologs. With those radiolarians included, the closest match was in Rhizaria for 24 of 60 alveolate homologs of up to 45 recipients (in alveolates for 28, compared with 33 of the 119 recipients). Dinoflagellate RNA in some rhizarian runs could affect both controls. In these families, closest homologs therefore may not distinguish host from symbiont, and an unidentified resident symbiont remains a possible source.

![Two bar charts show that 75% of 93 recipient introns and 83% of introns in amplified acantharian DNA end in TGAG, against 0–10% in foraminiferan, dinoflagellate and haptophyte genomes, whereas codon usage assigns only 25% of recipients to the host, against 72% of held-out host genes.](figures/ev-owner-chart.svg)

**Fig. 3.** Recipient genes, whose mRNAs carry the spliced leader, resemble presumed acantharian host genes in intron endings but not in codon usage, leaving open a symbiont origin. (a) The motif TGAG ends 83% of introns in amplified acantharian DNA and 75% of 93 recipient introns, compared with 0–10% of introns in control genomes of foraminiferans, dinoflagellates, and haptophytes. The last two groups include known acantharian symbionts. (b) A codon usage classifier assigned 25% of recipient genes to the host, compared with 72% of host genes held out from training as a control.

**Limitations.** Detecting the leader in single cells cannot exclude a symbiont living in every cell. Only a shared intron ending ties recipient genes to the host genome, and that comparison covered few recipients and was inconclusive.

- **Data:** Picked acantharian cells (D4); Acanthometra amplified DNA (D2); Algal culture RNA
- **Inputs:** Single-cell RNA-seq from 103 libraries of isolated cells (PRJNA763349 and two other studies). Further RNA data from 15 algal culture runs, an *Amphilonche* run (SRR1734678), and the swarmer (ERR16775715, ERR16775721, ERR16775722) and cyst (ERR16775717, ERR16775718) samples of PRJEB77000. For the intron comparison, amplified *Acanthometra* DNA (SRR16203514). For the homolog comparison, 140 recipient mRNAs and cysteine-rich proteins of *Phyllostaurus* and *Astrolonche*.
- **Method:** Leader–recipient junctions and donor k-mers were sought in reads from each cell and from the control algal cultures. Cultured symbionts, swarmers, and cysts were also searched for the leader. Recipient and presumed host introns were compared in length and 3′ end, and TGAG endings were counted separately in foraminiferan, dinoflagellate, and haptophyte genomes. A custom classifier scored codon usage, with held-out host genes as the control. The closest non-acantharian homolog of each sequence was classified by taxonomic group. The first reference (4.7 million eukaryotic proteins) held many alveolate datasets but only two small polycystine radiolarian ones. In the second count, run once, a custom program aligned the first 500 residues of 306 recipient proteins (ERR1719483) and 450 control proteins (SRR15902108) to RNA-seq contigs. These contigs came from five polycystine runs (ERR3497289, SRR7533167, ERR2034987, ERR2034991, and ERR12765204), one *Sticholonche* run (SRR5929439), and five foraminiferan, five other rhizarian, 11 alveolate, and 12 other runs. Each control protein was at least 85% identical to a match in ERR1719483 that was also at least 80% identical to one in SRR30643597. Shares are of proteins with a match of at least 60 bits, classed by the organism named for the run, although one polycystine and two foraminiferan runs (SRR7533167, SRR1300475, and SRR1296887; 7 of the recipients’ 57 rhizarian matches) also contained dinoflagellate spliced leaders. For family-matched controls, homologous segments for 45 recipients with strong matches were searched in the same way, omitting their own group (radiolarians) or run (alveolates).
- **Outputs:** The number of junctions in each cell, the codon usage class (host or non-host) of each gene, and the percentage of each sequence set whose closest non-acantharian homolog was in Rhizaria.

### E3. Amplified acantharian DNA and long DNA reads from seawater rarely show a leader exon just upstream of recipient genes, a scarcity expected under trans-splicing.

The DNA upstream of recipient genes was searched for a leader exon, which should be present if the leader is added by cis-splicing or has spread by duplication, as a signal sequence did in *Schistosoma* [10]. Amplified acantharian DNA contained two complete donor genes and, on separate contigs, 278 candidate recipients, identified by short matches to recipient mRNAs from other cells. A leader exon was not detected upstream of any of these candidates. However, the exon could have been missed, because the contigs, some of them possibly chimeric, extended a median of only about 250 nucleotides upstream, whereas donor introns can span 5.2 kb or more. Long DNA reads from seawater, 115 of which contained a candidate recipient, reached farther upstream than these contigs. Two of the 115 reads had a donor gene immediately upstream, but the other 113 did not show a leader exon in their upstream sequence (median 1.8 kb). For most recipients, the two datasets thus argue against a nearby exon as the source of the leader.

**Limitations.** Scarcity of nearby leader exons does not exclude cis-splicing from a distant shared exon. Nearby exons may also have been missed, because an independent analysis found a known exon on only 2 of 8 control reads.

- **Data:** Acanthometra amplified DNA (D2); Sea-water HiFi DNA (D3); Picked acantharian cells (D4); Tara Oceans metatranscriptomes (D1)
- **Inputs:** Contigs of amplified acantharian DNA from runs SRR16203514 (three pooled *Acanthometra* cells, 264 candidate recipients) and SRR27444571 (14 candidates). Long DNA reads from seawater HiFi runs ERR16662438 to ERR16662440 (PRJEB107967). Single-cell RNA-seq runs SRR30643596, SRR30643597, SRR30643600, SRR30643604, and SRR30643606. For the second analysis, raw reads from all five DNA runs and from six RNA runs (ERR1719483, ERR1719196, SRR15902082, SRR15902108, SRR10997199, and SRR30643597). For the further search and the control with ordinary exons, also seawater HiFi run ERR16662437 (PRJEB107967).
- **Method:** Custom programs searched the amplified DNA for recipient starts (the sequences that follow the leader in RNA), requiring a preceding AG splice acceptor and allowing two mismatches. A different list of candidate starts was used for the long reads. A start was counted as confirmed in RNA if at least three RNA reads joined it to a sequence other than its upstream DNA and at least 70% of them carried the leader’s last 12 nucleotides (up to four mismatches). This rule was set post hoc to include leader variants; with two mismatches, at most 17 of the 21 reads extending more than 2.4 kb upstream would qualify (bound, 16% or more). RNA reads (at most about 12 Gb per run) came from 12 Tara Oceans runs (ERR1719176, ERR1719285, ERR1719317, ERR1719350, ERR1719354, ERR1719361, ERR1719373, ERR1719376, ERR1719394, ERR1719483, ERR1719485, and ERR1740123) and 12 single-cell runs (SRR10997197, SRR10997199, SRR10997200, SRR10997202, SRR10997217, SRR15902073, SRR15902102, SRR15902103, SRR15902108, SRR30643596, SRR30643597, and SRR30643604), most of which also supplied candidate starts. The DNA upstream of each start was then scanned for leader exons. A second, independent analysis of the same DNA runs located starts by exact 24-nucleotide match, with a donor’s upstream exon as the positive control. The further search of the long reads (ERR16662437 to ERR16662440) used 4,342 starts drawn from Tara Oceans assemblies, raw RNA reads, and long cDNA reads (ERR16664152, ERR16664153, and ERR16664155 to ERR16664157). It located 131 starts by exact 24-nucleotide match after an AG (154 matches, because some starts matched more than once), whereas another 134 matches, to 26 candidate sequences, lacked AG and were set aside. Upstream of the 131 starts, it then sought the leader’s last 16 nucleotides followed by GT (three mismatches allowed). Starts counted as mostly joined if at least five RNA reads crossed them and more than half carried the leader. About 100 of the matches without AG (11 sequences, one of them also among the 33 starts read beyond 5 kb) directly followed DNA resembling the leader’s last 16 nucleotides (up to two mismatches). Chance resemblance is likely, because candidates came from any contig with such a sequence. In the one read examined per sequence, the preceding 24 nucleotides did not resemble the leader’s previous exon, and the leader’s reading frame closed within 20 codons for eight sequences. One sequence (65 matches) lies antisense to a *ccsA*-like gene. For the control with ordinary exons, randomly sampled long cDNA reads of any organism (ERR16664152 and ERR16664156; open reading frame of at least 150 codons) were aligned with minimap2 to long DNA reads from ERR16662437, ERR16662438, and ERR16662440. The last 16 nucleotides of the exon preceding each GT–AG intron of 1–5 kb were then sought in the same way (288 introns from 130 cDNA reads, one per read and 50-nucleotide length class).
- **Outputs:** For each candidate recipient, the length of upstream sequence and whether it showed a leader exon. For each donor gene, its exon structure.

### E4. Genomes and RNA of two paddle worm species reveal a separate but analogous case, in which signal-peptide-like exons and their recipients mostly lie on different chromosomes.

A similar system was mapped in two paddle worms (*Phyllodoce*, marine annelids), whose genomes, unlike the fragmented acantharian DNA, are assembled into chromosomes. Small sets of donor genes in these species contain exons that encode a signal-peptide-like sequence, as judged from hydrophobicity alone. In RNA, these signal exons were joined to 45 recipient exons, which belonged to secreted protein families wherever the family was known. The joined form made up 88–100% of spliced reads at nearly all recipients with enough coverage. In the genomes, however, 40 of the 45 recipients lay on a different chromosome from their donors. Consistent with this separation, the 832 long DNA molecules that carried a signal exon did not show a recipient within the roughly 7 kb examined. Thus, although cis-splicing probably occurs at a few sites, it cannot explain how most recipients acquire their signal exon.

**Limitations.** The worms offer only an analogy, because their donors appear unrelated to those of acantharians. Three unrelated animals used as mis-mapping controls showed equally high shares of joined reads, although their apparent donors had few recipients.

- **Data:** Paddle worm genome assemblies; Paddle worm RNA (D5); Long DNA molecules
- **Inputs:** Chromosome-level assemblies and RNA reads of *Phyllodoce laminosa* and *P. medipapillata*, including 68.2 million reads of poly(A) RNA from one adult *P. laminosa* (ERR15381756). A set of 832 long DNA molecules that carried a signal exon.
- **Method:** Signal and recipient exons were mapped to each genome assembly. Raw RNA reads were then classed as unspliced, joined to a signal exon, or joined to another exon, according to the 24 nucleotides before each recipient exon and after each signal exon. Recipients were also sought on the long DNA molecules.
- **Outputs:** For each recipient exon, its chromosome and the share of spliced reads joined to a signal exon (in total, 8,710 of 8,863 spliced fragments in *P. laminosa*).

## Validation

_None._

## Follow-ups

*If trans-splicing gives hundreds of proteins a signal peptide in some acantharians or an endosymbiont…*

### Q1. Does an RNA element upstream of the splice site determine which proteins receive the signal peptide?

With a shared signal peptide, the splicing machinery would determine a protein’s destination. Indiscriminate splicing could misroute cytosolic proteins, but 59% of annotated recipients (42% counting each family once) belong to secreted protein families, as though their transcripts were marked. In the nematode *Caenorhabditis elegans*, an intron lacking its 5′ splice site can attract one spliced leader [11], whereas a specialized leader requires a specific upstream element [12]. A similar element in recipients could reveal a protein-sorting signal written in RNA and discarded before translation.

### Q2. Did recipient genes become locked into trans-splicing by losing their own, newly redundant signal peptides?

One puzzle of evolution is why cells depend on elaborate mechanisms where simple ones would do. Many recipient genes belong to families secreted in other eukaryotes and may once have begun with their own signal-peptide exon. A leader that can compete with ordinary splicing [13], as in the flatworm *Schistosoma mansoni*, could substitute for that exon, letting mutations erode it harmlessly. Remnants of such exons might show how redundancy becomes dependence, a change that theory suggests is unlikely to reverse [14].

## Data sources

### D1. Tara Oceans metatranscriptomes

Ocean RNA runs from Tara Oceans; richest acantharian sample shown

- [ERR1719483](https://www.ebi.ac.uk/ena/browser/view/ERR1719483)
- [ERR1719196](https://www.ebi.ac.uk/ena/browser/view/ERR1719196)

### D2. Acanthometra amplified DNA

Amplified genomic DNA of pooled *Acanthometra* cells and a sorted acantharian cell

- [SRR16203514](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16203514)
- [SRR27444571](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27444571)

### D3. Sea-water HiFi DNA

PacBio HiFi long reads of seawater DNA

- [PRJEB107967](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB107967)
- [ERR16662437](https://www.ebi.ac.uk/ena/browser/view/ERR16662437)
- [ERR16662438](https://www.ebi.ac.uk/ena/browser/view/ERR16662438)
- [ERR16662439](https://www.ebi.ac.uk/ena/browser/view/ERR16662439)
- [ERR16662440](https://www.ebi.ac.uk/ena/browser/view/ERR16662440)

### D4. Picked acantharian cells

RNA of individually picked acantharian cells and of swarmer and cyst samples

- [PRJNA763349](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA763349)
- [SRR10997199](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10997199)
- [SRR30643596](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30643596)
- [SRR30643597](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30643597)
- [SRR30643600](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30643600)
- [SRR30643604](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30643604)
- [SRR30643606](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30643606)
- [PRJEB77000](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB77000)
- [ERR16775715](https://www.ebi.ac.uk/ena/browser/view/ERR16775715)
- [ERR16775717](https://www.ebi.ac.uk/ena/browser/view/ERR16775717)
- [ERR16775718](https://www.ebi.ac.uk/ena/browser/view/ERR16775718)
- [ERR16775721](https://www.ebi.ac.uk/ena/browser/view/ERR16775721)
- [ERR16775722](https://www.ebi.ac.uk/ena/browser/view/ERR16775722)

### D5. Paddle worm RNA

Poly(A) RNA of one adult *Phyllodoce laminosa* mid body

- [ERR15381756](https://www.ebi.ac.uk/ena/browser/view/ERR15381756)

## References

1. Matsuo et al. 2018, PLoS ONE. “Characterization of spliced leader trans-splicing in a photosynthetic rhizarian amoeba, *Paulinella micropora*, and its possible role in functional gene transfer.” *Paulinella micropora* carried a short 28–33-nt spliced leader from noncoding SL RNA genes, added to 27 genes of diverse functions without detectable functional bias. [Link](https://doi.org/10.1371/journal.pone.0200961)
2. Gabr et al. 2022, Journal of Phycology. “Hypothesis: Trans‐splicing Generates Evolutionary Novelty in the Photosynthetic Amoeba *Paulinella*.” Internal spliced-leader addition in *Paulinella micropora* truncated transcripts, predictedly removing mitochondrial targeting peptides and one chromatophore transit peptide, potentially retargeting proteins to the cytoplasm. [Link](https://doi.org/10.1111/jpy.13247)
3. Hastings 2005, Trends in Genetics. “SL trans-splicing: easy come or easy go?” Reviewed whether spliced-leader trans-splicing is ancestral or arose independently, noting the chordate phylum contains both trans-splicing and non-trans-splicing major groups. [Link](https://doi.org/10.1016/j.tig.2005.02.005)
4. Parkinson et al. 2012, PLoS Neglected Tropical Diseases. “A Transcriptomic Analysis of *Echinococcus granulosus* Larval Stages: Implications for Parasite Biology and Host Adaptation.” In *Echinococcus granulosus*, 143 of 187 spliced-leader-bearing clusters were predicted to be full length using the leader’s 3′ AUG as putative start codon, supporting its role as initiation methionine. [Link](https://doi.org/10.1371/journal.pntd.0001897)
5. Tikhonov et al. 2018, Nucleic Acids Research. “Conserved sequences in the *Drosophila* mod(mdg4) intron promote poly(A)-independent transcription termination and trans-splicing.” The *Drosophila* *mod(mdg4)* locus produces more than 30 mRNAs by trans-splicing common exons to variable 3′ exons. [Link](https://doi.org/10.1093/nar/gky716)
6. Wang et al. 2009, Molecular Therapy. “Trans-splicing Into Highly Abundant Albumin Transcripts for Production of Therapeutic Proteins In Vivo.” Trans-splicing into mouse albumin exon 1 pre-mRNA produced human apoA-I, an HPV16-E7 single-chain antibody, and functional FVIII correcting hemophilia A mice. [Link](https://doi.org/10.1038/mt.2008.260)
7. Frenkel-Morgenstern et al. 2012, Genome Research. “Chimeras taking shape: Potential functions of proteins encoded by chimeric RNA transcripts.” Human chimeric RNAs encoded predicted signal peptides more often than expected, which was proposed to alter protein localization. [Link](https://doi.org/10.1101/gr.130062.111)
8. Sunkin & Stringer 1996, Molecular Microbiology. “Translocation of surface antigen genes to a unique telomeric expression site in *Pneumocystis carinii*.” The single-copy telomeric UCS was linked to different MSG genes in different *Pneumocystis carinii* organisms, suggesting recombination forming UCS–MSG junctions, possibly by reciprocal exchange. [Link](https://doi.org/10.1046/j.1365-2958.1996.375905.x)
9. Schmid-Siegert et al. 2017, mBio. “Mechanisms of Surface Antigenic Variation in the Human Pathogenic Fungus *Pneumocystis jirovecii*.” In *Pneumocystis jirovecii*, *msg-I* genes lacked signal peptides and were expressed by recombining at a 33-bp CRJE into a single-copy UCS carrying promoter and leader. [Link](https://doi.org/10.1128/mbio.01470-17)
10. Mbanefo et al. 2012, BMC Genomics. “Origin of a novel protein-coding gene family with similar signal sequence in *Schistosoma japonicum*.” A signal sequence shared by *Schistosoma japonicum* egg genes, first ascribed to alternative or trans-splicing, arose from dispersed duplication of one locus, likely via retrotransposon-mediated non-allelic homologous recombination. [Link](https://doi.org/10.1186/1471-2164-13-260)
11. Conrad et al. 1991, Molecular and Cellular Biology. “Insertion of part of an intron into the 5′ untranslated region of a Caenorhabditis elegans gene converts it into a trans-spliced gene.” In *Caenorhabditis elegans*, inserting an intron fragment with its 3′ splice site into a transgene’s 5′ untranslated region caused most of the transgene’s transcripts to receive the SL1 leader. [Link](https://doi.org/10.1128/mcb.11.4.1921)
12. Lasda et al. 2010, Genes & Development. “Polycistronic pre-mRNA processing in vitro: snRNP and pre-mRNA role reversal in trans-splicing.” In *Caenorhabditis elegans* embryo extracts, trans-splicing of SL2, the leader for downstream genes in operons, required a stem-loop and sequence motif about 50 nucleotides before the splice site. [Link](https://doi.org/10.1101/gad.1940010)
13. Boroni et al. 2018, Scientific Reports. “Landscape of the spliced leader trans-splicing mechanism in Schistosoma mansoni.” In *Schistosoma mansoni*, alternative trans-splicing sites occurred along the length of genes, including introns where spliced leader addition competed with cis-splicing for the same acceptor. [Link](https://doi.org/10.1038/s41598-018-22093-3)
14. Lukeš et al. 2011, IUBMB Life. “How a neutral evolutionary ratchet can build cellular complexity.” A theoretical paper argued that complexity might evolve by a neutral ratchet when cellular components can become dependent on others in multiple ways, making a return to independence unlikely. [Link](https://doi.org/10.1002/iub.489)

## Related conjectures

- [17. Paddle worms may trans-splice signal-peptide-like exons onto RNAs from genes on other chromosomes](../../03-splicing/017-shared-signal-peptide-like-exons-in-paddle-worms/conjecture.md)
- [169. A herpesvirus of bichir fish may donate one exon to hundreds of host mRNAs by trans-splicing](../../03-splicing/169-possible-virus-to-host-trans-splicing/conjecture.md)
- [114. A ciliate long noncoding RNA may donate a spliced leader and select some targets by base-pairing](../../03-splicing/114-shared-leader-on-ciliate-mrnas/conjecture.md)
- [226. Some unlinked genes in a calcareous sponge may share 3′ coding exons by trans-splicing](../../03-splicing/226-shared-exons-in-a-sponge/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Trans-splicing may provide hundreds of unrelated proteins with signal peptides in acantharians or their symbionts (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/46

---
id: 66
title: "A fungal mitochondrial code may split normally synonymous codons AGU and AGC between serine and arginine"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Fungi", "Code and translation", "Organelles and symbiosis", "Genetic code and translation", "Codon reassignment", "Mitochondria", "tRNA", "Molecular evolution", "Mitochondrial biology", "Genetic code", "An unnamed fungus known only from DNA of the water strider Aquarius paludum", "Genes and RNA", "Evolution", "Genomes", "DNA reads", "RNA reads"]
related: [89, 199, 67, 30]
version: 1
released_at: "2026-12-17T16:19:29Z"
source: "https://conjectures.claude.com/genome-gazing/66"
---

# 66. A fungal mitochondrial code may split normally synonymous codons AGU and AGC between serine and arginine

## Teaser

One tRNA normally reads both codons as serine, but its gene is missing from this mitochondrial genome, where AGC aligns mainly with conserved arginines.

## Significance if true

In known genetic codes, two codons that differ only by a final U or C specify the same amino acid, because one tRNA reads both through wobble pairing. If the conjecture is correct, the mitochondria of a fungus found with water striders would split one such pair between two amino acids: AGU would keep its usual meaning, serine, whereas AGC would be read mainly as arginine. Wobble pairing would thus constrain the genetic code less than has been assumed.

## Summary

Even mitochondria, which have repeatedly reassigned codons [1], are not known to split a pair of U- and C-ending codons between two amino acids [2] (Fig. 1a). In *Escherichia coli*, however, an engineered tRNA with A instead of G at the wobble position can read AGU without detectably reading AGC [3]. Protein alignments now distinguish these two codons in the mitochondrial genome of a fungus known only from water strider DNA. At positions conserved in other mitochondria, AGU still favors serine, whereas 17 of 26 AGC codons align with arginine and none with serine (Fig. 1b). The genome also lacks the usual tRNA gene for this pair and instead encodes a putative serine tRNA with a wobble A (Fig. 1a). Together, these findings suggest that the fungus’s mitochondria may read AGC mainly as arginine while retaining AGU for serine.

![One tRNA with a wobble G usually reads AGU and AGC as serine, whereas in a fungus’s mitochondria a tRNA with a wobble A may read AGU as serine, leaving AGC to be read mainly as arginine, above bars showing AGC at conserved arginines.](figures/figure.svg)

**Fig. 1.** Mitochondria of a water strider-associated fungus may read AGU as serine but AGC mainly as arginine. (a) One serine tRNA normally reads both codons through its wobble base, which pairs with the third codon base. The fungus’s mitochondrial genome lacks this tRNA’s gene but encodes two tRNAs proposed (dashed) to split the pair: one may prefer AGU and the other may read AGC. Generic cloverleaves show anticodons 3′ to 5′. (b) At positions conserved in other mitochondria, the control serine codon AGU aligns with serine at 19 of 46 positions and arginine at 2, whereas AGC aligns with arginine at 17 of 26 and never with serine. Other amino acids are omitted.

## Outcome

_None._

## Evidence

### E1. Alignments of mitochondrial proteins from a fungus found with water striders show that AGC falls mainly at conserved arginines, whereas AGU still favors conserved serines.

DNA reads of the water strider *Aquarius paludum* [4] yielded a mitochondrial genome that was attributed to a fungus (here called the strider fungus) because the same sample contained a fungal 18S rRNA gene. Each codon’s meaning was inferred from the amino acids that other mitochondria conserve at the positions where the codon occurs. As expected for a serine codon, AGU aligned with serine at 19 of 46 conserved positions and with arginine at only 2. By contrast, AGC aligned with arginine at 17 of 26 such positions and never with serine (Fig. 2a), and another aligner gave a similar result (arginine at 14 of 18). Other pairs of U- and C-ending codons showed a far weaker contrast. Giving AGU and AGC separate meanings improved the fit to the alignments by 35–43 log-likelihood units, whereas the next-highest pair gained 4.4–5.0. Related fungi also tended to encode arginine where the strider fungus has AGC: at least one had a standard arginine codon (AGA or AGG) at 27 of 31 aligned AGC sites, compared with 1 of 92 AGU sites (Fig. 2b). The aligned AGC codons do not appear to be sequencing or assembly errors, because raw reads confirmed them all, and RAD-seq of sister strains from four more water striders agreed at every AGC site covered. Together, the results suggest that AGU and AGC differ in meaning.

![Bars show strider fungus AGU at serine in 19 and arginine in 2 of 46 conserved positions and AGC at arginine in 17 of 26 and never at serine, while at least one related fungus has an arginine codon at 27 of 31 AGC sites against 1 of 92 AGU sites.](figures/ev-codons-chart.svg)

**Fig. 2.** In mitochondria of a water strider-associated fungus (strider fungus), AGC, normally a serine codon, aligns mainly with conserved arginines, whereas the control serine codon AGU favors serines. (a) At conserved positions, where at least 70% of reference mitochondrial proteins share one amino acid, AGU aligns with serine in 41% of cases and arginine in 4%, compared with 0% and 65% for AGC. Other amino acids are omitted. (b) At least one related fungus has a standard arginine codon (AGA or AGG) at 1% of the strider fungus’s aligned AGU sites and 87% of its aligned AGC sites.

**Limitations.** Alignments do not measure decoding, so AGC could still be read as serine or edited into an arginine codon. AGC matched arginine significantly less often than standard arginine codons did with one of two aligners.

- **Data:** SRA sequencing runs; Swiss-Prot; UniRef/NR proteins; RefSeq mitochondrial proteins
- **Inputs:** The closed mitochondrial genome (17,485 nucleotides, 3,027 codons, about 63-fold depth), raw reads, and an 18S rRNA contig from SRA run SRR18108969. Double-digest RAD-seq runs from the same study [4]: four from other water striders (SRR18162664, SRR18162724, SRR18162738, and SRR18162637) and one with the specimen code of the source run (SRR18162579, not counted). Contigs of related fungi (SRR30026443, ERR13935110, ERR13935111, SRR27489549, SRR10334076, SRR34517041, SRR3400841, and SRR7080630). Reference proteins from Swiss-Prot (mitochondria of fungi, plants, protists, early-branching animals, and three bilaterians), UniRef/NR (84–207 per gene), and RefSeq (mitochondria of non-bilaterian eukaryotes, 63–257 per gene).
- **Method:** Translations with the codons AGY, UUY, AUY, CGN, and CUN masked were aligned to MAFFT-based profile HMMs in three setups: hmmsearch with Swiss-Prot references, and a custom frameshift-tolerant aligner with Swiss-Prot or UniRef/NR references. Sites were kept in the two highest posterior classes of hmmsearch (about 0.85 and above) or, for the custom aligner, when the eight codons on each side scored at least 3 nats, or 6 together with both sides above 0, and a position was counted as conserved if at least 70% of 10 or more references shared one residue. The hmmsearch test (arginine at 14 of 18 conserved AGC positions) and its threshold (60% arginine) were specified in advance, but were not independent of prior inspection of the counts. The custom aligner, the UniRef/NR references and the comparison of AGC with AGA and AGG (one-sided Fisher test) were exploratory. Codons of relatives from one clade were compared using the RefSeq references. Raw reads were counted by exact matches to the nucleotides flanking each AGC codon in a second gene annotation. The 18S rRNA contig was placed as sister to the Blastocladiales in a tree of 146 sequences from early-branching fungi and their relatives.
- **Outputs:** For each codon and alignment setup, residue counts at conserved positions and log-likelihoods of the 20 possible meanings. A 95% upper bound on the share of AGC sites that behave as serine.

### E2. RNA sequences of a related fungus from a creek tentatively favor arginine at AGC and do not show editing of this codon.

AGU and AGC were also compared in a relative of the strider fungus, using mitochondrial genes recovered from RNA sampled in a Pennsylvania creek. In this creek fungus, AGU again favored serine, aligning with it at 10 of 24 conserved positions and with arginine at only 2. AGC, which was rarer, instead aligned with arginine at 4 of 5 conserved positions (Fig. 3a). When all nine aligned AGC sites, conserved or not, were scored, arginine had the highest posterior probability of the 20 amino acids and was well ahead of serine. Because such a small sample could favor the wrong amino acid by chance, the same scoring was applied to sets of nine sites from codons of known meaning. Only about 0.01% of these sets favored a wrong amino acid as clearly as the AGC sites favored arginine. The RNA also allowed a direct test of whether AGC is edited to a standard arginine codon before translation. Strand-specific RNA-seq reads covered 18 in-frame AGC codons, including unaligned ones, and retained AGC at all of them (in 272 of 273 fragments; Fig. 3b). This result argues against such editing in the creek fungus.

![Bars show that creek fungus AGU aligns with serine at 10 and arginine at 2 of 24 conserved positions, whereas AGC aligns with arginine at 4 of 5, and that 272 of 273 RNA fragments retain AGC, leaving at most one that could be edited to a standard arginine codon.](figures/ev-creek-chart.svg)

**Fig. 3.** Mitochondrial RNA of a creek fungus tentatively favors arginine at AGC, normally a serine codon, and does not show AGC editing. (a) At positions conserved in other mitochondria, the control serine codon AGU aligns with serine at 10 of 24 positions (42%) and arginine at 2 (8%), whereas AGC aligns with arginine at 4 of 5 (80%). Remaining positions are omitted. (b) Of 273 RNA-seq fragments covering 18 in-frame AGC codons, 272 retain AGC, so at most one could carry the standard arginine codon expected from editing (dashed outline).

**Limitations.** Evidence from a single sample cannot rule out serine at many AGC sites. The probability of arginine fell to 0.69 or less when one gene was excluded, with lysine or asparagine close behind.

- **Data:** SRA sequencing runs; Swiss-Prot; UniRef/NR proteins
- **Inputs:** Contigs and strand-specific RNA-seq reads of the creek sample (SRA run SRR7080630), a second assembly of that sample (IMG/M scaffold set Ga0213857) and two short fragments from a separate DNA run (SRR17562740). The same genes and reference proteins as for the strider fungus.
- **Method:** Codons were masked, aligned and scored as for the strider fungus, with an equal prior on each of the 20 amino acids. Counts are from the frameshift-tolerant aligner with Swiss-Prot references. The hmmsearch setup and five criteria were specified in advance, whereas the second reference set was exploratory. At AGC, arginine had to rank first, reach a posterior of 0.99 and lead serine by at least 5 log-likelihood units (nats). At AGU, serine had to lead arginine by at least 5 nats. At most 1% of the overlapping sets drawn from known codons could give a wrong assignment with a lead as large as that of arginine over the runner-up. Editing was assessed by counting raw reads at in-frame AGC codons.
- **Outputs:** For each alignment setup, the best-supported meanings of AGC and AGU and their posterior probabilities. Read counts at each AGC site.

### E3. The strider fungus’s mitochondrial genome lacks the usual tRNA gene for AGU and AGC but encodes a putative serine tRNA with an altered wobble base.

A genome that splits AGU from AGC was expected to lack the usual serine tRNA (anticodon GCU), whose wobble G lets it read both codons (Fig. 1a). Indeed, this tRNA was not found among the 22 tRNA genes of the closed mitochondrial genome, although a related fungus from a fish gut encodes it. Only two of the 22 tRNAs correspond to codons that begin with AG, and both are predicted to form complete cloverleaves. One is a putative serine tRNA (anticodon ACU), whose wobble A was confirmed by all 67 raw reads covering it, and the other is an arginine tRNA (anticodon UCU) with a wobble U. Published experiments suggest how these two wobble bases could split the pair. In *Escherichia coli*, an engineered tRNA with an unmodified ACU anticodon read AGU with 9.4% efficiency but did not detectably read AGC [3]. Some other engineered tRNAs with a wobble A also preferred U-ending codons, although imperfectly [5][6][7]. By contrast, a wobble U can read any third base, including C, in fourfold degenerate codons of tobacco plastids [8]. In the strider fungus, the putative serine tRNA may thus prefer AGU, leaving AGC to be read mainly by the arginine tRNA (Fig. 1a).

**Limitations.** The putative serine tRNA could still read AGC, because wobble A usually becomes inosine, which pairs with C [3]. AGC favors serine in two fungi with both ACU and UCU tRNAs, judging from a few sites.

- **Data:** SRA sequencing runs
- **Inputs:** The strider fungus’s closed mitochondrial genome (SRA run SRR18108969). tRNA genes of the fish-gut relative (SRR30026443), a relative from a stream (an unclosed contig from ERR14374453), and further relatives (ERR17353884, SRR31616053, and IMG/M scaffold set Ga0671647). Mitochondrial AGC codons of mantis shrimp and of two fungi, the stream relative and *Metarhizium album*. Six fungal sets of at least 15 tRNA genes each, from *Coelomomyces* (SRR11006857 and ERR12379921), Ga0671647, and the RefSeq mitochondrial genomes of *Rhizopus*, *Blastocladiella*, and *Allomyces*.
- **Method:** tRNA genes were sought on both strands with tRNAscan-SE (organellar mode), ARAGORN, and a scan for any serine tRNA with the anticodon GCU or ACU. The two genes for AGN codons were folded manually, and the anticodon loop of one unidentified gene was checked for GCU. The ACU tRNA was assigned to serine from its anticodon and its serine-type acceptor stem. This identity was tested by finding its closest match in each of the six fungal tRNA sets. In an exploratory analysis, the AGC sites of ERR14374453 were compared with those of relatives.
- **Outputs:** The genome’s tRNA genes and their anticodons.

## Validation

_None._

## Follow-ups

*If a fungus’s mitochondria read AGU as serine but AGC mainly as arginine…*

### Q1. Did the arginine tRNA gain AGC by losing a chemical modification of its wobble U?

Codon meanings can depend on tRNA chemistry that gene sequences do not reveal. One anticodon modification appears to reassign a lysine codon [9] in starfish mitochondria, and another seems to restrict wobble U to A- and G-ending codons [10] in *Neurospora crassa* mitochondria. Without that restriction, the arginine tRNA could capture AGC while the better-matched serine tRNA keeps AGU. Because two other fungi have both tRNAs but apparently no split, an answer could show that one tRNA-modifying enzyme determines which of two genetic codes is used.

### Q2. Does a G in the middle position make U- and C-ending codons easier to split?

Base-pair stability may determine which new genetic codes can evolve. In *Escherichia coli*, engineered tRNAs with unmodified wobble A mostly ignore C-ending codons [3], so splits may hinge on a mispaired tRNA capturing those codons. Ribosome structures suggest that the middle pair’s stability helps control third-base mispairing [11], although hydrogen-bond number does not predict four-codon reading efficiency [8] in tobacco plastids. An answer could show whether the middle G of the apparently captured codon, fungal AGC, is a coincidence or a rule that predicts further splits.

## Data sources

### D1. Water strider DNA

Whole-genome DNA of *Aquarius paludum* carrying the fungus, and RAD-seq of four more striders and of one with the source’s specimen code

- [SRR18108969](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18108969)
- [SRR18162664](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18162664)
- [SRR18162724](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18162724)
- [SRR18162738](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18162738)
- [SRR18162579](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18162579)
- [SRR18162637](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18162637)
- [PRJNA809540](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA809540)
- [PRJNA810941](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA810941)

### D2. Creek RNA

Stranded RNA from a Pennsylvania creek containing a related fungus (SRR7080630), and stream-water DNA from Great Smoky Mountains National Park (SRR17562740)

- [SRR7080630](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7080630)
- [SRR17562740](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17562740)

### D3. Fish-gut DNA

DNA of a fish gut containing a related fungus with a serine tRNA (GCU)

- [SRR30026443](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30026443)

### D4. Water strider RNA

Three public *Aquarius paludum* RNA libraries, in which no RNA of the fungus was found

- [SRR2051469](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2051469)
- [SRR27541579](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27541579)
- [SRR17258928](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17258928)

### D5. Swiss-Prot reference proteins

Mitochondrial proteins of fungi, plants, protists, and early animals used as alignment references

## References

1. Sengupta et al. 2007, Journal of Molecular Evolution. “The Mechanisms of Codon Reassignments in Mitochondrial Genetic Codes.” Analyzed mitochondrial codon reassignments by phylogeny and codon usage, finding codon disappearance explained stop-to-sense changes but most sense-to-sense reassignments involved other mechanisms. [Link](https://doi.org/10.1007/s00239-006-0284-7)
2. Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” Screening over 250,000 bacterial and archaeal genomes found arginine codon reassignments and argued that pairing rules prevent U- and C-ending codons from having separate meanings. The study noted that such a split had not been observed in any known genetic code. [Link](https://doi.org/10.7554/elife.71402)
3. Schmitt et al. 2024, Frontiers in Genetics. “Codon decoding by orthogonal tRNAs interrogates the in vivo preferences of unmodified adenosine in the wobble position.” An orthogonal *Methanocaldococcus jannaschii* tRNA with ACU anticodon reassigned AGU at 9.4% in *E. coli*, AGC below detection, and stayed unmodified; only 3 of 15 A34 tRNAs showed inosine. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11066159/)
4. Ye et al. 2022, Molecular Biology and Evolution. “Climate Warming Since the Holocene Accelerates West–East Communication for the Eurasian Temperate Water Strider Species *Aquarius paludum*.” Sequenced 21 *Aquarius paludum* animals by whole-genome and 249 by double-digest RAD sequencing; source of the water strider runs analyzed here. [Link](https://doi.org/10.1093/molbev/msac089)
5. Kwon et al. 2003, Journal of the American Chemical Society. “Breaking the Degeneracy of the Genetic Code.” A mutant yeast phenylalanine tRNA with an AAA anticodon, paired with a mutant synthetase in *E. coli*, efficiently inserted naphthylalanine at UUU but not UUC codons. [Link](https://doi.org/10.1021/ja0350076)
6. Kwon & Choi 2016, PLoS ONE. “Forced Ambiguity of the Leucine Codons for Multiple-Site-Specific Incorporation of a Noncanonical Amino Acid.” In *E. coli*, an engineered A34 tRNA inserted its amino acid at about 50% of UUU and 6% of UUC codons. [Link](https://doi.org/10.1371/journal.pone.0152826)
7. Ho et al. 2016, ACS Synthetic Biology. “Efficient Reassignment of a Frequent Serine Codon in Wild-Type *Escherichia coli*.” In *E. coli*, a pyrrolysine tRNA with an ACU anticodon put a non-natural amino acid at 65% of one AGU site; the amino acid was also detected at one of four AGC sites. [Link](https://doi.org/10.1021/acssynbio.5b00197)
8. Alkatib et al. 2012, PLoS Genetics. “The Contributions of Wobbling and Superwobbling to the Reading of the Genetic Code.” Tobacco plastid tRNA knockouts showed that a single tRNA with uridine in the wobble position could read all four codons of every four-fold degenerate box where superwobbling is possible, though less efficiently in some boxes. [Link](https://doi.org/10.1371/journal.pgen.1003076)
9. Tomita 1999, Nucleic Acids Research. “The presence of pseudouridine in the anticodon alters the genetic code: a possible mechanism for assignment of the AAA lysine codon as asparagine in echinoderm mitochondria.” Starfish mitochondrial asparagine tRNA had pseudouridine in its anticodon, and in vitro tests with synthetic tRNAs implied that this modification helped the asparagine tRNA read the usual lysine codon AAA. [Link](https://doi.org/10.1093/nar/27.7.1683)
10. Heckman et al. 1980, Proceedings of the National Academy of Sciences. “Novel features in the genetic code and codon reading patterns in Neurospora crassa mitochondria based on sequences of six mitochondrial tRNAs.” *Neurospora crassa* mitochondrial tRNA sequences suggested that an unmodified wobble U read all four codons of a family, whereas a modified U read only A- and G-ending codons. [Link](https://doi.org/10.1073/pnas.77.6.3159)
11. Ye and Lehmann 2022, Nucleic Acids Research. “Genetic code degeneracy is established by the decoding center of the ribosome.” Cryo-EM-based analysis showed that ribosomal residue A1493 helped stabilize the second codon–anticodon base pair, whose stability had been linked by earlier structural work to nonspecific pairing at the third position. [Link](https://doi.org/10.1093/nar/gkac171)

## Related conjectures

- [89. Normally synonymous codons UGU and UGC may encode cysteine and tryptophan, respectively, in pygmy woodlouse mitochondria](../../01-genetic-codes/089-woodlice-may-split-ugu-ugc/conjecture.md)
- [199. Some archaea with extremely small genomes may translate the glutamine codon CAG mainly as glutamate](../../01-genetic-codes/199-a-possible-codon-reassignment-in-archaea/conjecture.md)
- [67. Valine tRNAs may routinely skip stop codons to continue translation in some fungal mitochondria](../../01-genetic-codes/067-stop-codons-after-valine/conjecture.md)
- [30. Mitochondria of two marine protists may encode most prolines with four-base codons](../../01-genetic-codes/030-possible-four-base-proline-codons/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). A fungal mitochondrial code may split normally synonymous codons AGU and AGC between serine and arginine (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/66

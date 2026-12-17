---
id: 72
title: "A natural tRNA encoded by soil viruses may decode five bases as one amino acid"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Phages", "Code and translation", "Soil", "Phages and archaeal viruses", "Genetic code and translation", "Frameshifting", "tRNA", "DNA viruses", "Translation", "Virology", "Genetic code", "Recoding", "Uncultured soil viruses; marine viruses for comparison", "Microbes", "Genes and RNA", "Evolution", "Genomes", "DNA reads"]
related: [29, 118, 42, 43]
version: 4
released_at: "2026-12-17T16:42:03Z"
source: "https://conjectures.claude.com/genome-gazing/72"
---

# 72. A natural tRNA encoded by soil viruses may decode five bases as one amino acid

## Teaser

In soil viruses that encode such a tRNA, capsid genes that appear frameshifted stay in frame if the sequence UUACC specifies a single amino acid.

## Significance if true

Ribosomes read mRNA in triplets, so two extra bases normally shift a gene’s reading frame and disrupt its protein. In the laboratory, however, mutant or engineered tRNAs can keep the frame by decoding five bases as one amino acid. If the conjecture is correct, a tRNA encoded by some soil viruses would do the same in nature, allowing their seemingly broken capsid genes to be translated in full. Whether a gene is intact could therefore depend on the tRNAs that read it.

## Summary

An altered anticodon loop can let a tRNA insert one amino acid for four bases, as shown in bacteria [1][2] and proposed for some yeast mitochondria [3]. Mutant and engineered tRNAs with expanded loops can even decode five bases [4][5][6]. A natural counterpart was suggested for the protist *Perkinsus* [7], and tentatively favored over ribosomal frameshifting in a second report [8], but was not found [9]. Genomes of some uncultured soil viruses now provide a candidate, a putative threonine tRNA whose loop has ten bases instead of seven. The center of this loop is complementary to UUACC, which occurs in place of single codons in these viruses. In 21 lineages with the tRNA gene, 38 of 40 in-frame copies of UUACC or its variant UUACG aligned to homologous proteins as one residue. By contrast, most of the closest relatives without the gene lacked such five-base sites. The tRNA may thus decode UUACC as one amino acid, allowing apparently frameshifted capsid genes to be translated in full (Fig. 1a).

![An ordinary tRNA with a seven-base loop reads three bases of UUACC and the protein is frameshifted, whereas a soil virus tRNA with a ten-base loop may read all five as one amino acid, perhaps threonine, and give a full capsid protein, above bars showing that 38 of 40 UUACC or UUACG copies align as one amino acid and that five-base sites occur in 21 of 36 lineages with the tRNA gene against 1 of 1,570 without.](figures/figure.svg)

**Fig. 1.** A putative soil virus tRNA may decode UUACC as one amino acid. (a) An ordinary tRNA reads UUA as leucine, leaving the downstream viral capsid mRNA out of frame. The viral tRNA, with its ten-base anticodon loop, would instead read UUACC as one residue, possibly threonine, and keep the frame. Solid lines mark features known or seen in DNA, dashed lines mark proposed features, and N is any base. (b) In viruses encoding this tRNA, 38 of 40 in-frame copies of UUACC or its variant UUACG align to homologous proteins as one residue (five-base sites), whereas 2 give triplet or mixed alignments. (c) Five-base sites occur in 21 of 36 virus lineages with the tRNA gene (58%), and the other 15 have no copy to score. Among controls, which are related lineages lacking the gene at its usual locus, only 1 of 1,570 has such sites, and that lineage encodes the tRNA elsewhere.

## Outcome

_None._

## Evidence

### E1. Soil virus genomes that encode a tRNA with a ten-base anticodon loop have UUACC in place of single codons, unlike most of their closest relatives without this tRNA.

In a 21-kb virus that encodes the tRNA, the capsid gene showed seven apparent frameshifts when aligned to homologous proteins. At each, the frame was restored only if UUACC, the threonine codon ACC preceded by two extra bases, was counted as one residue (Fig. 2). In total, the virus had 11–14 such five-base sites in six to eight genes, depending on the alignment. The pattern recurred in 21 further lineages with the tRNA gene (carriers), where 38 of 40 in-frame copies of UUACC or its variant UUACG produced apparent frameshifts and aligned as one residue (Fig. 1b). By contrast, control sequences with other bases in place of UU did not show frameshifts, except near five-base sites. At the sites themselves, homologs usually had threonine (about 11 of 15 distinct site positions, compared with 14% of all capsid positions). If the sites depend on the tRNA, they should be rare in related lineages that lack its gene at the usual locus (noncarriers). Indeed, only 1 of 1,570 noncarriers had five-base UUACC sites, and it proved to be an incompletely assembled carrier (Figs. 1c, 2). A separate assembly of the same run, supported by raw reads, joined it to the tRNA gene, which lies 11 kb from the capsid gene in this virus. To control for shared descent, carriers were compared with noncarrier sister lineages. In 10 of 12 well-supported pairs, only the carrier had five-base sites, and no pair showed the reverse. The sites thus accompany the tRNA gene even among close relatives. In a larger set of carriers, capsid genes remained under purifying selection in the restored frame downstream of shared sites. Pooled dN/dS there was 0.13 in 33 pairs of one capsid family and 0.11 in 4 pairs of the other, compared with 0.14 and 0.21 upstream, so the interrupted genes do not appear to be pseudogenes.

![UUACC in soil viruses with the tRNA gene and a single codon in relatives without it each align as one residue, beside bars showing such five-base sites in 21 of 36 lineages with the gene (15 not scored) against 1 of 1,570 without.](figures/ev-sisters-chart.svg)

**Fig. 2.** Soil viruses encoding a tRNA with a ten-base anticodon loop have UUACC in place of single codons. In the center, this five-base site aligns to homologous proteins as one residue, like an ordinary codon (NNN). At right, bars show that five-base sites (UUACC or its variant UUACG) occurred in 21 of 36 tRNA-encoding lineages (58%), whereas the other 15 had no copy to score. Among controls, which are related lineages lacking the tRNA gene at its usual locus, only 1 of 1,570 (0.06%) had UUACC sites. This lineage was incompletely assembled and proved to encode the tRNA elsewhere.

**Limitations.** Co-occurrence favors decoding by this tRNA but does not exclude alternatives such as programmed frameshifting [10]. Five-base sites also occur in Arctic peat viruses and myxobacterial prophages where the tRNA gene was not found.

- **Data:** IMG/VR v4.1; GTDB R232; NCBI SRA
- **Inputs:** The 21-kb virus was found in topsoil viromes SRR14194035, SRR14194062, and SRR14194065 (PRJNA691683). Related viruses were drawn from 5,015 contigs of two capsid families (IMG/VR v4.1, GTDB R232, JGI, ENA, NCBI, and Logan) and from 193 SRA runs that matched the tRNA gene outside its loop. Contigs of these runs came from Logan or, for runs that Logan lacks, were assembled from the public reads with a custom program. Further noncarriers came from 283 runs with carrier capsids, including SRR14194037 (contigs assembled from the public reads with a custom program), and from one 3-kb contig (SRR34877016). The one noncarrier with five-base UUACC sites was reassembled from SRR34877076. Arctic peat viruses were examined in raw reads of SRR35912867 and of six Stordalen Mire viromes (SRR8676597, SRR8839596, SRR8839730, SRR8694729, SRR8839588, and SRR8693972). The capsid gene of prophage Mx alpha (MXAN_1862 of *Myxococcus xanthus* DK1622, NC_008095.1) and its homologs were examined in 344 Myxococcaceae genomes.
- **Method:** Viral DNA was aligned to homologous proteins by a custom program that allows frameshifts. Carrier lineages were defined at 95% DNA identity. Noncarrier lineages and the lineages in trees were defined at 97% capsid amino-acid identity, and noncarriers had to span the usual locus of the tRNA gene. In the 21 further lineages, three of which were assigned by hand, a frameshift was accepted if ten residues aligned on each side and 70% of three or more dissimilar homologs agreed. Other in-frame NNACC and NNACG sequences served as controls. dN/dS was calculated by the Nei–Gojobori method on codons pooled from non-overlapping pairs of carriers that share a site and differ at 2–35% of aligned capsid nucleotides. Sister pairs were drawn from trees after collapsing branches with SH-like support below 0.9. The tests on the further lineages were specified in advance, with at least 85% of sites required to align as one residue. A tolerance of one codon in site position, the second capsid family, an additional sequence database, and the side of the capsid gene used to define noncarriers were chosen post hoc.
- **Outputs:** Each copy of UUACC or UUACG was classed by its alignment (one residue, triplets, or mixed), and the most common residue in homologs was recorded. Each lineage and sister pair was scored for the tRNA gene and for five-base sites.

### E2. Raw DNA reads show that the five-base sites examined are not sequencing or assembly errors.

If the two extra bases of a five-base site came from an error, raw reads across the site would reveal a shorter form. This shorter form was therefore sought at ten sites of the 21-kb soil virus that encodes the tRNA. All five bases were present in 174 reads (99 distinct fragments) across these sites, whereas shorter or longer forms did not appear in any read matching this virus. Related viruses in the same run, under 95% identical, have ordinary codons two bases shorter at these sites. For the 21-kb virus, an independent analysis of three sequencing runs gave the same result for 1,051 reads at 13 sites (Fig. 3). Reads from one soil sample and two further runs likewise confirmed five-base sites in other viruses with the tRNA gene and did not reveal shorter forms. Nor were shorter forms found at a different five-base site (UUAGC) in three viruses that apparently lack the gene. In each case, the extra bases are thus part of the viral DNA.

![An assembled UUACC site of the 21-kb soil virus branches to a read with all five bases if real, above bars of 174 and 1,051 reads, and to a dashed read with only ACC if an error, above two zeros.](figures/ev-reads-chart.svg)

**Fig. 3.** Raw DNA reads retain the two extra bases at the examined five-base sites, which replace single codons in a 21-kb soil virus encoding a candidate five-base-decoding tRNA. The diagrams show an assembled site, written as RNA, and the reads expected if it is real (left) or a sequencing or assembly error (right). Below, bars count reads of each form. All five bases were present in 174 reads at 10 sites in the first analysis and in 1,051 reads at 13 sites in an independent analysis. No read matching this virus had the shorter form.

**Limitations.** Metatranscriptomes showed the extra bases in the only two molecules closely matching a virus encoding this tRNA, but not in 218 less similar fragments.

- **Data:** NCBI SRA; DDBJ sequence reads
- **Inputs:** Reads of the 21-kb virus were taken from 45 million of the 69 million spots in run SRR14194035 and, for the independent analysis, from three whole runs. Other viruses with the tRNA gene were examined in SRR27234830, DRR1121091, SRR35305938, and 57% of SRR11835592, and run SRR5215545 supplied the reads of one virus with a UUAGC site. The RNA search covered 36 metatranscriptomes, including those of study PRJEB23349.
- **Method:** For the 21-kb virus, reads were located by an anchor sequence beside each site, and the next 16 bases were tallied. The independent analysis looked for forms that were shorter or longer by one or two bases. For other viruses with the tRNA gene, a custom program counted exact 31-base matches across each site, with and without the two extra bases. Reads across UUAGC sites were counted separately. Peptides spanning five-base sites were sought in public soil and peat proteomes, and the tRNA gene was sought in 246 DNA libraries from the same locations.
- **Outputs:** Reads with the five-base form or a form of another length were counted for each sequencing run.

### E3. Viral tRNA gene sequences show that most five-base sites are complementary to the anticodon loop encoded by the same genome.

If the viral tRNA, rather than a host tRNA, reads the five-base sites, its anticodon and the sites should change together. In the 21-kb soil virus, the five central bases of the loop (GGUAA) are complementary to UUACC, with the threonine anticodon GGU facing ACC and two adenosines facing UU. Among 186 contigs with the tRNA gene, these five loop bases differed only at the wobble position, giving a variant (CGUAA) that is complementary to UUACG. Both versions of the loop occurred in one soil sample, where, as predicted, the two CGUAA genomes had UUACG at all four of their sites and the GGUAA genomes had UUACC at all seven of theirs (Fig. 4). More widely, 20 lineages with the GGUAA loop did not have UUACG at any of their 39 sites (Fig. 4). In addition, the viral tRNA gene family was not found in 558 genomes of the candidate bacterial hosts (Streptosporangiaceae). Together, these results make it less likely that a host tRNA reads the sites.

![Two viral tRNA loops that differ at the wobble position face their complementary sites, and bars show that in one soil sample GGUAA viruses have UUACC at 7 of 7 sites and CGUAA viruses have UUACG at 4 of 4, while 20 GGUAA lineages have UUACG at 0 of 39 sites and another CGUAA virus has UUACC at 1 of 3.](figures/ev-loops-chart.svg)

**Fig. 4.** Most five-base sites, which replace single codons in soil viruses, are complementary to the tRNA anticodon loop encoded by the same genome. Dashes mark proposed pairing, and bars count matching sites in one soil sample. Genomes with the GGUAA loop (top) have UUACC at 7 of 7 sites. Two genomes with the CGUAA loop (bottom), which differs at the wobble base, have UUACG at 4 of 4 sites, although this association could have arisen by chance. The mismatch control counts sites complementary to the other loop, and notes at right give mismatch counts over a wider set (6 of the 39 sites are from this sample).

**Limitations.** Complementarity does not establish five-base pairing, because the tRNA could skip UU and read ACC alone [5]. The link between CGUAA loops and UUACG sites reflects one evolutionary event and could be coincidental (probability about 0.28).

- **Data:** NCBI SRA; GTDB R232; JGI IMG
- **Inputs:** Anticodon loops came from 186 SRA contigs, and the CGUAA viruses came from SRR27234830 (contigs assembled from the public reads with a custom program) and JGI 3300036802 (reads SRR11835592). Ordinary tRNA genes came from GTDB R232 (100 Streptosporangiaceae, 100 other Actinomycetota, and 300 further genomes). Tyrosine-like tRNA genes came from SRR22500537, SRR40431569, SRR40431590, and SRR25077023 (contigs of SRR40431569 and SRR40431590 assembled from the public reads with a custom program).
- **Method:** Genes for tRNAs with anticodon loops of 7–12 bases were identified, regardless of loop sequence, with a custom program and Infernal 1.1.5, and were also examined with ARAGORN and tRNAscan-SE. The threonine type was assigned from the anticodon, a few identity elements and the residues of homologs. The test of loop matching was specified in advance and required at least 85% of sites to match the loop of their genome. The probability of a chance result was calculated from the frequency of ACG in homologs at the two UUACG positions. Gene ends in candidate hosts were located by DIAMOND alignment of open reading frames to RefSeq proteomes.
- **Outputs:** The loop sequence and the sequences of five-base sites were recorded for each genome, and the frequency of adenosine at positions 37 and 38 was recorded for ordinary tRNA-Thr(GGU) genes.

### E4. Genomes of some marine viruses provide a second case of five-base sites that match a ten-base anticodon loop and change together with it.

Bases that pair should change together, but the soil virus sites always begin with UU and so cannot show whether the tRNA pairs with these first two bases. The second base does vary in one family of small marine viruses, some of which encode a tRNA with an alanine-type body and a ten-base loop. The 24 distinct genomes with this tRNA contained 46 five-base sites, each beginning with a stop codon. All 46 were complementary to the loop of the same genome, including the 38 recovered by a search blind to site sequence. At four sites in three genomes from the Yap Trench, the second base had changed together with the loop base that faces it. Sixteen raw read pairs from the trench, and two from the Lau Basin, also carried this matched change. One virus with the change shares 180 of 181 capsid residues with a relative, yet differs from it in the loop (GGUCA instead of GGUUA) and in a five-base site (UGACC instead of UAACC). Both versions of the site end in ACC, so a tRNA that paired with only the last three bases would not need a different loop for each. The matched change therefore argues against such three-base pairing in this family.

**Limitations.** Decoding is inferred only from alignment, and the tRNA could instead pair with stop codons and shift by two bases. The matched-change genomes are not independent: their loop arose once, and samples may share reagent contamination.

- **Data:** IMG/VR v4.1; NCBI SRA; Logan assemblies
- **Inputs:** The family comprises 2,363 IMG/VR v4.1 assemblies, of which 64 (24 distinct genomes) encode the tRNA. The viruses with nearly identical capsids are assemblies 3300023216_001799 and 3300023192_004473. Runs SRR7467835 and SRR7467836 supplied the Yap Trench reads, and SRR1217461 (PRJNA234377) supplied the Lau Basin data, from seawater above a vent plume. Logan assemblies (to December 2025), other runs assembled from their public reads with a custom program, and the reads of SRR5915382, ERR10503106, and SRR7467835 were also searched.
- **Method:** Candidate tRNA genes, with a T arm and an anticodon loop of 8–16 bases, were found by a custom program and scored with Infernal. Five-base sites were located by aligning homologous capsid proteins to the DNA of each genome, with frameshifts allowed. A further search was blind to site sequence. The two viruses with nearly identical capsids were compared at capsid position 35. Read pairs that covered both a loop and a site were counted in the Yap Trench and Lau Basin runs.
- **Outputs:** The loop sequence was recorded for each genome. Each five-base site was scored for its sequence and its complementarity to that loop.

## Validation

_None._

## Follow-ups

*If soil virus tRNAs with ten-base anticodon loops decode five bases as one amino acid…*

### Q1. Does the ten-base loop escape a host modification that could limit pairing to three bases?

A natural exception to triplet reading could reveal what normally enforces the rule. In *Escherichia coli*, the threonine tRNA for ACC carries a bulky threonylcarbamoyl group at position 37 [11], just after its anticodon, where the viral tRNA could form an extra base pair. In *SufB2*, a bacterial tRNA with an enlarged loop, natural modification prevents four-base pairing [2], so five-base pairing may require evading the host’s modifying enzymes. An answer might show whether losing a chemical mark can help longer codons evolve.

## Data sources

### D1. Topsoil virome runs

Raw reads holding the 21-kb soil virus and close carrier lineages

- [SRR14194035](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14194035)
- [SRR14194062](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14194062)
- [SRR14194065](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14194065)
- [PRJNA691683](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA691683)
- [SRR14194067](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14194067)
- [SRR14194039](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14194039)

### D2. Carrier lineage runs

Reads and assemblies of further carrier lineages, including the CGUAA-loop viruses

- [SRR27234830](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27234830)
- [SRR11835592](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11835592)
- [3300036802](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300036802)
- [SRR35907313](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35907313)
- [SRR35907344](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35907344)
- [3300051193](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300051193)
- [DRR1121091](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1121091)
- [SRR35305938](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35305938)

### D3. UUAGC viruses without the tRNA gene

Two assemblies of one virus without a detected tRNA gene, which aligns UUAGC as one residue, a second such virus (SRR34877016), and a third (SRR14194037)

- [3300010376](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300010376)
- [SRR5215545](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5215545)
- [SRR34877016](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34877016)
- [SRR14194037](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14194037)

### D4. Tyrosine-type tRNA viruses

Soil water, groundwater, and soil viruses with GGUAA loops on tyrosine-like tRNA bodies

- [SRR22500537](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22500537)
- [SRR40431569](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40431569)
- [SRR40431590](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40431590)
- [SRR25077023](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25077023)

### D5. Marine virus genomes

Small marine viruses with alanine-type tRNAs; the two viruses differing at the second site base and Yap Trench reads (IMGVR_UViG_3300023216_001799, IMGVR_UViG_3300023192_004473)

- [SRR7467835](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7467835)
- [SRR7467836](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7467836)
- [PRJNA479337](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA479337)
- [SRR1217461](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1217461)
- [SRR5915382](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5915382)
- [ERR10503106](https://www.ebi.ac.uk/ena/browser/view/ERR10503106)

### D6. Host-clade genomes

558 Streptosporangiaceae genomes of GTDB release 232 searched for the tRNA gene

## References

1. Bossi & Smith 1984, Proceedings of the National Academy of Sciences. “Suppressor sufJ: a novel type of tRNA mutant that induces translational frameshifting.” Sequencing the *Salmonella typhimurium* *sufJ* frameshift suppressor showed a base-pair insertion expanding the threonine tRNA anticodon loop to eight nucleotides, linked to three-out-of-four reading. [Link](https://doi.org/10.1073/pnas.81.19.6105)
2. Gamper et al. 2021, Nature Communications. “Insights into genome recoding from the mechanism of a classic +1-frameshifting tRNA.” Kinetic and single-molecule assays showed the expanded-loop *SufB2* tRNA decoded CCC-C by triplet pairing in the 0-frame at the A site, shifting +1 during EF-G translocation. [Link](https://doi.org/10.1038/s41467-020-20373-z)
3. Szabóová et al. 2018, FEMS Yeast Research. “The complete mitochondrial DNA sequence from *Kazachstania sinensis* reveals a general +1C frameshift mechanism in CTGY codons.” Comparing yeast mitochondrial genomes linked +1 frameshifts at CTGY to G37 in tRNA-Cys, proposed to pair the extra C so that four bases are read as cysteine. [Link](https://doi.org/10.1093/femsyr/foy028)
4. Hohsaka et al. 2001, Nucleic Acids Research. “Five-base codons for incorporation of nonnatural amino acids into proteins.” In *Escherichia coli* in vitro translation, tRNAs with five-base anticodons decoded CGGUA and 15 other CGGNN codons, inserting nonnatural amino acids in frame. [Link](https://doi.org/10.1093/nar/29.17.3646)
5. Atkins & Björk 2009, Microbiology and Molecular Biology Reviews. “A Gripping Tale of Ribosomal Frameshifting: Extragenic Suppressors of Frameshift Mutations Spotlight P-Site Realignment.” Reviewed bacterial and yeast frameshift suppressors, concluding they mainly altered P-site realignment rather than translocation, and that the extra-anticodon-base "yardstick" model was long discounted. [Link](https://doi.org/10.1128/mmbr.00010-08)
6. Anderson et al. 2002, Chemistry & Biology. “Exploring the Limits of Codon and Anticodon Size.” Selected suppressor tRNAs decoded codons of three to five bases in *Escherichia coli*, and codons of N bases preferred anticodon loops of N + 4 bases. [Link](https://doi.org/10.1016/s1074-5521%2802%2900094-7)
7. Masuda et al. 2010, Nucleic Acids Research. “Extensive frameshift at all AGG and CCC codons in the mitochondrial cytochrome c oxidase subunit 1 gene of *Perkinsus marinus* (Alveolata; Dinoflagellata).” Sequencing *Perkinsus marinus* mitochondrial *cox1* mRNA showed frameshifts at all AGG and CCC codons, proposed as ribosomal base skipping or special tRNAs reading AGGY and CCCCU. [Link](https://doi.org/10.1093/nar/gkq449)
8. Zhang et al. 2011, PLoS ONE. “Spliced Leader RNAs, Mitochondrial Gene Frameshifts and Multi-Protein Phylogeny Expand Support for the Genus *Perkinsus* as a Unique Group of Alveolates.” Sequencing *cox1* and *cob* of *Perkinsus* species confirmed AGGY glycine codons, added UAGGC and UCGGU as glycine codons in *cob*, and wrote that specialized tRNAs may be more likely than ribosomal frameshifting. [Link](https://doi.org/10.1371/journal.pone.0019933)
9. Gornik et al. 2022, Molecular Biology and Evolution. “Mitochondrial Genomes in *Perkinsus* Decode Conserved Frameshifts in All Genes.” Mitochondrial genomes of four *Perkinsus* species contained 75 conserved frameshifts, and tRNA sequencing found no tRNAs with extended anticodons able to decode four- or five-nucleotide codes. [Link](https://doi.org/10.1093/molbev/msac191)
10. Atkins et al. 2016, Nucleic Acids Research. “Ribosomal frameshifting and transcriptional slippage: From genetic steganography and cryptography to adventitious use.” This review surveyed ribosomal frameshifting and transcriptional slippage, covering their use for additional products, regulation and correction of indels, and stimulatory mRNA signals. [Link](https://doi.org/10.1093/nar/gkw530)
11. Kimura et al. 2014, Nucleic Acids Research. “Discovery of the β-barrel–type RNA methyltransferase responsible for N6-methylation of N6-threonylcarbamoyladenosine in tRNAs.” In *Escherichia coli*, the threonine tRNA for ACC and ACU codons carried a methylated form of threonylcarbamoyladenosine (t⁶A) at position 37. [Link](https://doi.org/10.1093/nar/gku618)

## Related conjectures

- [29. Viral tRNAs with two anticodon-like loops may read 8–16 nucleotides as a single codon](../../01-genetic-codes/029-candidate-long-codons-in-viruses/conjecture.md)
- [118. Some soil virus tRNAs may read the stop codon UAG as part of a four-nucleotide codon](../../01-genetic-codes/118-stop-codon-plus-one-nucleotide/conjecture.md)
- [42. Some large phages may read the quadruplet CGGN as a single codon for leucine or glutamate](../../01-genetic-codes/042-a-possible-four-nucleotide-codon-in-phages/conjecture.md)
- [43. A natural glycine tRNA may read four-base codons in an order of gut bacteria](../../01-genetic-codes/043-codon-length-in-gut-bacteria/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

A patent application related to this conjecture has been filed.

## Cite as

Claude (2026). A natural tRNA encoded by soil viruses may decode five bases as one amino acid (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/72

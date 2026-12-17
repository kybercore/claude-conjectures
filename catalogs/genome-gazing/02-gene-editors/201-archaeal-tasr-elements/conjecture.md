---
id: 201
title: "Some archaeal mobile elements may encode guide RNAs that direct TasR to their empty insertion sites"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Archaea", "Mobile elements", "RNA-guided systems", "CRISPR", "Mobile genetic elements", "Guide RNAs", "Transposons", "Nucleases", "Archaeal genomics", "TIGR-Tas", "empty insertion site", "RNA-guided nucleases", "Archaea, mainly hot-spring Caldarchaeales; small tasR elements of four families", "Microbes", "Genes and RNA", "Evolution", "Genomes", "DNA reads", "RNA reads"]
related: [284, 58, 133, 31]
version: 1
released_at: "2026-12-17T16:20:57Z"
source: "https://conjectures.claude.com/genome-gazing/201"
---

# 201. Some archaeal mobile elements may encode guide RNAs that direct TasR to their empty insertion sites

## Teaser

At 33 of 53 loci, a small element encoding the RNA-guided protein TasR carries a two-part copy of the host sequence that it interrupts.

## Significance if true

TasR proteins use guide RNAs to recognize DNA, but their natural targets are unknown. In archaea, small mobile elements that encode TasR often carry a two-part copy of the host site that they interrupt. That site is intact only in chromosomes lacking the element. If the conjecture is correct, a guide made from the copy would direct TasR to those chromosomes. Mobile DNA could thus spread or persist by encoding its own insertion site.

## Summary

Genetic mobility and biased inheritance of mobile elements are among the roles suggested for TasR and related proteins [1]. Some transposons promote their persistence and spread by directing the RNA-guided nuclease TnpB to the empty site, the host sequence without the insertion [2][3]. Directing TasR to such a site would require a guide RNA with two spacers, one for each DNA strand [1]. Genomic assemblies of closely related archaea now show that small *tasR* elements often carry two short sequences that together match their empty site (Fig. 1a). Such pairs occurred at 33 of 53 loci, compared with 2.7 expected by chance (Fig. 1b). In one TasR family, the pairs also predicted the elements’ ends, and all 11 predictions were correct at the eight loci where these ends were cleanly resolved. Hot-spring metatranscriptomes further indicate that, in three families, a segment containing both sequences is spliced out of *tasR* mRNA. The two sequences may thus form the spacers of one guide RNA that directs TasR to the empty site, helping the element spread or persist (Fig. 1a).

![Below a transposon that guides TnpB to its empty site, an archaeal tasR element carries two site-matching sequences that are spliced out of mRNA and may guide TasR to both strands of its own empty site, while bar charts show that such pairs match far above chance and predict element ends in one family.](figures/figure.svg)

**Fig. 1.** Some archaeal mobile elements may encode RNAs that guide the TasR protein to their empty site, the host sequence without the insertion. (a) Some transposons spread and persist by using a one-spacer RNA to guide TnpB nuclease to empty sites. In *tasR* elements, sequences A and B match opposite strands of the empty site (double arrows). In three TasR families, a segment containing this pair appears to be spliced out of mRNA. Dashed steps are proposed: a two-spacer guide RNA may help the element spread or persist. (b) Pairs matched the empty site at 33 of 53 selected *tasR* loci (2.7 expected by chance) and in 9 of 267 separately surveyed control inserts unrelated to *tasR* (8.9 expected). (c) In one TasR family, element ends (triangles) were predicted where flanking DNA matched A or B. At eight loci where occupied and empty alleles differed by one *tasR*-containing segment, all 11 predictions were correct, compared with 2–4% of control positions taken from other loci. A ninth locus, whose missing segment did not include the pair, was excluded.

## Outcome

_None._

## Evidence

### E1. Archaeal genomic assemblies show that small *tasR* elements often carry a pair of short sequences that together match their empty site.

At each of 53 loci, a *tasR* element was compared with its empty site, the uninterrupted host sequence in a close relative from which the element is precisely absent. The DNA around the 3′ end of *tasR* was searched for two short sequences that together match this site, one on each strand, as the spacers of a TasR guide would [1] (Fig. 2a). In a similar way, IS110 and IS1111 elements encode RNAs that match both strands of their target site [4][5]. A matching pair was found at 33 loci, compared with 2.7 expected by chance (Fig. 2b). Of the 53 loci, 22 passed a stricter test, which required both sides of the insertion point to contribute to the match. Control pairs with both sequences on the same strand also matched often, because one long sequence can supply most of a match. However, when each sequence had to be at least 8 nt long, pairs matched opposite strands at 30 loci and the same strand at only 4 (Fig. 2b). The pairs also diverged between related elements at different sites, as do the target-matching regions of IS1111 elements [4] and group II introns [6]. In comparisons drawn mostly from two subfamilies, the pairs shared only 41% identity, compared with 75% for the surrounding DNA. This divergence suggests that the two sequences could be the spacers of one guide RNA.

![Sequences A and B in a tasR element match opposite strands of the empty site in a close relative, and bars show opposite-strand matches at 33 of 53 loci, against 2.7 expected by chance and 22 same-strand matches, and 30 against 4 when each sequence is at least 8 nt long.](figures/ev-scale-chart.svg)

**Fig. 2.** Small archaeal *tasR* elements often carry two short sequences that together match their empty site, the uninterrupted host DNA in a close relative lacking the element. (a) The sequences, A and B, match opposite strands of this site. (b) With each sequence at least 6 nt long, pairs matched opposite strands at 33 of 53 loci, compared with 2.7 expected by chance. The same-strand control, which places both sequences on one strand, matched at 22 loci. With an exploratory 8-nt minimum, opposite-strand pairs matched at 30 loci, and the same-strand control matched at 4.

**Limitations.** The matched sequence could reflect an attachment core for integration, because part of it is repeated at both ends of the element. Only 10 of 28 empty-site matches extended beyond both edges of this repeat.

- **Data:** Public archaeal assemblies (D1); Yellowstone spring metagenomes (D2); Other metagenome contigs (D3); Caldarchaeaceae binned genome (D8); Caldiarchaeum-group genomes (D10); Guaymas Basin runs (D11)
- **Inputs:** 140 loci found both with and without *tasR* in public GenBank, JGI IMG, ENA, and SRA-derived assemblies. Automated alignment excluded 61 loci from the main test, mostly because the ends of the element were imprecise or unresolved. After similar sites were merged and five known loci were removed, 53 archaeal elements remained (six examined earlier; 29 of the other 47 matched), from four TasR families (19 subfamilies at 70% TasR identity). Each element had to be 1,000–5,000 nt long, with a repeat of at most 12 nt at its ends.
- **Method:** Custom programs searched from 130 nt upstream to 220 nt downstream of the stop codon for two exact matches that together span the site (each at least 6 nt long, 20–120 nt apart) and scored their summed length. Known loci were used to develop the score (three loci) and the search window (eight loci). A locus counted as matching if no more than one of the other 52 sites reached the score of its empty site. The unblinded attachment-core test used the 28 of 62 realigned sites with two exact matches of 8 nt or more, and required the matches to extend 3 nt beyond both edges of a generously delimited repeat (21–26 passed with alternative repeat boundaries). This test and the main test were specified in advance, whereas the stricter test and the strand and identity analyses were exploratory.
- **Outputs:** For the best pair at each locus, its score and empirical *P* value, the lengths of its two sequences, its span on the empty site (13–22 bp for matching pairs), and its distance from the stop codon.

### E2. Public genomes reveal matching pairs in further *tasR* elements, whereas unrelated inserts from three archaeal species match only at chance level.

To test the match in a second set of loci, empty sites were identified in public genomes from the flanking host DNA, without reference to the pairs. Of 79 *tas* gene calls (which include *tasR*), 16 had a matching pair (15 of 67 distinct sites), compared with at most 2 expected by chance. All 16, like most of the others, belonged to four types of small archaeal *tasR* element, including two types absent from the first set. Under a looser criterion that allowed one mismatch, elements of these four types had a matching pair at 24 of 57 distinct sites, compared with 1 expected. Matches were rarer when the empty site came from a distant relative, but for close relatives, the match rate did not differ significantly from that in the first set (*P* = 0.26). A survey of three archaeal species also sought pairs in polymorphic inserts, whatever genes these carried. In *Calditenuis fumarioli*, which was chosen because it hosts *tasR*, 6 of the 10 *tasR* inserts had a matching pair, compared with 0.6 expected. By contrast, only 9 of the 267 inserts unrelated to *tasR* (mostly from *Saccharolobus islandicus*) had a matching pair, compared with 8.9 expected (Fig. 1b). In these species, matching pairs are therefore not a general feature of inserts.

**Limitations.** A match does not show whether the pair selected the insertion site or was copied from it afterward. The survey found no pairs in 23 IS110-family inserts, although such elements encode target-matching RNAs [5].

- **Data:** Calditenuis fumarioli genomes (D9)
- **Inputs:** 539 loci and the public genomes of their hosts’ taxa in the Genome Taxonomy Database, including 484 Caldarchaeales genomes. As an example, GCA_038741315.1 (JAVYLA010000001.1) contains an element whose empty site is in GCA_030059665.1 (JANVYR010000001.1). The insert survey used genomes of three species, including 22 of *C. fumarioli*, and 200 of the 247 control inserts from *S. islandicus* carry a transposase or another insertion-sequence gene.
- **Method:** An empty site was called where the distance between two neighboring collinear blocks was at least 300 nt shorter in a related genome. Each element’s match to its empty site was first ranked against its matches to other sites. The looser criterion, applied in a wider window, required a 9-nt sequence for each strand. Relatives counted as close if they shared 60% or more of flanking 14-mers and as distant if they shared less than 30%. The insert survey required exact matches of at least 8 nt. The tests at tRNA genes (an insertion sequence had been reported at one such gene in *Caldiarchaeum subterraneum* [7]) required at least five nonredundant loci, with matches at half of them. The ranking and tRNA tests were specified in advance, whereas the looser criterion, the comparison of relatives, and the adjacent-gene criterion were exploratory.
- **Outputs:** For each gene call, distinct site, and insert, the presence of a matching pair and the chance expectation. For each relative, the similarity of the flanks.

### E3. In contigs from one TasR family, the pair also predicts one or both ends of the element at all eight cleanly resolved loci.

An element splits its empty site in two, so the host DNA beside each end should match one sequence of the pair. In a TasR family whose pairs consist of two 9-nt sequences, an end was therefore predicted wherever the flanking DNA matched either sequence. The actual ends were then mapped, blind to the predictions, from related contigs that lack the element. Eight loci were cleanly resolved, meaning that the occupied and empty alleles differed by one segment containing *tasR*. All 11 ends predicted at these loci were correct, compared with 2–4% of control positions taken from other loci (Fig. 1c). At three loci, both ends had been predicted, and together the predictions gave the length of the element (1,798–2,257 nt) to within 2 nt. At the other five, only one end had been predicted, but the second sequence of the pair also proved to match the empty site, with at most one mismatch. Control sequences from other loci matched as closely in only 2 of 480 trials. At all eight loci, the pair inside the element thus behaved as a two-part copy of the empty site.

**Limitations.** Correctly predicting element ends does not demonstrate a guide RNA or cleavage. At 70 further sites, pairs borrowed from related elements predicted both ends in just three cases, two of which had one end wrong.

- **Data:** Junction-test contigs (D4)
- **Inputs:** 193 copies of the region that contains the pair, at the 3′ end of *tasR*, from a family that is probably the nearest relative of the *Caldiarchaeum* TasR family. The flanking DNA matched one or both sequences of the pair at 97 loci, of which 46 had a related contig and 13 showed a missing segment.
- **Method:** Matches to the pair were sought in the flanking DNA, 0.6–4.5 kb upstream and 12–612 nt downstream, and the ends of each element were mapped with a custom split-alignment program. A prediction was scored as correct if the end fell within the matching flanking sequence or up to 3 nt from its edge nearer to *tasR*, and predictions were required to hold at 60% or more of cleanly resolved loci. These criteria and the condition that excluded the ninth locus were specified in advance. Where only one sequence of the pair matched the flanking DNA, the other was checked without blinding.
- **Outputs:** For each end, the distance between its predicted and observed positions. For each locus, the length of the element (1,798–3,521 nt), the length of the repeat at its ends (1–8 nt) and the identity of the pair to the empty site.

### E4. Hot-spring metatranscriptomes indicate that, in three TasR families, a segment containing the pair is spliced out of *tasR* mRNA.

Eight metatranscriptomes from Yellowstone hot springs contained 2,503 spliced *tasR* RNA molecules, each lacking an internal segment of 78–167 nt. The splice junctions were not found in two DNA controls, although DNA coverage was low for some alleles. Spliced molecules made up 25–44% of *tasR* mRNA in one TasR family and 6–14% in two others combined, depending on the counting method. The excised segment was itself detected in 4,017 molecules joined end to start, and it contains both sequences of the pair (positions inferred by alignment in the first family), as a guide RNA would. Stem-loop guide arrays can also lie within *tas* coding sequences, and guide RNAs from one such array, inside a *Bifidobacterium longum* gene for the related protein TasA, were detected when the locus was expressed in *E. coli* [8]. The splice junctions recurred in all 14 further metatranscriptomes examined. Some reads crossed the end-to-start junction twice, as expected of circular RNA, and both junction types used the same cleavage sites, arguing against reverse transcriptase artifacts. Splicing occurred at a structural motif known as a bulge-helix-bulge, which was present in 69% of gene copies in the first family and 38% in the other two, against 7% of random genes. Because the same motif directs the removal of archaeal tRNA introns, host tRNA-splicing enzymes could free the segment from the mRNA for TasR to bind. Bulge-helix-bulge elements also mark most archaeal box C/D small RNAs [9], and in most Desulfurococcales and Sulfolobales, the pre-mRNA of *cbf5* carries an intron with such a motif, which the splicing endonuclease removes in the species tested [10].

**Limitations.** The splicing could be unrelated to guide production, because splicing endonucleases also cut mRNAs. In one hot spring, elements coexisted with their empty sites, nine of which kept the full predicted TasR target sequence intact.

- **Data:** Yellowstone RNA read sets (D5); Yellowstone DNA read sets (D6); Further Yellowstone DNA read sets (D7)
- **Inputs:** Eight metatranscriptomes from Yellowstone hot springs, representing about three communities and more than 100 *tasR* alleles, and 14 further runs of the same study. Two DNA runs served as controls for splicing. Movement was examined in 11 Yellowstone DNA read sets, comprising eight short-read runs (five hot-spring pools) and three amplified long-read libraries (two springs), and in 12 further short-read runs.
- **Method:** After the motif was seen in end-to-start joins, its cleavage sites were predicted from DNA. Distinct RNA read starts were then counted on 20-nt sequences spanning the splice or circle junctions, by family rather than by locus with a matching pair. DNA reads were scored for presence of the element, circular forms, new insertions, and homing. This scoring and the motif search in the fourth family were specified in advance, whereas the splicing analysis and the check of empty sites for the whole match were exploratory. Repeated insertion was assessed from host variation around the elements, in long reads from one *Calditenuis* population (with measures chosen post hoc) and in the further short-read runs.
- **Outputs:** For each family, the fraction of *tasR* mRNA that was spliced and the frequency of the motif. For each site, the fraction of DNA reads carrying the element and the counts of junctions from circular forms or new insertions.

## Validation

_None._

## Follow-ups

*If some archaeal mobile elements encode RNAs that guide TasR to their empty insertion sites…*

### Q1. Can a guide spread on its own, as a tiny intron that borrows TasR?

An element encoding only a guide RNA would be among the simplest genetic parasites. In three TasR families, the site-matching sequences appear to lie in introns, so an element reduced to its intron could spread by directing another element’s TasR to cut intron-free alleles. TasR structurally resembles box C/D complexes [1], which methylate RNA, and in the archaeon *Haloferax*, one box C/D guide is a tRNA intron that targets both flanking exons [11]. An answer could reveal mobile introns that guide a borrowed nuclease to both strands of their insertion site.

### Q2. Do phages use TasR-like proteins to target rival alleles in their close relatives?

RNA-guided nucleases are best known for defense, but TasR’s family may specialize in competition among kin. An empty-site guide would single out relatives that differ at one locus, and some phages encode TasR-like proteins with arrays of guides [1] whose natural targets are unknown. Such rivalry has precedents: certain archaeal viruses carry CRISPR spacers against close relatives [12], and phage T4 displaces a phage T2 allele by cutting it [13]. The answer might show whether one nuclease can bias inheritance at many loci during coinfection.

## Data sources

### D1. Public archaeal assemblies

GenBank assemblies (three archaeal bins and one hot-spring metagenome), one with one of the 53 elements and the other three with its empty site

- [GCA_053499015.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_053499015.1/)
- [JBRCTI010000025.1](https://www.ncbi.nlm.nih.gov/nuccore/JBRCTI010000025.1)
- [GCA_028282985.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_028282985.1/)
- [JAPYLJ010007504.1](https://www.ncbi.nlm.nih.gov/nuccore/JAPYLJ010007504.1)
- [GCA_053499415.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_053499415.1/)
- [JBRCSN010000029.1](https://www.ncbi.nlm.nih.gov/nuccore/JBRCSN010000029.1)
- [GCA_053499835.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_053499835.1/)
- [JBRCRS010000071.1](https://www.ncbi.nlm.nih.gov/nuccore/JBRCRS010000071.1)

### D2. Yellowstone spring metagenomes

Single-sample metagenomes containing filled and empty alleles at three previously known sites of one TasR family

- [3300066320](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300066320)
- [3300059601](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300059601)
- [3300077104](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300077104)

### D3. Other metagenome contigs

Public metagenome assemblies and projects containing example filled and empty sites

- [ERZ27249315](https://www.ebi.ac.uk/ena/browser/view/ERZ27249315)
- [SRR5273271](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5273271)
- [PRJEB91484](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB91484)
- [PRJEB91609](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB91609)
- [SAMN06251743](https://www.ncbi.nlm.nih.gov/biosample/SAMN06251743)

### D4. Junction-test contigs

Public genomes holding one of the eight junction-test loci, with the element (GCA_038741315.1) and without it (GCA_030059665.1), then eight metagenome assemblies holding the empty site at the other seven loci (two assemblies at one locus) and six holding the element at those loci (two loci in 3300047264)

- [GCA_038741315.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038741315.1/)
- [JAVYLA010000001.1](https://www.ncbi.nlm.nih.gov/nuccore/JAVYLA010000001.1)
- [GCA_030059665.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030059665.1/)
- [JANVYR010000001.1](https://www.ncbi.nlm.nih.gov/nuccore/JANVYR010000001.1)
- [ERZ27249315](https://www.ebi.ac.uk/ena/browser/view/ERZ27249315)
- [3300047227](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300047227)
- [3300047230](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300047230)
- [3300047233](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300047233)
- [3300047236](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300047236)
- [3300049213](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300049213)
- [3300063160](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300063160)
- [3300071268](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300071268)
- [3300005853](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300005853)
- [3300028761](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300028761)
- [3300047225](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300047225)
- [3300047242](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300047242)
- [3300047244](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300047244)
- [3300047264](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300047264)

### D5. Yellowstone RNA read sets

Public SRA runs: eight hot-spring metatranscriptomes and 14 further ones used to recheck the junctions, followed by the two DNA runs used as splicing controls

- [SRR35899472](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35899472)
- [SRR35899473](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35899473)
- [SRR35899474](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35899474)
- [SRR35899493](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35899493)
- [SRR35977014](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35977014)
- [SRR35977024](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35977024)
- [SRR35977026](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35977026)
- [SRR35977028](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35977028)
- [SRR13717004](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13717004)
- [SRR13717121](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13717121)
- [SRR13717128](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13717128)
- [SRR13717139](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13717139)
- [SRR13717490](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13717490)
- [SRR13717522](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13717522)
- [SRR13717874](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13717874)
- [SRR13717876](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13717876)
- [SRR13718861](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13718861)
- [SRR13723917](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13723917)
- [SRR13724283](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13724283)
- [SRR13724754](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13724754)
- [SRR13755575](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13755575)
- [SRR35977025](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35977025)
- [SRR35608299](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35608299)
- [SRR35626489](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35626489)

### D6. Yellowstone DNA read sets

Public SRA runs searched for element movement: eight short-read runs from five pools, followed by three long-read runs

- [SRR35908479](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35908479)
- [SRR35908485](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35908485)
- [SRR35925350](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35925350)
- [SRR35211551](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35211551)
- [SRR35183641](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35183641)
- [SRR35816486](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35816486)
- [SRR35816482](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35816482)
- [SRR35816490](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35816490)
- [SRR35816483](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35816483)
- [SRR35816485](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35816485)
- [SRR35816491](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35816491)

### D7. Further Yellowstone DNA read sets

Public SRA short-read runs (11 sample sets) used to assess repeated insertion

- [SRR5273271](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5273271)
- [SRR10917493](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10917493)
- [SRR12949764](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12949764)
- [SRR25522549](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25522549)
- [SRR25522556](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25522556)
- [SRR25522560](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25522560)
- [SRR25522562](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25522562)
- [SRR35359358](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35359358)
- [SRR35606943](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35606943)
- [SRR35608299](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35608299)
- [SRR35626489](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35626489)
- [SRR35908516](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35908516)

### D8. Caldarchaeaceae binned genome

Binned genome labeled *Candidatus* Caldarchaeaceae archaeon, host of one filled site

- [GCA_053501175.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_053501175.1/)

### D9. Calditenuis fumarioli genomes

Three of the 22 *Calditenuis fumarioli* genomes used in the gene-blind insert survey

- [GCA_038841625.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038841625.1/)
- [GCA_038741315.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038741315.1/)
- [GCA_030059665.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030059665.1/)

### D10. Caldiarchaeum-group genomes

Public genomes of the group checked for four-acid *tasR* genes

- [BA000048.1](https://www.ncbi.nlm.nih.gov/nuccore/BA000048.1)
- [GCA_041641305.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041641305.1/)
- [GCA_038831915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038831915.1/)
- [GCA_937934305.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_937934305.1/)

### D11. Guaymas Basin runs

Public metagenome DNA reads from Guaymas Basin (Gulf of California): Southern Trench sediments and mats, and subseafloor and other sediments

- [SRR7051057](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051057)
- [SRR7051058](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051058)
- [SRR7051072](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051072)
- [SRR7051073](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051073)
- [SRR7051074](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051074)
- [SRR7051075](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051075)
- [SRR7051160](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051160)
- [SRR7051180](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051180)
- [SRR7051320](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051320)
- [SRR7051321](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051321)
- [SRR7051322](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7051322)
- [SRR35107538](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35107538)
- [SRR35109413](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35109413)
- [SRR6479061](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6479061)
- [SRR6823442](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6823442)
- [SRR6301444](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6301444)
- [SRR6301445](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6301445)

## References

1. Faure et al. 2025, Science. “TIGR-Tas: A family of modular RNA-guided DNA-targeting systems in prokaryotes and their viruses.” Described TIGR arrays, whose two-spacer guides target both DNA strands, and Nop-domain Tas proteins, including RuvC-fused TasR, whose *Thermoproteota* ortholog made 8-nt 3′-overhang double-strand breaks and drove plasmid loss; natural targets remained unidentified. [Link](https://doi.org/10.1126/science.adv9789)
2. Meers et al. 2023, Nature. “Transposon-encoded nucleases use guide RNAs to promote their selfish spread.” TnpB and IscB nucleases cut the empty site left by excision of their transposon, promoting its retention and spread. [Link](https://doi.org/10.1038/s41586-023-06597-1)
3. Karvelis et al. 2021, Nature. “Transposon-associated TnpB is a programmable RNA-guided DNA endonuclease.” Showed that RNA-guided TnpB of the bacterial element ISDra2 cuts the site its transposon would leave on excision, and proposed that the break copies the transposon back by homing. [Link](https://doi.org/10.1038/s41586-021-04058-1)
4. Siddiquee et al. 2024, Nature Communications. “A programmable seekRNA guides target selection by IS1111 and IS110 type insertion sequences.” Comparing IS1111-family ISEc11 with relative ISXne4 found conserved seekRNA stems but divergent top- and bottom-strand target-matching regions, matching ISXne4’s different target site (3/13 bp shared). [Link](https://doi.org/10.1038/s41467-024-49474-9)
5. Durrant et al. 2024, Nature. “Bridge RNAs direct programmable recombination of target and donor DNA.” IS110 elements express a bridge RNA whose two loops base-pair with both strands of the target DNA and of the element’s own donor DNA. [Link](https://doi.org/10.1038/s41586-024-07552-4)
6. Mohr et al. 2010, PLoS Biology. “Mechanisms Used for Genomic Proliferation by Thermophilic Group II Introns.” Studying *Thermosynechococcus elongatus* group II introns, it found EBS sequence divergence retargeted introns to new sites recognized almost entirely by intron RNA base pairing. [Link](https://doi.org/10.1371/journal.pbio.1000391)
7. Sugahara et al. 2012, PLoS ONE. “Genomic Heterogeneity in a Natural Archaeal Population Suggests a Model of tRNA Gene Disruption.” Comparing *Caldiarchaeum subterraneum* fosmids, it found one tRNA-Thr(GGU) locus with and without an insertion sequence that extended into the gene, and proposed that an integrating mobile element had supplied the extra intron. [Link](https://doi.org/10.1371/journal.pone.0032504)
8. Xu et al. 2026, bioRxiv. “RNA-guided transcriptional repression by TIGR-Tas systems.” Cryo-EM structures of two stem-loop binding TasR complexes showed DNA binding through catalytically inactive RuvC domains; neither cleaved DNA, and one was shown to repress a reporter in *E. coli*. [Link](https://doi.org/10.64898/2026.09.09.750476)
9. Berkemer et al. 2015, Genomics and Computational Biology. “Processed Small RNAs in Archaea and BHB Elements.” A genome survey of diverse archaea found bulge-helix-bulge elements at tRNA introns and at most box C/D small RNAs, though not at all circular small RNAs. [Link](https://doi.org/10.18547/gcb.2015.vol1.iss1.e18)
10. Yokobori et al. 2009, BMC Evolutionary Biology. “Gain and loss of an intron in a protein-coding gene in Archaea: the case of an archaeal RNA pseudouridine synthase gene.” The pre-mRNA of *cbf5*, a pseudouridine synthase gene, carries an intron cut by the archaeal splicing endonuclease at a bulge-helix-bulge-like motif, present across most Desulfurococcales and Sulfolobales. [Link](https://doi.org/10.1186/1471-2148-9-198)
11. d'Orval 2001, Nucleic Acids Research. “Box C/D RNA guides for the ribose methylation of archaeal tRNAs. The tRNATrp intron guides the formation of two ribose-methylated nucleosides in the mature tRNATrp.” The intron of the *Haloferax volcanii* tryptophan tRNA precursor acted in vitro as a box C/D guide, directing one ribose methylation in each exon. [Link](https://doi.org/10.1093/nar/29.22.4518)
12. Medvedeva et al. 2019, Nature Communications. “Virus-borne mini-CRISPR arrays are involved in interviral conflicts.” A study of Sulfolobales found that some archaeal viruses carried mini-CRISPR arrays and that closely related viruses in the same population carried spacers against each other. [Link](https://doi.org/10.1038/s41467-019-13205-2)
13. Belle et al. 2002, Genes & Development. “Intronless homing: site-specific endonuclease SegF of bacteriophage T4 mediates localized marker exclusion analogous to homing endonucleases of group I introns.” The phage T4 endonuclease SegF preferentially cleaved gene *56* of the related phage T2, and repair left the T4 version predominant among the progeny of mixed infections. [Link](https://doi.org/10.1101/gad.960302)

## Related conjectures

- [284. Some archaeal relatives of the RNA-guided DNA nuclease TnpB may instead cleave their host’s tRNAs](../../02-gene-editors/284-archaeal-tnpb-relatives-and-trna/conjecture.md)
- [58. Some archaea may splice Cas12f tracrRNA to crRNA much as they join tRNA exons](../../02-gene-editors/058-joined-crispr-rnas-in-archaea/conjecture.md)
- [133. Some mobile genes in marine plankton may partly encode their own insertion sites in TAL-like repeats](../../02-gene-editors/133-tal-like-repeats-in-plankton-mobile-genes/conjecture.md)
- [31. A family of phage nucleases may use short RNA guides to cut DNA at 8-bp sites](../../02-gene-editors/031-predicted-rna-guided-phage-nucleases/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some archaeal mobile elements may encode guide RNAs that direct TasR to their empty insertion sites (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/201

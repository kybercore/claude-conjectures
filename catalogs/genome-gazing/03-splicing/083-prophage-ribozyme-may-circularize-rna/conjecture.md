---
id: 83
title: "A prophage group I ribozyme lacking a 5′ exon may naturally circularize its downstream RNA"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Bacteria", "Phages", "RNA processing", "Gut", "Phages and archaeal viruses", "Splicing and RNA processing", "Ribozymes", "Introns and inteins", "RNA biology", "Microbiology", "group I ribozyme", "circular RNA", "prophage", "Lactobacillus prophages (Lactobacillaceae, six genera)", "Microbes", "Genes and RNA", "Evolution", "RNA reads", "DNA reads", "Genomes", "Ribosome profiling", "Mass spectra"]
related: [316, 143, 187, 186]
version: 1
released_at: "2026-12-17T16:19:41Z"
source: "https://conjectures.claude.com/genome-gazing/83"
---

# 83. A prophage group I ribozyme lacking a 5′ exon may naturally circularize its downstream RNA

## Teaser

RNA from chicken and mouse feces contains the junction that would close a roughly 200-nucleotide circle, whereas fecal DNA does not.

## Significance if true

Group I introns are ribozymes that splice themselves out of a transcript and join the flanking exons into one linear RNA. However, some prophages of lactobacilli encode an intact group I ribozyme without an upstream (5′) exon. If the conjecture is correct, this ribozyme would, instead of joining two exons, join the two ends of the RNA segment that follows it, forming a circle. A route to circular RNA known only from the laboratory would thus also operate in nature.

## Summary

A group I ribozyme selects its splice site with a guide sequence that normally pairs with the 5′ exon. In mutant [1] and engineered transcripts [2][3][4][5], the guide can pair with a downstream site instead, and splicing then yields a circle. This reaction is not known in nature, although self-splicing introns have been reported to form circles in other ways [6][7][8][9][10]. Genomes of lactobacilli now reveal a natural candidate, an intact prophage ribozyme that lacks a 5′ exon. Its guide sequence matches the end of a downstream segment about 200 nucleotides long, so splicing would join this end to the segment’s start (Fig. 1a). In reanalyzed metatranscriptomes of chicken feces, about 500 RNA fragments crossed this predicted junction, whereas no fragments of fecal DNA did (Fig. 1b). Such junctions also appeared in RNA from mouse feces and pure lactobacillus cultures, and in dozens of other public datasets. The prophage ribozyme may thus splice its downstream segment into a circle.

![A typical intron joins two exons, whereas a prophage ribozyme lacking a 5′ exon may close its downstream RNA into a circle, and bars show the junction in RNA but not DNA, with junctions mostly at guide-matched sites.](figures/figure.svg)

**Fig. 1.** A group I ribozyme in lactobacillus prophages may circularize its downstream RNA (about 200 nucleotides, nt). (a) A typical group I intron’s guide sequence selects the splice site by pairing with the 5′ exon. The prophage ribozyme lacks this exon, and its guide instead matches the downstream RNA’s end, which splicing would join to that RNA’s start. Solid lines mark observed features, and dashed lines mark proposed or missing ones. Circle closure remains untested. (b) About 500 distinct fragments from chicken fecal RNA and 340 read pairs (about 215 distinct fragments) from mouse fecal RNA cross this end-to-start junction. DNA from the same flock or stools, the control for a genomically encoded junction, yielded none. (c) Candidate splice sites are GU dinucleotides 60–400 nt downstream of the ribozyme and its relatives. Public sequence assemblies contain junctions at 42 of 80 sites predicted to pair with the guide (guide-matched) but at only 1 of the 1,501 other sites, which serve as controls.

## Outcome

_None._

## Evidence

### E1. RNA-seq reads from chicken feces, mouse feces and pure lactobacillus cultures cross the junction predicted for a circle, whereas fecal DNA reads do not.

In chicken feces, about 500 RNA fragments ran from the end of the ribozyme’s 219-nucleotide (nt) downstream segment directly into the segment’s start (Fig. 2a, b). DNA from the flock lacked this junction, as expected if splicing creates it. Equivalent junctions appeared in RNA from 8 of 9 mouse stools, 80 of 92 further mouse samples and a pure *Ligilactobacillus murinus* culture (Fig. 2b). DNA from the same nine stools lacked the junction but, except in one junction-positive stool, covered the locus, with 427 read pairs running uncut past the ribozyme’s terminal guanosine (ωG). Three other observations are consistent with circularization by the ribozyme. First, fragment lengths in chicken feces argue against linear tandem copies, which would carry the same junction but yield many fragments longer than the segment. Such copies should have given 277 fragments of 220–289 nt, yet only 12 of 649 fragments fell in this range. Second, reads from the *L. murinus* culture indicate that the ribozyme is active, because some show its 3′ end joined to other cellular RNAs, usually just after GGU, the target of its guide sequence (22 of 32 joins, versus a genomic background of 1.1%). Third, a search of over 130 RNA-seq runs, most selected for containing the junction, recovered the 5′ exons of ordinary introns but found none within 10 kb of this ribozyme. The segment thus appears to be spliced to itself rather than to a 5′ exon.

![A linear DNA locus and its predicted RNA circle stand beside bars showing the end-to-start junction in RNA from chicken feces and mouse samples but not in DNA from the flock of six of the seven chicken RNA runs or the same stools, and a check mark shows it in RNA from a pure lactobacillus culture.](figures/ev-junction-chart.svg)

**Fig. 2.** RNA reads cross a predicted circle’s junction, whereas fecal DNA reads do not. (a) Splicing would create this junction by joining the end of the ribozyme’s downstream segment to that segment’s start. Circle closure remains untested. (b) The junction appears in about 500 RNA fragments from chicken feces and in RNA from 8 of 9 mouse stools (89%), 80 of 92 further mouse samples (87%), and a pure *Ligilactobacillus murinus* culture. DNA controls, which come from the same flock as six of the seven chicken RNA runs or from the same nine stools and test whether the junction is genomically encoded, lack the junction.

**Limitations.** Junction reads alone do not establish a ribozyme-made circle, because library artifacts or linear RNAs could produce them. The junction exceeded the artifact background in chicken feces but not in one *Lactiplantibacillus plantarum* culture.

- **Data:** Chicken fecal RNA, DNA (D1); Mouse stool RNA, DNA (D2); Lactobacillus culture RNA (D3)
- **Inputs:** Chicken feces (PRJDB39016) provided seven RNA runs (DRR849357–362 and DRR849374) and 12 separately sampled DNA runs (DRR849431–442). Mouse data comprised matched RNA and DNA from nine stools (PRJNA1305566), cecal adapter-ligation libraries (PRJNA942264) and 92 samples from three further studies (PRJEB100772, PRJEB9443, PRJNA533038), 56 of them from 14 mice. Culture RNA came from *L. murinus* (SRR24806589, SRR24806590) and from *L. plantarum* strains EML-1 (SRR32008185–187) and CIRM-BIA777 (PRJEB78860). Other libraries were examined for end-joining artifacts (ERR1779293) and for fragments longer than the segment (including PRJDB41612, PRJNA1240593 and PRJNA1194609).
- **Method:** Reads were retrieved by exact matches to 18- to 24-mers, and split reads were mapped by a custom program that was blind to the predicted junction. The chicken splice site was specified from DNA before reads were mapped, but after RNA contigs had been inspected. Of the seven chicken RNA runs, three were chosen blind and four for their k-mer matches. DNA, antisense reads, junctions at other sites and, in chickens, stable linear RNAs served as controls. To detect a 5′ exon, public RNA-seq runs were searched for sequences joined to the base after ωG in 23 alleles of the locus. Open-access full texts and the abstracts of other papers were searched for natural precedents. The nearest among bacterial group I ribozymes, in *Clostridioides difficile*, cleaves just downstream of ωG but has not been reported to make a circle [11].
- **Outputs:** For each RNA or DNA library, the number of fragments or read pairs that cross the junction or run uncut past ωG. Fragment lengths compared with that of the segment, and positions of joins to other cellular RNAs.

### E2. Public sequence assemblies show that such junctions recur at predicted splice sites in RNA from at least 46 studies.

To test whether the guide sequence selects the splice site, assemblies of 37 million sequencing runs were searched for junctions at every GU dinucleotide 60–400 nt downstream of the ribozyme and its relatives. Junctions were found at 42 of 80 sites predicted to pair with the guide, but at only 1 of 1,501 other sites, which served as controls (Fig. 1c). Of the 42 junctions, the 33 seen in the RNA runs counted came from six genera of lactobacilli and appeared in hundreds of RNA runs. Raw reads confirmed the junction in all 47 runs selected for containing it (1,680 junction reads, versus 6 at control sites). Moreover, the junctions were largely confined to RNA. In about 700 cases, an RNA run contained both ends of a downstream segment, and in 70% of these cases the run also contained their junction. By contrast, runs deposited as DNA contained the junction in only 10 of 5,846 such cases. Both the position of the junctions and their rarity in DNA are thus consistent with splicing directed by the guide.

**Limitations.** Recurrence does not exclude an artifact, because template switching can also produce recurrent, RNA-only junctions. Guide pairing predicted the wrong splice site at five related *Ligilactobacillus murinus* loci, which were not counted as errors.

- **Data:** Logan assembled contigs; SRA raw sequencing reads
- **Inputs:** Contigs assembled from 37 million public runs (Logan v1.2) were searched for 1,777 candidate junctions, 1,687 of them at control sites. The candidates came from 164 loci of cultured strains, of which 145 belong to this ribozyme family. Raw reads were taken from 47 runs in 16 studies, including DRR818180. Among the runs deposited as DNA, SRR9163110 probably contains carried-over mouse RNA, and ERR10674158 duplicates an RNA run.
- **Method:** Each candidate junction was represented by 31-mers that extend at least 7 nt on both sides of it. These k-mers were sought in a subsampled index of the contigs, blind to the predicted site. Predicted and control sites were counted at the 145 loci within the family, and a junction predicted at any locus was scored as predicted. Metadata, and sometimes raw reads, were used to classify runs as RNA or DNA. The count of studies omits one k-mer with only 9 nt on one side. About 380 additional runs with a match, most of unconfirmed origin, contributed only to the count of junctions found. Genera were assigned from the most similar locus of a cultured strain.
- **Outputs:** Runs and studies per junction, numbers of predicted and control junctions detected, and raw junction reads per run.

### E3. Genome sequences link the ribozyme to prophages and suggest that, given a choice of splice sites, it would usually make a circle with no stop codon.

A profile search found the ribozyme and its downstream segment in at least 327 of about 66,000 genomes of lactobacilli and other Bacillota. In cultured strains, the locus usually lay near a phage repressor gene (46 of 57 groups of similar segments; Fig. 3a). Consistent with the absence of a 5′ exon, most groups had a predicted promoter just upstream of the guide sequence, and in three species RNA reads started at the guide. The genome sequences were also used to test whether the guide favors splice sites that give the circle a stop-free reading frame. In cultured strains, however, splicing at most candidate sites would keep the reading frame simply because the guide’s target, GGU, is also a glycine codon. The clearest test therefore came from 32 ribozyme lineages in which some sites would give a stop-free circle and others would not. The site predicted to pair with the guide gave a stop-free circle in 30 of these lineages, compared with 16.6 expected by chance (Fig. 3b). The excess persisted in the 24 held-out lineages, which were not used to train the search profile (22 stop-free, versus 12.4 by chance). By contrast, marine and lake phages with the same ribozyme arrangement did not show such an excess (14 of 142 circles stop-free, versus 17 expected; Fig. 3b). Stop-free circles are thus not an inevitable result of the arrangement.

![A ribozyme locus near a phage repressor gene has splice sites that would give a circle with or without a stop codon, and bars show stop-free circles at the guide-matched site in 30 of 32 ribozyme lineages in Bacillota (16.6 by chance) but in only 14 of 142 marine and lake phage circles (17 by chance).](figures/ev-frame-chart.svg)

**Fig. 3.** Genome sequences suggest that, given a choice of splice sites, the ribozyme would usually make a circle without stop codons (stop-free). (a) In cultured strains, grouped by downstream segment similarity, the ribozyme usually lies near a phage repressor gene. Of two example sites, the guide-matched site is predicted to pair with the ribozyme’s guide sequence. (b) Guide-matched sites would give stop-free circles in 30 of 32 nonindependent ribozyme lineages (Bacillota), versus 16.6 expected from random candidate sites. In marine and lake phages with the same ribozyme arrangement, 14 of 142 predicted circles are stop-free, versus 17 expected from shuffled controls.

**Limitations.** The excess of stop-free circles rests on lineages that are not independent. Indels between alleles weigh against the conjecture because only 24 of 74 preserved the reading frame, although this result depends on the counting method.

- **Data:** GenBank/RefSeq isolate genomes; GTDB r232 genomes; IMG/VR v4.1 and UHGV viruses
- **Inputs:** GenBank/RefSeq provided 10,998 genomes of cultured strains (isolates), 9,307 of them from Lactobacillaceae, and GTDB r232 provided about 66,000 Bacillota genomes. IMG/VR v4.1 and UHGV supplied further held-out lineages, and the marine and lake phages were drawn from 12,077,851 viral records in IMG/VR v4.1.
- **Method:** An nhmmer profile search of the isolate genomes retained full-length matches of at least 130 bits, and their segments were grouped at 70% amino acid identity. A second profile, used for the GTDB survey and the held-out counts, was trained on 62 of the 72 groups found by a search that selected for open frames. The family was defined by a score threshold, fixed before outcomes were examined, rather than by the prespecified clade. Each splice site was predicted from guide pairing, blind to reading frame, and the isolate search added a bonus for a transcription terminator. Each lineage (below 90% ribozyme identity) was counted once, and clusters were defined at 85% identity. Chance was the stop-free share of candidate sites or, for marine and lake phages, of shuffled controls. The survey rules and the threshold for in-frame indels were specified in advance. The test on lineages with a choice of site and the rule merging split gaps were exploratory.
- **Outputs:** Predicted splice site, segment length and presence of a stop-free frame for each locus. Observed and chance counts of stop-free circles for each set.

### E4. Ribosome profiling and proteome data do not show that the circle is translated, although its sequence has some features of a protein-coding gene.

Ribosome footprints and peptides were examined to test whether the circle is translated into a repeat protein, like those made from engineered circles [12][13] or concatemeric cDNA [14][15]. In mouse cecal ribosome profiling, fragments did cross the *Ligilactobacillus murinus* junction, but most exceeded footprint length and none could be attributed to a ribosome (Fig. 4a). Likewise, in fecal small-RNA libraries that retain footprints, fragments from two downstream segments lacked the codon periodicity of an average gene. Nor were the encoded peptides found among 2.8 million published peptides or in the protein table of one strain carrying the locus (Fig. 4a). The segments nevertheless have two features of protein-coding genes. First, about half have a strong Shine–Dalgarno sequence and start codon near their middle. In cultured strains, these signals occur in seven in ten groups of similar segments, compared with two in ten by chance (Fig. 4b). Second, one bee-gut locus appears to be under selection upstream of its first standard start codon, in codons that a ribosome would reach by going around the circle. Of 32 natural substitutions in these codons, 17 were synonymous, compared with 8 expected by chance (Fig. 4b). Both features hint at translation, although a predicted hairpin covers the start codon in 35 of 45 segments with a ribosome-binding site.

![On a dashed RNA circle, crosses mark a repeat protein, a ribosome at the junction and codon periodicity as not detected, beside bars that show start signals in 73% of segment groups versus 19% by chance, and 17 of 32 substitutions synonymous at one bee-gut locus versus 7.8 by chance.](figures/ev-translation-chart.svg)

**Fig. 4.** Translation of the predicted RNA circle was not detected, although its sequence has two gene-like features. (a) Crosses mark negative searches for encoded peptides, ribosome footprints at the splice junction, and codon periodicity. These searches cannot exclude low-level translation. (b) Segments are the sequences downstream of the ribozyme that would circularize. In cultured strains, 73% of groups of similar segments (38 of 52) have a Shine–Dalgarno sequence and start codon, versus 19% (9.7 of 52) expected by chance (top). At one bee-gut locus, 53% of substitutions upstream of the first standard start codon are synonymous, versus 24% expected by chance (bottom).

**Limitations.** The circle could be a noncoding byproduct, with any protein translated from linear RNA. Selection upstream of the start codon appeared weaker across related loci than circle translation predicts (dN/dS 0.60 rather than below 0.5).

- **Data:** Mouse cecal ribosome profiling (D4); Published proteome tables (D5); UniProt protein entry
- **Inputs:** Footprint data came from mouse cecal ribosome profiling (PRJNA942264, 27 runs) and from small-RNA libraries of mouse feces (PRJNA695265, PRJNA898513, PRJNA1111849, PRJNA1081775, PRJEB43173). Proteome data comprised the peptide supplements of 27 papers and the protein tables of *Liquorilactobacillus hordei* TMW 1.1822, which carries the locus (PXD020664, 1,561 proteins), and *Paucilactobacillus suebicus* LCV1, an unconfirmed carrier (PXD015964). Sequences included 45 segments (15 families) with a ribosome-binding site, natural variants from Logan contigs and the 70-amino-acid frame annotated in the segment of *P. suebicus* DSM 5007 (UniProt A0A0R1W4C1).
- **Method:** Fragments from ribosome profiling were mapped to the predicted circle and sorted by length. Codon periodicity in the fecal libraries was measured post hoc. Published peptide and protein tables and the spectra of one proteome (PXD015964) were searched for sequences encoded by the segments. ViennaRNA was used to calculate the energy needed to unpair the start region (positions −16 to +5 relative to the start codon) in the segments, in five recodings of them and at the control start sites. Synonymous and nonsynonymous substitutions were counted and compared with the numbers expected by chance, and dN/dS was estimated across a wider set of related loci.
- **Outputs:** Numbers and lengths of fragments on the circle and across its junction, peptide matches in each dataset, the predicted cost of opening each start region, and synonymous substitutions in each lineage.

## Validation

_None._

## Follow-ups

*If a prophage ribozyme in lactobacilli splices its downstream RNA into a circle…*

### Q1. Does a rival phage trigger translation of the circle into a defensive repeat protein?

Prophages could guard their hosts with overlooked proteins that no linear gene spells out in full. The predicted circles tend to lack stop codons, like an engineered circle that yields repeating proteins [12] in *Escherichia coli*, but hairpins may cover the predicted circles’ putative start codons. Translation, so far undetected, might await infection, as in the bacterial DRT2 defense, where phages switch on a growth-arresting repeat gene built by reverse transcription [14]. An answer could show whether splicing achieves a similar defense without making DNA.

### Q2. After releasing its circle, does the ribozyme go on to make circles from host RNAs?

Few bacterial transcripts are known to form circles, yet a single prophage ribozyme might circularize many. In *Ligilactobacillus murinus*, the ribozyme appears to splice itself onto cellular RNAs, gaining downstream segments that it might then circularize at its target, GGU. Similarly, a shortened *Tetrahymena* intron repeatedly cuts and rejoins oligonucleotides [16] in vitro, and a *Lactococcus lactis* group II intron forms circles carrying mRNA fragments [17]. Host-derived circles could show that a self-splicing RNA works in nature as a reusable enzyme.

## Data sources

### D1. Chicken fecal RNA, DNA

Fecal RNA and DNA sequencing of native chickens, source of the junction and DNA control

- [PRJDB39016](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB39016)

### D2. Mouse stool RNA, DNA

RNA and DNA sequencing from the same mouse samples, nine stools in PRJNA1305566 and 92 samples in PRJEB100772, PRJEB9443, and PRJNA533038

- [PRJNA1305566](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1305566)

### D3. Lactobacillus culture RNA

RNA sequencing of pure *Ligilactobacillus murinus* and *Lactiplantibacillus plantarum* cultures

- [SRR24806589](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24806589)
- [SRR24806590](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24806590)
- [SRR32008185](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32008185)
- [SRR32008186](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32008186)
- [SRR32008187](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32008187)
- [PRJEB78860](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB78860)

### D4. Mouse cecal ribosome profiling

Ligation-based ribosome profiling of mouse cecum covering the *L. murinus* unit

- [PRJNA942264](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA942264)

### D5. Published proteome tables

Protein tables of *Liquorilactobacillus hordei* (carrier) and *Paucilactobacillus suebicus* (unconfirmed carrier), searched for the unit

- [PXD020664](https://www.ebi.ac.uk/pride/archive/projects/PXD020664)
- [PXD015964](https://www.ebi.ac.uk/pride/archive/projects/PXD015964)

### D6. Long-fragment library sets

Public RNA libraries where many junction fragments run past one lap

- [PRJDB41612](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB41612)
- [PRJNA1240593](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1240593)
- [PRJNA1194609](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1194609)

## References

1. Price et al. 1987, Journal of Molecular Biology. “5′ exon requirement for self-splicing of the *Tetrahymena thermophila* pre-ribosomal RNA and identification of a cryptic 5′ splice site in the 3′ exon.” Examined the 5′ exon requirement for self-splicing of *Tetrahymena thermophila* pre-ribosomal RNA and identified a cryptic 5′ splice site within the 3′ exon. With the natural 5′ exon mostly replaced by plasmid sequence, a small circular RNA consistent with the first 52 nucleotides of the 3′ exon appeared. [Link](https://doi.org/10.1016/0022-2836%2887%2990510-9)
2. Lee et al. 2023, Molecular Therapy — Nucleic Acids. “Efficient circular RNA engineering by end-to-end self-targeting and splicing reaction using *Tetrahymena* group I intron ribozyme.” Developed end-to-end self-targeting and splicing with the *Tetrahymena* group I intron ribozyme, producing scarless circRNA as efficiently as permuted intron-exon methods, with low immune induction. [Link](https://doi.org/10.1016/j.omtn.2023.07.034)
3. Cui et al. 2023, Nucleic Acids Research. “A precise and efficient circular RNA synthesis system based on a ribozyme derived from *Tetrahymena thermophila*.” Target RNA was placed downstream of an optimized *Tetrahymena* group I ribozyme with an upstream antisense region, giving about 80% circularization without added nucleotides and translatable IRES-GFP circRNA. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10415121/)
4. Du et al. 2024, Nature Biomedical Engineering. “Efficient circular RNA synthesis for potent rolling circle translation.” Engineered *trans*-ribozyme circularization placing an intact *Anabaena* group I intron upstream of target RNA, producing circRNAs over 8,000 nt, with an optimized version circularizing faster than permuted intron-exon constructs. [Link](https://doi.org/10.1038/s41551-024-01306-3)
5. Shen et al. 2025, Nature Communications. “Self-splicing RNA circularization facilitated by intact group I and II introns.” Developed CIRC, using natural intact group I and II introns without intron engineering, circularizing RNA more efficiently than PIE, including full-length dystrophin constructs, scarlessly. [Link](https://doi.org/10.1038/s41467-025-62607-y)
6. Petkovic & Müller 2015, Nucleic Acids Research. “RNA circularization strategies in vivo and in vitro.” Reviewed RNA circularization, presenting group I exon circles as engineered permuted intron-exon constructs, while natural group I introns formed intron circles, truncated ones short-lived in *Tetrahymena*. [Link](https://doi.org/10.1093/nar/gkv045)
7. Wesselhoeft et al. 2018, Nature Communications. “Engineering circular RNA for potent and stable translation in eukaryotic cells.” Engineered permuted group I intron-exon splicing with homology arms and spacers circularized RNAs up to 5 kb, yielding circRNAs with more durable protein expression than linear mRNA. [Link](https://doi.org/10.1038/s41467-018-05096-6)
8. Roth et al. 2021, iScience. “Natural circularly permuted group II introns in bacteria produce RNA circles.” Natural circularly permuted group II ribozymes from five bacterial species self-processed in vitro into branched RNAs and small circles (predicted at 15–86 nt across the class), with biological role unknown. [Link](https://doi.org/10.1016/j.isci.2021.103431)
9. Chi et al. 2019, BMC Molecular Biology. “Giant group I intron in a mitochondrial genome is removed by RNA back-splicing.” In two mushroom corals, the giant mitochondrial ND5 group I intron spliced from a short permuted precursor via a circular exon-containing intermediate, consistent with back-splicing, although trans-splicing was not excluded. [Link](https://doi.org/10.1186/s12867-019-0134-y)
10. Nielsen et al. 2003, RNA. “The ability to form full-length intron RNA circles is a general property of nuclear group I introns.” Nuclear group I introns, including *Tetrahymena*'s, formed full-length intron circles by 3′ splice-site hydrolysis then 5′ splice-site attack, leaving exons unligated. [Link](https://doi.org/10.1261/rna.5290903)
11. Chen et al. 2011, RNA. “Mechanism for gene control by a natural allosteric group I ribozyme.” In *Clostridium difficile*, a c-di-GMP riboswitch controlled group I ribozyme splicing; without c-di-GMP, alternative GTP attack truncated the transcript, and splicing created a ribosome binding site. [Link](https://pubmed.ncbi.nlm.nih.gov/21960486/)
12. Perriman & Ares 1998, RNA. “Circular mRNA can direct translation of extremely long repeating-sequence proteins in vivo.” Circular mRNAs carrying an infinite GFP open reading frame in *Escherichia coli* yielded extremely long repeating protein chains, showing ribosomes internally initiated and repeatedly transited the circle. [Link](https://doi.org/10.1017/s135583829898061x)
13. Abe et al. 2013, Angewandte Chemie International Edition. “Rolling Circle Amplification in a Prokaryotic Translation System Using Small Circular RNA.” A synthetic circular RNA of 126 nucleotides with an endless open reading frame was translated continuously in an *Escherichia coli* cell-free system, giving about 100 times more product than its linear form. [Link](https://doi.org/10.1002/anie.201302044)
14. Tang et al. 2024, Science. “De novo gene synthesis by an antiviral reverse transcriptase.” In *Klebsiella pneumoniae* DRT2, rolling-circle reverse transcription produced concatenated cDNA encoding stop-codon-less Neo, whose repeats were predicted to form a HEAT-like alpha-solenoid causing growth arrest. [Link](https://doi.org/10.1126/science.adq0876)
15. Wilkinson et al. 2024, Science. “Phage-triggered reverse transcription assembles a toxic repetitive gene from a noncoding RNA.” Phage infection triggered the DRT2 reverse transcriptase to copy an ncRNA template into tandem-repeat cDNA whose junctions formed a promoter and repetitive toxic *neo* open reading frame. [Link](https://doi.org/10.1126/science.adq3977)
16. Zaug and Cech 1986, Science. “The Intervening Sequence RNA of Tetrahymena Is an Enzyme.” A shortened form of the *Tetrahymena thermophila* self-splicing intron acted as an enzyme in vitro, catalyzing successive, sequence-dependent cleavage and rejoining of oligonucleotides. [Link](https://doi.org/10.1126/science.3941911)
17. LaRoche-Johnston et al. 2018, PLoS Genetics. “Bacterial group II introns generate genetic diversity by circularization and trans-splicing from a population of intron-invaded mRNAs.” A *Lactococcus lactis* group II intron invaded cellular mRNAs at motifs recognized by base pairing, then generated chimeric mRNAs and intron circles that carried mRNA fragments. [Link](https://doi.org/10.1371/journal.pgen.1007792)

## Related conjectures

- [316. A circularly permuted group II ribozyme may trans-splice itself onto RNAs of its *Thermus* host](../../03-splicing/316-permuted-thermus-ribozyme/conjecture.md)
- [143. Many Asgard archaea encode a permuted 5S rRNA that may be circularized after transcription](../../03-splicing/143-permuted-5s-rrna/conjecture.md)
- [187. A bacterial group II intron may join surface-protein exons transcribed from distant chromosomal sites](../../03-splicing/187-intron-may-join-distant-exons/conjecture.md)
- [186. Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments](../../03-splicing/186-circular-rnas-in-molds/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). A prophage group I ribozyme lacking a 5′ exon may naturally circularize its downstream RNA (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/83

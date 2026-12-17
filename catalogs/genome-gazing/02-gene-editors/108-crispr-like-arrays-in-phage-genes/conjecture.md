---
id: 108
title: "Some lake phages may encode part of a protein in CRISPR-like spacers copied from host chromosomes"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "Phages", "RNA-guided systems", "Horizontal transfer", "Freshwater", "CRISPR", "Phages and archaeal viruses", "Horizontal gene transfer", "Gene transfer", "Tandem repeats", "Virology", "Molecular evolution", "CRISPR-like arrays", "phage genes", "host-derived spacers", "Freshwater lake phages; Bacteroidota hosts inferred", "Microbes", "Genes and RNA", "Evolution", "Proteins", "Genomes", "DNA reads", "RNA reads"]
related: [189, 218, 77, 131]
version: 3
released_at: "2026-12-17T16:19:57Z"
source: "https://conjectures.claude.com/genome-gazing/108"
---

# 108. Some lake phages may encode part of a protein in CRISPR-like spacers copied from host chromosomes

## Teaser

A lake-phage gene often runs in frame through an array of repeats and spacers, and about one spacer in five matches a Bacteroidota chromosome.

## Significance if true

CRISPR systems capture short pieces of foreign DNA and store them as spacers between the repeats of an array. These spacers normally supply guide RNAs for immunity and are not translated. In some lake phages, however, a similar array lies within a gene. If the conjecture is correct, pieces captured from the host’s chromosome would encode part of a phage protein. A mechanism of immune memory could thus also be a source of new protein sequence.

## Summary

Phages can encode CRISPR-Cas systems [1], and some carry host-matching spacers proposed to repress host genes [2]. The study that proposed this role listed arrays of the gene family described here, on three phages, as ordinary CRISPR arrays. CRISPR-like arrays have also been reported inside predicted phage genes, but one had spacers of unknown origin [3] and another was interpreted as noncoding [4]. Lake metagenomes have now yielded phages in which a gene runs in frame through such an array. Of 722 long phage arrays found through the repeats of such in-frame arrays, 702 kept one reading frame open, compared with 5 of 1,048 ordinary CRISPR arrays. In genome searches, few phage spacers matched viruses, but 21% matched chromosomes of Bacteroidota, the inferred bacterial hosts. Many such chromosomal matches lay beside a motif resembling those that direct CRISPR spacer acquisition. In some lake phages, host DNA may therefore be inserted into the array by unidentified CRISPR acquisition enzymes and then translated, with each insertion adding 22 amino acids to the encoded protein (Fig. 1a).

![An ordinary CRISPR array turns viral DNA into guide RNAs, whereas an array inside a lake-phage gene may take in Bacteroidota DNA and add 22 amino acids to a protein per insertion, above bars showing that phage spacers match Bacteroidota far more often than viruses and that nearly all sampled phage arrays but almost no ordinary arrays keep a reading frame open.](figures/figure.svg)

**Fig. 1.** Some lake phages may encode part of a protein in CRISPR-like spacers copied from *Bacteroidota*, their inferred hosts. (a) Ordinary CRISPR arrays store copied viral DNA between repeats as spacers, which supply guide RNAs and are not translated. In lake phages, unidentified enzymes may insert host DNA into an array within a gene, with each repeat–spacer unit adding 22 amino acids to the protein if translated. Solid lines mark observations, and dashed lines mark proposals. Pale spacers stand for the majority, which have no detected host match. (b) Of 3,974 phage spacers, 21% match *Bacteroidota* chromosomes and 1.5–1.9% match viruses. Of control sequences (nonspacer phage DNA of the same length), 1.1% match these chromosomes. (c) One reading frame stays open across at least 95% of the array in 702 of 722 lake-phage arrays from selected families, compared with 5 of 1,048 ordinary CRISPR arrays from *Bacteroidota*. These phage arrays were found through the repeats of in-frame arrays, and only five of ten repeat families (clusters of similar repeats) preserve the frame.

## Outcome

_None._

## Evidence

### E1. Genome searches show that about one in five spacers in the lake-phage arrays matches a chromosome of Bacteroidota, the inferred hosts.

To trace their origin, 3,974 distinct spacers from the phage arrays were compared with viral sequences and with 34,231 Bacteroidota genome assemblies. Although viruses are the usual targets of CRISPR arrays [5][6], only 1.5–1.9% of the spacers matched a virus. By contrast, 21% matched a Bacteroidota chromosome, compared with 1.1% of other phage sequences of the same length (Fig. 1b) and none of the reversed spacers used as decoys. Chromosomal matches were more common among apparently young spacers, defined as those whose two flanking repeats were still identical. Of 585 such spacers, half had a match, whereas spacers between repeats that differed at ten or more positions rarely did (2–4% in the two main repeat families). In both of these families, the matching chromosomal sites often had a purine-rich motif on one side (41–47%, compared with 16–17% of comparable random sites). This motif resembles the protospacer-adjacent motifs (PAMs) that direct spacer acquisition by type II-C CRISPR-Cas9 systems [7], which can capture host DNA [8][9]. Together, these results suggest that the matching spacers are copies of host DNA.

**Limitations.** The arrays could encode guide RNAs [2] rather than protein, because similar CRISPR arrays also matched bacterial DNA. Apparently young spacers had fewer exact Bacteroidota matches than expected, although this test lacked a usable positive control.

- **Data:** IMG/VR v4.1 (D1); JGI, NCBI, ENA, and Logan assemblies; GenBank Bacteroidota genomes (D2); GTDB taxonomy
- **Inputs:** The 3,974 distinct 30-nt spacers came from 6,876 arrays in the viral sequence database IMG/VR v4.1 [10], which was also searched for viral matches. The motif count and a larger search of 102,030 Bacteroidota assemblies covered the two main repeat families (families 1 and 2) and added spacers from JGI, NCBI, ENA, and Logan assemblies. Host Cas1 was surveyed in 4,695 genomes, and exact matches were sought in 1,574 genomes.
- **Method:** Custom programs searched both strands for gapless matches with at most one mismatch (for the 15,595 sites, at most two over 28 of the spacer’s 30 nt), and hits flanked by repeats were excluded as array copies. Repeat families were defined as clusters of repeats that agree at 24 or more of 36 positions and occur in at least 20 phage sequences. The motif consisted of two purines followed by A or T, at positions 2–4 of the flank, and random sites were matched for genome, strand, codon phase, and open frame. Cas1 was sought in viral sequences by profile search, and the chromosomal sites matched by spacers were compared with 12 lake Cas9 PAMs. Young spacers were defined post hoc. The share of matches that were exact, for which a threshold was specified in advance, was measured in a search that allowed four mismatches, using spacers between repeats that differ at no more than one position. The expected count of type II-C sites for bystander source cells was exploratory.
- **Outputs:** The share of spacers with a match was recorded by repeat family and repeat divergence, along with decoy and viral matches, motif frequency, and Cas1 presence.

### E2. Lake-phage sequences show that a gene’s reading frame continues through the array in five of ten repeat families.

In these five families, the gene encodes an N-terminal domain and then runs into the array, where a typical 36-nt repeat and 30-nt spacer together span 22 codons (Fig. 1a). Searches that were seeded with the repeats of three frame-preserving groups, and so did not sample the families that lose the frame, recovered 722 phage arrays with eight or more repeats. One frame stayed open across 702 of them, compared with 5 of 1,048 ordinary CRISPR arrays from Bacteroidota (Fig. 1c). In-frame repeats occur in other genes [11][12][13], but a translated array also needs spacers that avoid frameshifts and stop codons. In the two main repeat families, nearly all spacers avoided both. Even those that were not 30 nt long usually had a length divisible by three (200 of 212, compared with 110 of 7,996 such spacers in ordinary arrays beside *cas* genes). Likewise, about 99% of spacers lacked stop codons in the gene’s frame, compared with 41–68% in the other frames. Spacer capture beside the purine-rich motif found at many matching host sites does not explain this depletion, because only 58–62% of random host sites with the motif lacked stop codons. Nor was the depletion simply carried over from host genes, as it persisted in spacers whose source DNA the host does not read in the same frame. This persistence weighs against an untranslated guide array, which need not avoid stop codons.

**Limitations.** The arrays could still encode guide RNAs, as in-frame arrays of another system do [14]. Across all ten families, only about 70% of array lineages kept the reading frame, although at least 85% were expected to.

- **Data:** IMG/VR v4.1 (D1); Bacteroidota genomes and CRISPR arrays; Public freshwater metagenome reads (D4)
- **Inputs:** Array-bearing phage sequences came from IMG/VR v4.1. The ten repeat families comprised 3,922 arrays, and the two main families supplied 1,963 and 739 distinct spacers. The 1,048 ordinary arrays came from 31,280 Bacteroidota assemblies, and spacer lengths were compared with those of other ordinary arrays beside *cas* genes.
- **Method:** Each distinct array of eight or more repeats was scored as open if one frame covered at least 95% of it, and ordinary arrays were matched for repeat-spacer length. For the count of stop codons, a custom program found arrays of the two main families by their most common repeats, ignoring genes and frames. In family 1, these repeats came from arrays found through genes, and nine arrays with other repeats were removed after inspection. Lineages were defined as arrays linked by shared spacers. Thresholds were specified in advance for lineages of the ten families and for repeat variants missed by the searches. The comparison of families was exploratory, as were the counts at host sites beside the motif and in the first three codons of spacers.
- **Outputs:** The share of spacers without stop codons was recorded for each frame, and preservation of the frame was recorded for each family, repeat variant, and lineage.

### E3. Comparisons of near-identical spacers show that nonsynonymous substitutions are depleted in the gene’s reading frame.

If the array is translated, purifying selection should lower the ratio of nonsynonymous to synonymous substitution rates (dN/dS) mainly in the gene’s frame. This prediction was tested on near-identical versions of a spacer that had the same neighboring spacer and so had presumably diverged within the array. In the two main repeat families, dN/dS in the gene’s frame was 0.30 (95% CI 0.22–0.42), whereas neutral change that merely avoids stop codons would give 0.73 (Fig. 2). Of the five other frames, four served as controls and together gave a ratio of 1.21. The fifth, termed the mirror frame, shares the gene’s third codon positions on the opposite strand and, like the gene’s frame, gave a low ratio (0.40; Fig. 2). The ratio in the gene’s frame stayed low (0.33) in a stricter test, in which the versions had to share both neighbors and occur in at least two samples each. Under the same criteria, ordinary CRISPR arrays beside *cas* genes gave 1.06 (0.71 with one shared neighbor), and ordinary arrays from the same lakes as the phages were intermediate (0.65, 95% CI 0.34–1.13). In both tests, the phage spacers were more constrained than an open frame alone would require.

![A drawing follows one substitution between two near-identical phage spacers through the codons of six reading frames, beside bars that show dN/dS of 0.30 in the gene’s frame and 0.40 in the mirror frame, below the 0.73 expected for neutral change that avoids stop codons and the 1.21 of four control frames.](figures/ev-constraint-chart.svg)

**Fig. 2.** Nonsynonymous substitutions between near-identical phage spacers are depleted in the gene’s reading frame. At left, an example substitution is numbered by its codon position in all six frames. At right, bars show the ratio of nonsynonymous to synonymous substitution rates (dN/dS) for spacers from two repeat families. The gene’s frame gives 0.30 (95% confidence interval 0.22–0.42), below the 0.73 expected for neutral change that avoids stop codons (vertical dashed line). The mirror frame, which shares the gene’s third codon positions on the opposite strand, gives 0.40, whereas the four other frames, pooled as a control, give 1.21.

**Limitations.** Low dN/dS need not imply function, because the array could encode a protein tail that is merely kept harmless. A replication test of the frame contrast failed, as did two negative controls.

- **Data:** IMG/VR v4.1 (D1); Lake metagenome assemblies; Logan assemblies; GTDB r232 genomes
- **Inputs:** Phage spacers came from IMG/VR v4.1 and, for unscaled values, lake metagenome assemblies. The stricter test also used reads from 244 public runs, and the replication test used additional family 1 spacers from 597 Logan assemblies. Ordinary arrays beside *cas* genes came from NCBI assemblies of Bacteroidota, lactic acid bacteria, and other densely sampled species. The scaled negative control comprised 286 arrays from GTDB r232 genomes.
- **Method:** Near-identical spacers (30 nt long and differing at one to four positions) were joined by a minimum spanning forest. Ordinary spacers were read in their most open frame. Unscaled dN/dS was estimated by Nei–Gojobori counting, excluding pathways through stop codons, with 95% bootstrap intervals. For scaled values, a custom program divided the observed ratio by that expected if the same base changes fell at random sites without creating stop codons. Thresholds were specified in advance for the scaled comparison’s negative control, the replication test, the one-neighbor control (above 0.60), and the Bacteroidota-matching spacers, for which a ratio of 0.70 or more would have narrowed the conjecture. The repeats beyond the stop codon and the count of ordinary arrays from the same lakes were exploratory.
- **Outputs:** dN/dS and its interval were recorded for each reading frame and sequence set, along with the share of resamples in which the gene’s frame fell below all four control frames.

### E4. Strand-specific RNA-seq and freshwater metagenomes show that the arrays are transcribed, persist over time, and sometimes vary in their first spacer.

To encode part of the protein, the array must be transcribed in the sense direction and on the same RNA as the rest of the gene. In a reanalysis of Lake Mendota metatranscriptomes [15], 102 of 103 reads in array-bearing genes came from the sense strand, much as in other long phage genes (97.6%). A second set of lake libraries contained RNA fragments that crossed from the gene’s N-terminal domain into the array, as expected of a single transcript. These fragments, nearly all from one repeat family, were about as numerous as predicted (115 compared with 123). Metagenomes further showed that the arrays can be long-lived, as one 816-nt array was identical on 174 dates in a 20-year series from Lake Mendota [16]. Other arrays, however, occurred in versions with alternative spacers at the same position. In freshwater metagenome reads, apparently young alternatives (those between near-identical repeats) were concentrated at the first position, next to the N-terminal domain. Two counts of these reads found such alternatives at 41–42 of about 735 first positions, compared with 2–3 of about 400 internal positions (the count under the rule specified in advance gave 34 of 634 compared with 8 of 480). Spacer loss alone is unlikely to produce this excess, which is expected if new spacers enter next to the domain.

**Limitations.** First-spacer variation could reflect recombination [2][17] rather than capture, because exchange between arrays appears common. The RNA data neither show translation nor rule out read-through or processing into guide RNAs, and one test suggested cutting.

- **Data:** Lake Mendota metagenomes (D3); Lake Mendota metatranscriptomes (D5); Public freshwater metagenome reads (D4); IMG/VR v4.1 (D1)
- **Inputs:** The Lake Mendota RNA-seq comprised 16 strand-specific libraries from 2020 (PRJNA758276), and the second set comprised 23 public strand-specific lake libraries. The 20-year series comprised 355 dated Lake Mendota metagenomes, and gains and losses were counted separately in 168 genes on dated IMG/VR contigs. Alternative spacers were sought in reads of about 200 mostly freshwater metagenomes. Those at the first position came from 14 public projects, and PRJEB75477 supplied nearly half.
- **Method:** RNA reads were assigned to the sense or antisense strand, and fragments that crossed into the array were counted. Forms of each array were compared between dates, and differences were scored as gains or losses at first or internal positions. Alternative spacers were counted in the two main families where two different spacers, never seen adjacent, shared 14 nt upstream and 12 nt downstream and had flanking repeats that differed at no more than one position. The threshold, a threefold excess at *P* < 0.01, was specified in advance. To control for exchange, a post hoc test omitted the upstream match, so that one crossover sufficed at any position. Further tests used a subset of the reads, older copies of first spacers in other arrays, and the positions of spacers not shared between related arrays.
- **Outputs:** RNA reads were counted by strand, and apparent gains, losses, and alternative spacers were recorded by array position.

## Validation

_None._

## Follow-ups

*If some lake phages encode part of a protein in CRISPR-like spacers copied from hosts…*

### Q1. Can a misplaced CRISPR spacer turn an ordinary gene into one that grows by capturing DNA?

The enzymes that capture spacers are widespread, so this way of building proteins may extend well beyond lake phages. In *Escherichia coli*, spacer insertion duplicates the array’s first repeat [18] and can stray to sites resembling the CRISPR locus [19]. A stray insertion inside a gene could therefore create two repeats that accept further spacers, lengthening the protein if the reading frame stays open. Finding such genes might show that some repeat proteins began as errors of CRISPR immunity.

### Q2. Do the translated repeats form a scaffold that displays spacer-encoded peptides as binding loops?

Making useful protein from arbitrary DNA is a basic evolutionary problem that a ready-made scaffold could ease. Phage T2’s host-recognition domain alternates hypervariable segments with conserved motifs [20], and a jawless vertebrate’s immune receptor binds antigen with the variable parts of its repeats [21]. The lake-phage protein would similarly alternate 12 repeat-encoded residues with 10 spacer-encoded ones, which could protrude as adjacent loops. An answer might reveal a protein that gains new contacts with host molecules by sampling host DNA.

## Data sources

### D1. IMG/VR v4.1

IMG/VR v4.1 records of array-bearing lake phages (IMGVR_UViG_3300009155_000406, IMGVR_UViG_3300020562_000235, IMGVR_UViG_3300049595_002883)

### D2. GenBank Bacteroidota genomes

Bacteroidota assemblies searched for spacer source sites

- [GCA_009924735.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_009924735.1/)
- [GCA_044350155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_044350155.1/)

### D3. Lake Mendota metagenomes

Lake Mendota metagenome time series used for dated arrays and raw reads

- [PRJNA1056043](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1056043)

### D4. Public freshwater metagenome reads

Freshwater metagenome reads, the main contributor among 14 projects with alternative first units

- [PRJEB75477](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB75477)

### D5. Lake Mendota metatranscriptomes

Strand-specific lake RNA libraries used for sense and antisense read counts

- [PRJNA758276](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA758276)

### D6. Rifle aquifer huge phage

Huge phage genome with Cas1-Cas2 beside a small array that begins in a related gene but has an unrelated repeat (RIF_PHAGE_CU_29_17)

- [PRJEB35371](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB35371)

### D7. Qinghai-Tibet salt-lake reads

Salt-lake viral metagenome reads of the prior report [3] (not analyzed)

- [PRJCA005626](https://ngdc.cncb.ac.cn/bioproject/browse/PRJCA005626)

## References

1. Seed et al. 2013, Nature. “A bacteriophage encodes its own CRISPR/Cas adaptive response to evade host innate immunity.” A bacteriophage was reported to encode its own CRISPR/Cas adaptive response, used to evade the host’s innate immunity. [Link](https://doi.org/10.1038/nature11927)
2. Al-Shayeb et al. 2020, Nature. “Clades of huge phages from across Earth’s ecosystems.” Huge phage CRISPR arrays carried spacers targeting co-occurring bacterial hosts, including σ70 and tRNA synthetase genes, proposed to repress host genes; most lacked Cas1-Cas2. [Link](https://doi.org/10.1038/s41586-020-2007-4)
3. Gu et al. 2021, iScience. “Saline lakes on the Qinghai-Tibet Plateau harbor unique viral assemblages mediating microbial environmental adaption.” In viromes of three Qinghai-Tibet Plateau saline lakes, one phage carried nine CRISPR-like repeats and eight spacers inside a predicted ORF; neither had database matches, and later insertion was suggested. [Link](https://doi.org/10.1016/j.isci.2021.103439)
4. Zheng et al. 2016, PLoS ONE. “Predominance of Single Prophage Carrying a CRISPR/cas System in “*Candidatus Liberibacter asiaticus*” Strains in Southern China.” A CRISPR array lay within an annotated ORF of a *Candidatus* Liberibacter asiaticus prophage but ran opposite to it and was interpreted as noncoding. [Link](https://doi.org/10.1371/journal.pone.0146422)
5. Shmakov et al. 2020, Communications Biology. “Mapping CRISPR spaceromes reveals vast host-specific viromes of prokaryotes.” Spacers were strongly enriched for virus-matching k-mers and depleted of self-matches, suggesting most spacers derive from largely unsampled host-specific viromes and self-targeting is purged. [Link](https://doi.org/10.1038/s42003-020-1014-1)
6. Medvedeva et al. 2019, Nature Communications. “Virus-borne mini-CRISPR arrays are involved in interviral conflicts.” Archaeal portoglobovirus genomes carried leader-preceded intergenic mini-CRISPR arrays lacking *cas* genes whose spacers targeted related viruses; acquisition by host adaptation modules was inferred, not demonstrated. [Link](https://doi.org/10.1038/s41467-019-13205-2)
7. Zhou et al. 2025, Nature. “Cas9 senses CRISPR RNA abundance to regulate CRISPR spacer acquisition.” In the type II-C system of *Neisseria meningitidis* with *cas1* and *cas2* overexpressed, deleting *cas9* removed the PAM of new viral spacers. [Link](https://doi.org/10.1038/s41586-025-09577-9)
8. Hoikkala et al. 2021, mBio. “Cooperation between Different CRISPR-Cas Types Enables Adaptation in an RNA-Targeting System.” In *Flavobacterium columnare*, the Cas13b-only VI-B array (36-bp repeats) acquired spacers from both host and phage genomes, and only with the II-C *cas1* present, showing in-trans adaptation by II-C machinery. [Link](https://doi.org/10.1128/mbio.03338-20)
9. Hooton and Connerton 2015, Frontiers in Microbiology. “*Campylobacter jejuni* acquire new host-derived CRISPR spacers when in association with bacteriophages harboring a CRISPR-like Cas4 protein.” In *Campylobacter jejuni* PT14 carrying phages that encode a Cas4-like protein, all spacers gained by the host’s type II-C array were of host origin. [Link](https://doi.org/10.3389/fmicb.2014.00744)
10. Camargo et al. 2023, Nucleic Acids Research. “IMG/VR v4: an expanded database of uncultivated virus genomes within a framework of extensive functional, taxonomic, and ecological metadata.” IMG/VR v4 provides more than 15 million uncultivated virus genomes and genome fragments. [Link](https://doi.org/10.1093/nar/gkac1037)
11. Ogata et al. 2000, Science. “Selfish DNA in Protein-Coding Genes of *Rickettsia*.” A novel 150-bp palindromic repeat occurred 44 times in the *Rickettsia conorii* genome, inserted in frame within 19 likely functional ORFs, and in other *Rickettsia* species. [Link](https://doi.org/10.1126/science.290.5490.347)
12. Camacho-Aguilar et al. 2026, Pathogens. “New Insights into CRISPR-like Arrays in *Helicobacter pylori*: An Exploratory Analysis from Genomic Data.” Among eight *Helicobacter pylori* genomes, some CRISPR-like fragments lay within *cagA* and were described as translated; spacers did not match phage or other foreign DNA. [Link](https://doi.org/10.3390/pathogens15050461)
13. Claverie and Abergel 2016, Virologica Sinica. “CRISPR-Cas-like system in giant viruses: why MIMIVIRE is not likely to be an adaptive immune system.” Four virophage-matching 15-nt repeats lie in one reading frame of a mimivirus gene and were proposed to act as peptides rather than as nucleotide sequences. [Link](https://doi.org/10.1007/s12250-016-3801-x)
14. Xu et al. 2026, bioRxiv. “RNA-guided transcriptional repression by TIGR-Tas systems.” TIGR guide arrays can lie within the *tas* coding sequence without disrupting its reading frame, typically in disordered regions; selection on these residues was not tested. [Link](https://doi.org/10.64898/2026.09.09.750476)
15. Tran et al. 2023, bioRxiv. “Viral impacts on microbial activity and biogeochemical cycling in a seasonally anoxic freshwater lake.” Metagenomes and 16 RNA-seq libraries from seasonally anoxic Lake Mendota were used to study viral effects on microbial activity. [Link](https://doi.org/10.1101/2023.04.19.537559)
16. Rohwer et al. 2025, Nature Microbiology. “Two decades of bacterial ecology and evolution in a freshwater lake.” A series of 471 metagenomes was collected from Lake Mendota over 20 years (TYMEFLIES). [Link](https://doi.org/10.1038/s41564-024-01888-3)
17. Varble et al. 2019, Nature Microbiology. “Recombination between phages and CRISPR−cas loci facilitates horizontal gene transfer in staphylococci.” In staphylococci, spacers recombined with matching phage sequences and mediated specialized transduction of CRISPR loci or adjacent genes. [Link](https://doi.org/10.1038/s41564-019-0400-2)
18. Yosef et al. 2012, Nucleic Acids Research. “Proteins and DNA elements essential for the CRISPR adaptation process in Escherichia coli.” In *Escherichia coli*, the first repeat of the CRISPR array served as the template for the repeat inserted with a new spacer. [Link](https://doi.org/10.1093/nar/gks216)
19. Nivala et al. 2018, Nature Microbiology. “Spontaneous CRISPR loci generation in vivo by non-canonical spacer integration.” In *Escherichia coli*, spacers were integrated at hundreds of off-target sites resembling the native CRISPR locus, and putative natural cases appeared in other microbes, including *Sulfolobus islandicus*. [Link](https://doi.org/10.1038/s41564-017-0097-z)
20. Trojet et al. 2011, Genome Biology and Evolution. “The gp38 Adhesins of the T4 Superfamily: A Complex Modular Determinant of the Phage’s Host Specificity.” In the gp38 adhesin of phages such as T2 and T6, the domain determining host receptor affinity had four hypervariable segments separated by conserved glycine-rich motifs. [Link](https://doi.org/10.1093/gbe/evr059)
21. Han et al. 2008, Science. “Antigen Recognition by Variable Lymphocyte Receptors.” A jawless vertebrate’s variable lymphocyte receptor bound a sugar antigen on a concave surface assembled from the most variable regions of its leucine-rich repeats. [Link](https://doi.org/10.1126/science.1162484)

## Related conjectures

- [189. CRISPR-like arrays inside phage TnpB/Cas12f-like genes may be translated as part of the protein](../../02-gene-editors/189-crispr-like-arrays-inside-phage-genes/conjecture.md)
- [218. Some Bacillota prophages may direct host type III CRISPR systems against lytic transcripts of related phages](../../02-gene-editors/218-type-iii-crispr-arrays-in-prophages/conjecture.md)
- [77. Polintons, DNA viruses of a tunicate, may store antisense gene fragments in CRISPR-like arrays](../../02-gene-editors/077-spacer-arrays-in-tunicate-viruses/conjecture.md)
- [131. Some mucosal bacteria may acquire CRISPR spacers even from the chromosomes of their animal hosts](../../02-gene-editors/131-animal-dna-in-crispr-arrays/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some lake phages may encode part of a protein in CRISPR-like spacers copied from host chromosomes (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/108

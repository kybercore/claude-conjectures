---
id: 245
title: "Bacteria of many phyla may use an inherited phage terminase to transfer chromosomal fragments between cells"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Bacteria", "Horizontal transfer", "Gene evolution", "Gut", "Horizontal gene transfer", "Gene gain and loss", "Gene transfer", "Domesticated genes", "Recombination", "Microbial genomics", "Bacterial evolution", "gene transfer agents", "large terminase", "homologous recombination", "Bacteria; length match mostly gut Clostridia", "Microbes", "Evolution", "Genes and RNA", "Genomes", "DNA reads", "Protein databases"]
related: [314, 158, 239, 234]
version: 3
released_at: "2026-12-17T16:21:25Z"
source: "https://conjectures.claude.com/genome-gazing/245"
---

# 245. Bacteria of many phyla may use an inherited phage terminase to transfer chromosomal fragments between cells

## Teaser

In one town’s sewage, many bacterial genera that inherit these DNA-packaging motors release chromosomal fragments of fixed length, as expected if the fragments fill capsids.

## Significance if true

Phages pack DNA into their capsids with a motor protein, the large terminase. Some bacteria have domesticated this machinery to make gene transfer agents, particles that carry fixed-length chromosomal fragments between cells. If the conjecture is correct, many more bacteria, from diverse phyla, would use a vertically inherited terminase in the same way, and in some, mostly gut bacteria, particle capacity would help set the length of DNA that strains exchange. Domesticated viruses could thus provide a widespread route of gene flow among bacteria.

## Summary

Gene transfer agents have arisen at least three times [1], and outside Alphaproteobacteria they have been found experimentally in *Brachyspira*, *Desulfovibrio*, and the archaeon *Methanococcus voltae* [2]. They appear to be common in Alphaproteobacteria [3] and the gut [4], but their contribution to natural recombination is unresolved [5][6]. A genome census now shows that about one bacterial species in seven inherits a phage large terminase (TerL) like an ordinary host gene (Fig. 1a). In one town’s sewage viromes, 69 of 87 analyzable genera that carry this TerL (broadly defined) yielded chromosomal fragments of one genus-specific length, compared with 21 of 139 other genera. In strain genomes, the segments acquired by recombination become abruptly rarer above roughly this length in one-third to one-half of the genera tested, mostly in gut Clostridia (Fig. 1c). Moreover, genera that have lost several genes for receiving DNA rarely retain TerL. The inherited TerL may therefore package fixed-length chromosomal fragments into particles that, like gene transfer agents, carry genes between cells (Fig. 1a).

![A typical phage's terminase packs phage DNA for infection, while a terminase inherited by about one in seven bacterial species may pack fixed-length chromosomal fragments into particles that reach another cell, above bars showing one fragment length in 69 of 87 carrier genera against 21 of 139 others, and an abrupt drop in longer acquired segments in 21 of 42 genera against 1 of 91 controls.](figures/figure.svg)

**Fig. 1.** Inherited phage large terminases (TerL) may package chromosomal DNA for gene transfer. (a) A typical phage TerL packages phage DNA into capsids (top). In 28,710 bacterial species, TerL is inherited like a host gene and may package chromosomal fragments into particles (light orange) that reach other cells (bottom). Dashes mark proposed elements, and drawn DNA lengths are illustrative. (b) In one town’s sewage viromes, 69 of 87 genera carrying an inherited TerL (broadly defined) yielded chromosomal fragments of one genus-specific length, compared with 21 of 139 other genera. (c) Fragment transfer should produce an abrupt drop in the frequency of segments acquired by recombination above the fragment length (right). Strain genomes showed a drop near this length in 21 of 42 genera with fixed-length DNA, mostly in gut Clostridia. A drop at any scanned length occurred in 1 of 91 control genera, which lack an inherited TerL and were sampled less deeply.

## Outcome

_None._

## Evidence

### E1. Bacterial genomes from at least 41 phyla encode a phage large terminase (TerL) that is inherited like an ordinary host gene.

A genome census identified 28,710 species as carriers of an inherited TerL, about one in seven of the 189,801 bacterial species in the Genome Taxonomy Database (Fig. 2b). TerL was counted as inherited in a lineage if it followed the host phylogeny and usually occurred as a single intact copy, away from the integration and replication genes that mark a prophage (Fig. 2a). These criteria excluded all P2, lambda, Mu, and P22 prophage groups of Enterobacteriaceae but recovered 10 of 14 known or candidate gene transfer agents (GTAs), without using similarity to these positive controls (Fig. 2b). The criteria also accepted two known false positives, a *Borrelia* plasmid prophage and the archaeal phage phiCh1. In Alphaproteobacteria, carriers made up 59% of the species surveyed, close to the 57.5% of genomes reported to contain *Rhodobacter*-type GTA clusters [3], although a second census gave 50%. Outside this class, carriers still made up about one species in nine, including 5,799 species of Clostridia, but were nearly absent from several other large groups. The inherited TerL genes are under purifying selection (median dN/dS 0.11) and seldom occur alone, as 406 of 433 bacterial families with carriers also inherit a capsid or portal gene. Vertical inheritance of phage particle genes thus extends far beyond Alphaproteobacteria.

![A drawing contrasts a terL gene passed to descendant species with one in a prophage, and bars show inherited TerL in 15% of bacterial species, 59% of Alphaproteobacteria, 11% of other bacteria, 10 of 14 known or candidate gene transfer agents and no P2, lambda, Mu or P22 prophage group.](figures/ev-census-chart.svg)

**Fig. 2.** About one bacterial species in seven inherits a phage large terminase (TerL). (a) TerL counts as inherited if it follows the host phylogeny and usually lies away from prophage integrase and replication genes. (b) Inherited TerL was found in 28,710 species (15% of all bacteria, including unsurveyed species), comprising 12,275 Alphaproteobacteria (59% of those surveyed) and 16,435 other bacteria (11%). The same criteria recovered 10 of 14 known or candidate gene transfer agents (positive control) and excluded all tested Enterobacteriaceae prophage groups (negative control), but accepted two known false positives (not shown).

**Limitations.** Inheritance alone does not establish DNA delivery, because defective prophages can also be inherited [7]. Only 2% of TerL loci in closed genomes outside Alphaproteobacteria lay near full sets of particle genes, versus 62% within Alphaproteobacteria.

- **Data:** GTDB release r232 (D1); IMG/VR v4.1 (D4); Pfam-A 39.0 (D5)
- **Inputs:** The census used proteomes of 183,595 species (174,399 bacterial and 9,196 archaeal) from Genome Taxonomy Database (GTDB) release r232, with genomes at least 60% complete and under 10% contaminated. Profiles came from Pfam-A 39.0, and 49,855 viral terminases came from closed IMG/VR v4.1 genomes.
- **Method:** Proteomes were searched with pyhmmer, using Pfam profiles and custom jackhmmer profiles. A TerL group was counted as inherited if it occurred in at least half of a genus, family, or order, and was single-copy in 80% of carriers and intact in 85%. At most 25% of its loci could lie within 20–35 genes of an integrase, Mu transposase, or phage replication gene. The group also had to agree with the host tree in 70% of resolved quartets, wherever at least ten were resolved, and 70% of its copies had to be closer to another carrier than to any virus. A full set of particle genes comprised portal, capsid, neck, and tail genes within 25 genes of TerL. The second census covered a stratified draw of 16,011 species.
- **Outputs:** Carrier status was recorded per species, family, and phylum. Carriers were 16.5% of the 174,399 bacterial species surveyed and 15.1% of all those in GTDB (12.8% in the second census). False-positive rates, estimated from prophage-like groups that met all other criteria, were 6.5% at family rank and 8.1% at genus rank.

### E2. Long reads from sewage viromes show that most analyzable genera with an inherited TerL release chromosomal fragments of one genus-specific length.

In a reanalysis of DNase-treated sewage viromes from one town, the lengths of bacterial DNA fragments formed a single peak in 69 of 87 genera that carry an inherited TerL, compared with 21 of 139 other genera (Figs. 1b, 3). The fragments came from across the chromosome, and their peak length, termed the packaged length, ranged from 3.7 to 17 kb among genera. Similar fragments have been reported in stool [4], and a reanalysis of other stool viromes [8] largely reproduced the packaged lengths of 30 genera, nearly all of them gut Clostridia. Three of these lengths were already published [4], and a supplementary table of that study lists such fragments for at least two more of the 30 genera. The strongest stool peak lay within 20% of the packaged length in 24 of these genera, compared with 8.7 expected by chance, and longer fragments were usually depleted. Some packaged lengths also recurred in raw sewage from Quebec City that was sequenced with cells present and without nuclease treatment. Sharp peaks appeared there in only 20 genera, fewer than one-third of those examined. However, all 20 peaks lay within 8% of the packaged length, compared with 3.6 such matches expected by chance. Many carrier genera thus release DNA of uniform length, as they should if their TerL fills capsids.

![A cell with an inherited terL releases equal chromosomal fragments and another cell unequal ones, beside bars showing one fragment length in 79% of 87 carrier genera and 15% of 139 other genera, each above a dashed bar for chance.](figures/ev-particles-chart.svg)

**Fig. 3.** Most analyzable bacterial genera (at least three reads) with an inherited phage large terminase (TerL) release chromosomal fragments of one genus-specific length. At left, cells release illustrative fragments. At right, solid bars show that read lengths in one town’s sewage viromes formed a single peak in 69 of these 87 broadly defined TerL carriers (79%), compared with 21 of 139 other genera (15%), which are not counted as carriers and serve as the control. Dashed bars show the percentages expected by chance when read lengths are shuffled, corresponding to 20 carriers and 12 other genera.

**Limitations.** Fixed fragment lengths could reflect co-occurring phages or other lineage traits rather than packaging by the inherited TerL. The predicted length peaks were not evident in activated sludge, whole cultures or a separate blind stool test.

- **Data:** Sewage long-read viromes (D2); Stool virus-like particles (D3); Sandpiper 2.0 profiles (D6)
- **Inputs:** Three sewage viromes from raw influent and three from treated effluent (PRJNA853368, SRR20000434 to SRR20000439), all digested with DNase, supplied 873,000 long reads, of which 3,836 were host DNA. The stool viromes were 97 PacBio runs of virus-like particles from healthy volunteers (PRJNA835720, 46.5 million reads). Raw sewage from Quebec City, concentrated on capture beads, supplied nanopore reads of size-selected DNA (PRJNA1134722) for 69 genera with a packaged length. Controls for the phage search were reads of pooled lysates of known transducing phages and the *Bacillus subtilis* particle PBSX (SRR29839314), and reads of the *Caulobacter* gene transfer agent (SRR15980077). Enrichment in viromes was measured in Sandpiper 2.0 profiles of 86 projects with virus and cell fractions.
- **Method:** A custom program assigned sewage virome reads to genera by eight-residue peptide matches. A peak required half of a genus’s reads (at least three in all) to lie within a 1.3-fold window under 20 kb, with at most one-tenth much longer. The peak rested on two or three reads in 18 of the 69 carrier genera with a peak and in 13 of the 21 others. With five or more reads, peaks occurred in 47 of 58 carrier genera, against 8 of 90 others. Of the 87 carrier genera, 69 were Clostridia or Alphaproteobacteria; in other classes, peaks occurred in 11 of 18 carrier genera, against 17 of 130 others. Peaks were counted, and the spread of fragments across the chromosome was judged from the overlap between reads. The broad definition of carriers adds four genera that the census excludes, including *Faecalibacterium*, to 83 that it accepts (66 with a peak). Stool and Quebec City reads were assigned by nucleotide matches and compared with the length distribution of their sequencing run (for Quebec City, that of the run’s assigned reads of at least 1.5 kb). Packaged lengths tested in stool were predicted from virome reads or, for some genera, from recombined tracts. The phage search compared phage and host read counts in 91 genus–sample pairs from stool. A sewage test on 2,385 reads and the test for depletion of longer fragments were specified in advance, whereas the strongest-peak measure, the use of the Quebec City data, and one rule of the phage search were exploratory.
- **Outputs:** The analysis gave read-length histograms per genus and run, and packaged lengths for 88 genera from 28 orders and 11 phyla (69 from peaks, 16 from pairs of reads, and 3 from stool).

### E3. Strain genomes suggest that the fragments reach other cells, because recombined tracts become abruptly rarer near the packaged length in 21 of 42 genera, mostly in gut Clostridia.

Genomes of closely related strains, mostly assembled from metagenomes, were compared to find recombined tracts, the segments that a strain has acquired from others. A particle cannot deliver more DNA than it holds [9], so transfer of fixed-length fragments should leave an excess of tracts just below the packaged length measured in viromes. This excess appeared in 17 of the 24 genera tested (pooled *P* < 0.00005, against shuffled packaged lengths). A larger set of genera was then scanned for a step, a length above which tracts become abruptly rarer (Fig. 4a). Steps occurred in 21 of 42 genera with a known packaged length, but in only 1 of 91 noncarrier control genera (Fig. 4b). Controls were sampled less deeply, however (a median of 398 tracts per genus, compared with 749), and steps were found mostly in genera with many tracts. Among genera with at least 700 tracts, 17 of 22 had a step, compared with 1 of 22 controls, and among those with fewer, 4 of 20 did, compared with 0 of 69 controls. Although the scan was blind to the packaged length, all 21 steps fell within 20% of it, compared with 7.6 such matches expected by chance (Fig. 4b). At a stricter threshold, set at the 95th percentile of its controls, a second scanning program found steps in 16 of 45 genera (compared with 6 of 110 controls), and again all 16 steps lay near the packaged length. In these genera, viromes and genomes thus point to the same length, which suggests that the packaged fragments contribute to recombination. The question of whether the *Faecalibacterium* gene transfer agent contributes to that genus’s high genome plasticity had been raised and left open [4].

![A proposed particle may deliver a DNA fragment to other cells, so recombined tracts should seldom exceed its length, beside bars showing a step in 21 of 42 genera with a known packaged length against 1 of 91 noncarrier controls, and all 21 steps within 20% of that length against 7.6 expected by chance.](figures/ev-tracts-chart.svg)

**Fig. 4.** Strain genomes suggest that packaged DNA fragments reach other cells. (a) Recombined tracts, segments acquired from other strains, should show a step, becoming abruptly rarer above the packaged length measured in viromes. Tract lengths are illustrative. (b) Steps occurred in 21 of 42 genera with a known packaged length, mostly in gut Clostridia, compared with 1 of 91 TerL noncarriers (top). These control genera lack an inherited phage large terminase (TerL) and were sampled less deeply. All 21 steps in the first group fell within 20% of the packaged length, compared with 7.6 expected by chance (bottom).

**Limitations.** Traits of the carrier lineages other than the terminase could explain the steps in tract length. A wider scan found steps in only about one-fifth of carrier genera, with carriers barely above noncarriers outside Clostridia and Alphaproteobacteria.

- **Data:** GTDB release r232 (D1)
- **Inputs:** Tracts were sought in 69,898 GTDB r232 genomes of 2,169 species (at least 75% complete, under 5% contaminated, N50 of at least 20 kb). Packaged lengths for 66 genera came mostly from a subset of the virome reads. Of the 42 genera scanned, 7 had lengths based on two reads (4 of the 21 with a step) and 4 had lengths from stool (3 in the full list of 88 genera, where one of the four has a length from a pair of sewage reads instead); one of the 21 lost its peak when more reads were added, and six had been examined in an earlier comparison of tract lengths. The wider scan covered 6,254 species and 769 bacterial genera, and its 186 carrier genera included 17 that the census excludes.
- **Method:** A custom program defined a tract as a stretch with at least eight sequence differences between two strains, bounded by conserved flanks. The excess was measured, as specified in advance, by comparing tract counts at 0.75–1.03 and 1.1–1.5 times the packaged length. The blind scan used one random subsample of tracts (25 others gave 20–25 steps, 95% of them near the packaged length, and 0–4 steps in controls) and counted a drop between 3.2 and 16 kb as a step at z above 3. The second scanning program required z above 5.4, and the other programs for detecting tracts were applied unblinded. Census carriers were pooled with other species that retain a terminase, an exploratory choice.
- **Outputs:** The analysis gave the lengths of 462,736 recombined tracts, with a step length and z score per genus. The 21 genera with a matching step span six orders and three phyla and contain 970 (3.4%) of the 28,710 carrier species.

### E4. Gene content comparisons show that genera rarely retain TerL after losing several competence genes, suggesting a link between TerL and the ability to receive DNA.

Within lineages that inherit TerL, 2,308 Pfam protein families were ranked by how often genera had lost them together with TerL. The top six, ahead even of the particle genes, were domains of four competence proteins, which import and recombine DNA. One is the uptake channel ComEC, and the others (ComM, YraN, and DprA) act after DNA entry. Two proteins that act earlier, by bringing free DNA to the channel, ranked only 379th (the pilus ATPase) and 804th (the receptor ComEA). This pattern fits DNA that arrives in a particle and then enters through ComEC, a route shown for the *Rhodobacter* and *Bartonella* gene transfer agents [5][10] but untested in most carriers. Recipients of both agents also use DprA [5][11], and those of the *Bartonella* agent also use ComM [5]. Across 293 alphaproteobacterial genomes, *comEC*, *comF*, and *dprA* were already found to covary in evolutionary rate with the genes of the *Rhodobacter* agent [12]. Retention of TerL was then measured in 186 genera, from 12 phyla, in which at least one species had lost three or more of the four top-ranked competence genes (a single species in 111 genera), counting only those species. Only 14 (8%) retained TerL, compared with a mean of 78% among other species of the same families, and retention remained rare when Alphaproteobacteria were excluded. A shared regulon or lifestyle could cause such joint loss, but TerL persisted in 77% of 545 control genera that had lost the flagellum instead (Fig. 5). Such a link with competence is expected if TerL serves gene transfer, because a lineage that cannot receive DNA would not need to package it.

![Beside cells that have lost or kept the proteins that import and recombine DNA, bars show TerL retained in 8% of 186 genera that lost three or more of four competence genes, against a mean of 78% among other species of the same families and 77% of 545 genera that lost the flagellum.](figures/ev-loss-chart.svg)

**Fig. 5.** Bacterial genera rarely retain the inherited phage large terminase (TerL) after losing several competence genes, whose products import and recombine DNA. Crosses mark example losses, and the dashed line marks the expected block in DNA uptake. Bars show that TerL persists in 14 of 186 genera (8%) that lost at least three of four competence genes, counting only species with these losses. In the two controls, TerL persists in a mean of 78% of other species of the same 70 families and in 419 of 545 genera (77%) that lost the flagellum but kept competence genes.

**Limitations.** TerL could disappear with the competence genes through a general loss of mobile DNA. Most genera retained TerL after losing *comM* or *dprA*, so the association depends on losing several competence genes.

- **Data:** GTDB release r232 (D1); Pfam-A 39.0 (TerL calls); an earlier Pfam release (ranked families)
- **Inputs:** The ranking covered 2,308 families from an earlier Pfam release, across 1,505 GTDB r232 genera from 110 taxonomic families. Retention was measured in those species of 186 genera from 70 taxonomic families that had lost three or more of *comEC*, *comM*, *dprA*, and *yraN*, and in the other species of the same families.
- **Method:** Pfam families were ranked, without selecting candidates, by how often the genera that lost each family also lost TerL. Retention of TerL after loss of competence genes, the flagellum or sporulation was then compared with the share of carriers among other species of the same family. TerL was also compared with other phage terminases and the contractile sheath in 111 genera with larger genomes (at least 2.5 Mb). Highly contiguous genomes had at most five contigs. The cutoff of three lost genes out of four was chosen post hoc, whereas the test specified in advance used the loss of *comEC* and one other gene.
- **Outputs:** The analysis gave a joint-loss rank for each Pfam family and the fraction of genera that retained TerL after each kind of gene loss.

## Validation

_None._

## Follow-ups

*If many bacteria use an inherited phage terminase to package chromosomal DNA for gene transfer…*

### Q1. Do gene transfer particles erase prophages that are too long to fit inside them?

Gene transfer may matter as much for removing DNA as for adding it. Particles holding 3.7–17 kb would rarely fit a whole prophage, yet might erase one by delivering an uninfected donor’s empty insertion site. Natural transformation in *Streptococcus pneumoniae* can remove 10-kb insertions using 2-kb fragments [13] and delete prophages [14], and *Rhodobacter capsulatus* imports particle DNA through transformation-related machinery [10]. An answer could show whether domesticated phages evict parasitic ones, with capsid size shaping which insertions persist.

### Q2. Do bacteria with an inherited terminase lose immune receptors that could detect it?

A bacterium that builds virus-like particles must keep its defenses from killing it before the particles are assembled. One known defense senses an RNA from the terminase genes of staphylococcal phages [15], and bacterial Avs immune receptors recognize viral proteins by conserved folds and active sites [16]. A working terminase must retain its viral fold, so a receptor that detected it could halt particle production and be selected against. Recurrent receptor loss might reveal that bacteria trade some phage resistance for gene exchange.

## Data sources

### D1. GTDB release r232

Bacterial and archaeal genomes and proteomes for the TerL census and recombined-tract scan

### D2. Sewage long-read viromes

Six DNase-treated sewage virome long-read runs from one town

- [PRJNA853368](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA853368)
- [SRR20000434](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20000434)
- [SRR20000435](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20000435)
- [SRR20000436](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20000436)
- [SRR20000437](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20000437)
- [SRR20000438](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20000438)
- [SRR20000439](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20000439)

### D3. Stool virus-like particles

97 PacBio long-read runs of stool virus-like particles from healthy volunteers

- [PRJNA835720](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA835720)

### D4. IMG/VR v4.1

Closed virus genomes whose terminases served as wild relatives in the census

### D5. Pfam-A 39.0

Protein family profiles for terminase annotation

### D6. Sandpiper 2.0 profiles

Community profiles used to measure enrichment of carrier DNA in viromes

## References

1. Kogay et al. 2022, Virus Evolution. “Formal recognition and classification of gene transfer agents as viriforms.” Phylogenies of terminase and capsid proteins placed functional gene transfer agents in at least three clades arising from independent exaptations of distinct caudoviricete ancestors, proposing three viriform families. [Link](https://doi.org/10.1093/ve/veac100)
2. Fogg 2024, Molecular Microbiology. “Gene transfer agents: The ambiguous role of selfless viruses in genetic exchange and bacterial evolution.” This review noted that gene transfer agents distinct from those of Alphaproteobacteria had been found experimentally in *Brachyspira*, *Desulfovibrio* and the archaeon *Methanococcus voltae*, though each had been characterized only briefly. [Link](https://doi.org/10.1111/mmi.15251)
3. Kogay et al. 2019, Genome Biology and Evolution. “Machine-Learning Classification Suggests That Many Alphaproteobacterial Prophages May Instead Be Gene Transfer Agents.” A support vector machine classifier detected *Rhodobacter capsulatus* GTA-like head–tail clusters in 57.5% of 1,423 alphaproteobacterial genomes, many mispredicted as prophages. [Link](https://doi.org/10.1093/gbe/evz206)
4. Borodovich et al. 2026, Nature Communications. “Large-scale capsid-mediated mobilisation of bacterial genomic DNA in the gut microbiome.” Long-read sequencing of fecal capsid DNA from three donors found GTA-like packaging of fixed-length host fragments (4.6–8.9 kb) in *Faecalibacterium* and relatives, leaving DNA delivery unresolved. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12946183/)
5. Québatte & Dehio 2019, Cellular Microbiology. “*Bartonella* gene transfer agent: Evolution, function, and proposed role in host adaptation.” This review weighed horizontal transfer routes in *Bartonella* and proposed that the conserved gene transfer agent BaGTA likely accounts for most recombination, though evidence remained circumstantial. [Link](https://doi.org/10.1111/cmi.13068)
6. Liu & Good 2024, PLoS Biology. “Dynamics of bacterial recombination in the human gut microbiome.” Recombination events in core genomes of 29 gut species showed typical transfer lengths of 6–35 kb in *Bacteroides* and 3–6 kb in *Alistipes*, without resolving transfer mechanisms. [Link](https://doi.org/10.1371/journal.pbio.3002472)
7. Bobay et al. 2014, Proceedings of the National Academy of Sciences. “Pervasive domestication of defective prophages by bacteria.” More than 300 vertically inherited prophages in enterobacterial genomes were under purifying selection, including structural and lysis genes, indicating that bacteria frequently domesticate defective prophages. [Link](https://doi.org/10.1073/pnas.1405336111)
8. Chen et al. 2024, Advanced Science. “Efficient Recovery of Complete Gut Viral Genomes by Combined Short‐ and Long‐Read Sequencing.” Virus-like particles enriched from stool of 135 healthy Chinese adults were sequenced by Illumina and PacBio (83 long-read datasets), deposited under PRJNA835720. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10987132/)
9. Cowley et al. 2018, PLoS Genetics. “Evolution via recombination: Cell-to-cell contact facilitates larger recombination events in *Streptococcus pneumoniae*.” Compared pneumococcal recombination under purified DNA versus cell contact, finding larger events with contact, and argued particle-mediated transfer was limited by particle carrying capacity. [Link](https://doi.org/10.1371/journal.pgen.1007410)
10. Brimacombe et al. 2015, Journal of Bacteriology. “Homologues of Genetic Transformation DNA Import Genes Are Required for *Rhodobacter capsulatus* Gene Transfer Agent Recipient Capability Regulated by the Response Regulator CtrA.” Presented genetic and biochemical evidence that entry of RcGTA-borne DNA into cells requires the putative DNA transport proteins ComEC and ComF. [Link](https://doi.org/10.1128/JB.00332-15)
11. Brimacombe et al. 2014, Molecular Microbiology. “*Rhodobacter capsulatus* DprA is essential for RecA‐mediated gene transfer agent (RcGTA) recipient capability regulated by quorum‐sensing and the CtrA response regulator.” A DprA homolog, which bound single-stranded DNA and sped the loading of RecA onto it, was essential for gene acquisition from the *Rhodobacter capsulatus* gene transfer agent. [Link](https://doi.org/10.1111/mmi.12628)
12. Kogay & Zhaxybayeva 2024, Journal of Bacteriology. “Co-evolution of gene transfer agents and their alphaproteobacterial hosts.” Evolutionary rate covariation across 293 GTA-containing alphaproteobacterial genomes found 59 gene families co-evolving with RcGTA head-tail genes, including competence genes *comEC*, *comF*, and *dprA*. [Link](https://doi.org/10.1128/jb.00398-23)
13. Apagyi et al. 2017, Molecular Biology and Evolution. “Transformation Asymmetry and the Evolution of the Bacterial Accessory Genome.” In *Streptococcus pneumoniae* transformation, insertion rates fell geometrically with genomic island size, whereas 2-kb fragments could drive deletions independent of island length. [Link](https://doi.org/10.1093/molbev/msx309)
14. Kwun et al. 2025, Molecular Biology and Evolution. “Chromosomal Curing Drives an Arms Race Between Bacterial Transformation and Prophage.” In *Streptococcus pneumoniae*, homologous recombination deleted all three tested prophages about as efficiently as it transferred base substitutions, although the prophages also showed ways of resisting deletion. [Link](https://doi.org/10.1093/molbev/msaf259)
15. Banh et al. 2023, Nature. “Bacterial cGAS senses a viral RNA to initiate immunity.” Staphylococcal phages produced a structured RNA from their terminase subunit genes that bound a bacterial cyclase and activated the CBASS antiphage defense. [Link](https://doi.org/10.1038/s41586-023-06743-9)
16. Gao et al. 2022, Science. “Prokaryotic innate immunity through pattern recognition of conserved viral proteins.” Bacterial and archaeal Avs receptors recognized conserved folds, active-site residues, and ligands of hallmark viral proteins, allowing one receptor to detect a wide variety of viruses. [Link](https://doi.org/10.1126/science.abm4096)

## Related conjectures

- [314. Some bacteria may coat segments of their own chromosomes with homologs of archaeal rod-virus capsid proteins](../../06-mobile-dna/314-rod-virus-capsid-homologs-in-bacteria/conjecture.md)
- [158. The mitochondria of some truffles and morels may have acquired capsid genes from tailed bacteriophages](../../06-mobile-dna/158-phage-head-genes-in-mitochondria/conjecture.md)
- [239. Some root bacteria may use T-DNAs tipped with telomere repeats to transform fungi in nature](../../06-mobile-dna/239-telomere-tipped-t-dnas-in-root-bacteria/conjecture.md)
- [234. Some nucleases of gut bacteria may use two zinc-finger arrays to recognize conserved phage genes](../../02-gene-editors/234-two-armed-zinc-finger-nucleases/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Bacteria of many phyla may use an inherited phage terminase to transfer chromosomal fragments between cells (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/245

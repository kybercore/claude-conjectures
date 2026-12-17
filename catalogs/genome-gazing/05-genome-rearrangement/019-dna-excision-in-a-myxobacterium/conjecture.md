---
id: 19
title: "A freshwater myxobacterium may restore dozens of interrupted kinase genes by precisely excising DNA elements"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Bacteria", "Genome rearrangement", "Mobile elements", "Freshwater", "Mobile genetic elements", "DNA elimination", "Recombination", "Microbial genomics", "Site-specific recombination", "Myxobacteria", "Gene-interrupting elements", "An uncultured freshwater myxobacterium (Polyangia) and sludge relatives", "Microbes", "Genes and RNA", "Evolution", "DNA reads", "RNA reads", "Genomes"]
related: [73, 60, 164, 123]
version: 6
released_at: "2026-12-17T16:18:54Z"
source: "https://conjectures.claude.com/genome-gazing/19"
---

# 19. A freshwater myxobacterium may restore dozens of interrupted kinase genes by precisely excising DNA elements

## Teaser

Biofilm sequencing suggests that many kinase genes exist in two forms, interrupted in about half of the chromosome copies and restored in the rest.

## Significance if true

Some genes become intact only when a DNA element that interrupts them is excised. Ciliates keep many such genes interrupted in the germline and restore them in the somatic genome, but bacteria are known to restore relatively few. If the conjecture is correct, a freshwater myxobacterium would be an exception, restoring many genes in some chromosome copies while leaving them interrupted in others. Like ciliates and some cyanobacteria, this bacterium could then maintain two versions of its genome, which in its case would differ at many genes.

## Summary

Bacteria excise gene-interrupting elements mainly in specialized cells, such as spore mother cells [1] and the nitrogen-fixing cells of some filamentous cyanobacteria [2]. These cyanobacteria have up to a dozen reported elements per genome [3][4], or 39 if unconfirmed candidates are included [2], whereas the ciliate *Paramecium* has some 45,000 [5]. Short metagenomic reads from a laboratory freshwater biofilm now reveal signatures of excision at about 150 sites assigned to an uncultured myxobacterium. At a typical site, about half of the chromosome copies carry an element. In the other half, the element is missing and its flanks are joined, often completing the coding sequence of a kinase domain. Closely spaced elements are usually retained or lost together, and long reads from several related myxobacteria show the same linkage and also capture lost elements as free DNA rings. The freshwater myxobacterium may thus precisely excise about 150 elements, restoring dozens of interrupted genes, most of which encode kinases (Fig. 1a).

![A drawing compares cyanobacteria, with up to 12 DNA elements, and a myxobacterium, with about 150 whose proposed excision would restore 60–70 genes, mostly kinases, above bars showing excision junctions at 149 of 190 sites and unbroken domains at 83 of 150 element-free junctions, against none in controls.](figures/figure.svg)

**Fig. 1.** A freshwater myxobacterium may restore dozens of genes by excising the DNA elements that interrupt them. (a) Some cyanobacteria carry up to 12 elements (39 including unconfirmed candidates), whereas the myxobacterium carries about 150. One typical site is enlarged; about half of chromosome copies carry the element (orange) and the other half lack it. Dashes mark proposed steps and products, and tick positions and stack heights are illustrative. (b) Two border junctions connect an element to its flanks, and excision would join the flanks (mended junction) and circularize the element (ring junction). Biofilm DNA reads show all three forms (four junctions) at 149 of 190 candidate sites (177 with weaker read support). None of 760 shuffled-end controls, which pair ends from different sites, was found. (c) Unbroken protein domains span 83 of 150 mended junctions (65 kinase, 18 other) but none of 450 with-element controls (border and ring junctions).

## Outcome

_None._

## Evidence

### E1. Short DNA reads from a freshwater biofilm show the junctions expected of precise excision at about 150 sites assigned to an uncultured myxobacterium.

Public metagenomes of a laboratory biofilm were searched for DNA elements that are integrated in some chromosome copies and excised from others. Such an element should give rise to four junctions: two border junctions connect the integrated element to its flanks, a mended junction joins the flanks after excision, and a ring junction forms when the excised element circularizes (Fig. 1b). The assembly of one sample yielded 190 candidate sites with at least three of these junctions, and the mended junction could be assigned at 150 of the sites, where raw reads from two samples crossed it and both borders at 149. An independent search of the reads agreed, finding all four junctions at 149–177 of the candidates, depending on the read support required. The same search did not find any of 760 control junctions, which paired ends from different sites. For most of the 150 sites with an assigned mended junction, the ratio of mended to border junctions indicated that about half of the chromosome copies lacked the element. Pooled over sites, this fraction was 53% in one sample and 51% in the other (Fig. 2). These results suggest that excision is both widespread in the myxobacterium’s genome and common in its population.

![A drawing shows DNA reads across an element's two border junctions and across the mended junction (in about half of chromosome copies) and ring junction expected after its excision, and bars show the mended junction was assigned at 150 of 190 candidate sites and all four junctions were found at 149–177 by an independent search, against 0 of 760 control junctions that pair ends from different sites.](figures/ev-joints-chart.svg)

**Fig. 2.** Biofilm DNA reads show junctions expected of precise excision in a myxobacterium. Above, border junctions connect an element to its flanks. Excision would join the flanks (mended junction) and circularize the element (ring junction). Pooled over sites, an estimated 53% and 51% of chromosome copies in two samples lack the element. Below, the mended junction was assigned at 150 of 190 candidate sites, which have at least three assembled junctions. An independent search found all four junctions at 149–177 sites, depending on the read support required, but found none of 760 control junctions, which pair ends from different sites.

**Limitations.** Junction counts cannot distinguish excision controlled by the bacterium from ordinary mobile elements excising together. One analysis could not rule out inversion at 112 of 190 sites, although imperfect tracing supported excision at 43 ambiguous sites.

- **Data:** NCBI SRA; Freshwater biofilm DNA (D1)
- **Inputs:** Short DNA reads of nine biofilm samples (NCBI SRA project PRJNA594786), six of which contain the freshwater myxobacterium, and public assemblies of SRR10663364 and SRR10663362. The main counts used SRR10663364 (28-fold coverage) and SRR10663367. Further samples included the thinly covered SRR10663360 and a control that nearly lacks the organism (SRR10663366).
- **Method:** A custom program searched assembly graphs for sets of four junctions with shared ends. Candidate sites were assigned to a relative of JAXLYE01, a placeholder genus in the Genome Taxonomy Database (GTDB). Raw reads were aligned to each junction, and the fraction of copies with the mended junction was calculated as mended reads divided by the sum of mended reads and mean border reads. The independent search used separate code, was blind to junction type, and required two fragments per junction (177 sites) or five (149 sites), each with exact 15-nucleotide matches on both sides. A second analysis called sites anew and used raw reads to trace elements from end to end at ambiguous sites, where the assembly did not give the element’s length. Some thresholds outside the independent search were exploratory.
- **Outputs:** Reads across each junction at each site, the fraction of copies with the mended junction per site and per sample, and element lengths.

### E2. Protein domain searches indicate that these excisions would restore split domains in 60–70 genes, most of which encode kinases.

Precise excision would rejoin any protein domain that an element splits, so the four junction sequences of each site were translated and searched for unbroken domains. In the freshwater myxobacterium, such domains spanned 83 of 150 mended junctions but did not span any of the 450 border and ring junctions (Figs. 1c, 3). A separate search likewise found unbroken domains at 72 sites, spread over 60–70 genes. At 57 of these sites, the domain belonged to a protein kinase (Fig. 3), a class of enzyme that is abundant in myxobacteria [6]. Genes split in this way can remain under purifying selection: in related myxobacteria from wastewater sludge, the halves of 21 such genes were as conserved as whole genes (dN/dS 0.10–0.13). Restoring a split gene requires an enzyme to excise the element, and comparable elements in cyanobacteria can encode their own recombinase [3]. In the freshwater myxobacterium, however, 122 of 139 partly assembled elements did not contain a detectable recombinase gene. Most elements may therefore depend on enzymes encoded elsewhere, much as integron cassettes depend on a separately encoded integrase to recognize [7] and excise them [8].

![A drawing shows an element splitting a gene's protein domain, which excision would rejoin, and stacked bars show unbroken domains at 83 of 150 mended junctions (65 kinase), at 72 sites (57 kinase) in 60–70 genes in a separate search, and at none of 450 border and ring junctions.](figures/ev-genes-chart.svg)

**Fig. 3.** In a freshwater myxobacterium, excising DNA elements would restore split domains in 60–70 genes, mostly encoding kinases. The diagram shows the mended junction, which joins an element’s flanks, and the controls, which join element to chromosome (border junctions) or the element’s ends together (ring junction). Bars show that unbroken domains spanned 83 of 150 mended junctions (65 in kinase domains), 72 sites in a separate search (57 in kinase domains), and none of 450 controls. About 21 of the 83 junctions were identified using the domain itself and are therefore not independent tests.

**Limitations.** Gene restoration could be a by-product of element mobility, because transposon excision can also restore genes [9]. The restored genes are not shown to be used: proteins remain unobserved, RNA data inconclusive, and many reading frames incompletely assembled.

- **Data:** Pfam (D6); GTDB draft genomes; Biofilm RNA (D2)
- **Inputs:** The four junction sequences of each of 150 freshwater sites, 139 partly assembled freshwater elements and Pfam domain models. NCBI and GTDB draft genomes of the family JAEUJZ01, and metagenomic contigs of relatives. Six biofilm RNA libraries from a separate experiment (NCBI SRA PRJNA669586, SRR12835383 to SRR12835388).
- **Method:** Each junction was translated in all frames and searched for Pfam domains that span it. The separate search used an exploratory 25-residue cutoff and included 16 sites at which the mended junction was inferred. Elements were searched for recombinase domains. The 10 elements examined further had serine-integrase-type ends, and an element counted as recombinase-free only if it lacked the gene along its whole length. RNA and DNA fragments that crossed each junction were counted by exact matching and by alignment.
- **Outputs:** Spanning domains for each junction type, completeness of each reading frame, recombinase genes per element and RNA fragments per junction.

### E3. Read pairs from the freshwater myxobacterium show that closely spaced elements are usually retained or lost together, and read depth tentatively suggests that the excised DNA persists.

Where two elements lay within 300 nucleotides of each other, read pairs showed whether a single DNA molecule retained both, one, or neither. Only 6 of 224 molecules retained just one, compared with 98–112 expected under independent excision (Fig. 4a). This linkage could mean that neighboring elements are excised together, or that the biofilm contains a separate, element-free strain. Such a strain, if long established, should carry distinctive sequence variants in the DNA flanking the sites, and even a 99.9% identical strain would give about 43 such variants in the regions examined. However, two searches did not find any variant linked to element loss. An element-free strain should also roughly halve read depth inside the elements. Instead, depth inside 83 elements was close to that of the chromosome (median ratios of 0.83–1.00 in four samples), suggesting that the missing DNA remains in the biofilm (Fig. 4b). As expected if this DNA circularizes, ring junctions were common (0.64 per mended junction). Such rings could be inherited like plasmids rather than newly excised, but searches of 123 elements did not find any replication, partition, or transfer domains. The sequence, depth, and ring data thus favor recent excision over an established element-free strain.

![Two bar charts, the first beside small DNA drawings, show that 110 of 224 DNA molecules retain both neighboring elements, 108 lack both and 6 lack just one, against 98–112 expected under independent excision, and that read depth inside 83 elements is 0.83–1.00 of chromosome depth, against about half expected with an element-free strain.](figures/ev-linkage-chart.svg)

**Fig. 4.** In a freshwater myxobacterium, neighboring elements (excisable DNA segments) are usually retained or lost together, and excised DNA may persist. (a) Of 224 DNA molecules whose read pairs cover two element sites within 300 nucleotides, 110 retain both elements and 108 lack both. Only 6 lack just one, compared with 98–112 expected under independent excision. (b) Median read depth inside 83 elements is 0.83–1.00 of chromosome depth across four biofilm samples. A ratio near 0.5 is expected if chromosome copies lacking elements belong to a separate, element-free strain, although such a strain remains possible.

**Limitations.** Chromosome copies lacking the elements could reflect a separate clone or strain rather than fresh excision. Ring junctions, the signature of circularized elements, did not clearly show the expected increase with element loss.

- **Data:** NCBI SRA; Freshwater biofilm DNA (D1); Pfam (D6)
- **Inputs:** Read pairs covering 21 pairs of neighboring sites (NCBI SRA SRR10663364 and SRR10663367). Raw reads of four biofilm samples (PRJNA594786) over 83 elements (0.53 Mb in total), and junction counts from six samples. Sequences of 123 elements and Pfam domain models.
- **Method:** Each molecule was classed as retaining both elements, lacking both, or mixed, and expected counts assumed independent excision at the frequency measured for each site. Adding five site pairs of unclear layout gave 19 mixed molecules among 260 (10 in a separate count). Depth inside each element was divided by matched chromosomal depth, and the blinded analysis compared depths without knowledge of which ends belong to the element. The two searches of flanking DNA phased read pairs at 42,849 and 48,438 positions, with junctions of neighboring elements masked (post hoc in one search). Three further tests counted flanking variants, genome-wide variants and isolated assembly differences. Their cutoffs and an expected depth ratio of 0.85 were specified in advance, whereas the main depth threshold and the assignment of ends were exploratory.
- **Outputs:** Observed molecules in each class, expected mixed molecules, relative depth per element and sample, ring junctions per mended junction, and variants linked to element loss.

### E4. Long reads from several related myxobacteria capture excised elements as free rings and show that elements up to about 15 kb apart are usually excised together.

Because the freshwater myxobacterium is known only from short reads, free rings were sought in long reads from its relatives in wastewater sludge. Excised rings, such as those of *Bordetella petrii* [10], have the same junction as tandem repeats, but only repeats continue into flanking DNA. Of 1,252 reads across ring junctions, just 4 entered the flanks. By contrast, 296 had the length of a whole ring, compared with 48 expected by chance (Fig. 5a). Long reads also revealed linkage, the joint loss of neighboring elements, over several kilobases. In a Virginia sludge species with 78 elements (at least 9 nested inside others) and dozens of interrupted genes, a typical element was missing from only 19% of chromosome copies. Yet molecules that lacked at least one of two neighbors usually lacked both (84% of 616 observations in two runs; in a separate count of one run, 84% of 489, compared with about 10% expected under independent excision but just short of the 85% required; Fig. 5b). Nearly all of these neighbors lay within 10 kb of each other, but pooled reads from three other species showed linkage at 10–15 kb. If linkage came from an established element-free strain, element loss would be confined to one lineage. In Utrecht sludge, however, two clonal lineages of the Virginia species each had copies with and without the element at 41 of 44 sites, arguing against such a strain in that population.

![Two bar charts with small DNA drawings show that 296 of 1,252 long reads across ring junctions have the length of a whole ring, against 48 expected by chance, while only 4 enter a flank as in a tandem repeat, and that in a Virginia species 84% of molecules lacking at least one of two neighboring elements lack both, against 10% expected under independent excision but just short of the 85% required.](figures/ev-relatives-chart.svg)

**Fig. 5.** Long reads from sludge myxobacteria capture excised DNA elements as free rings and show joint loss of neighboring elements. (a) Of 1,252 reads across ring junctions, where element ends meet, 296 had whole-ring length, compared with 48 expected by chance. Only 4 entered flanking DNA, as tandem-repeat reads would. (b) In a Virginia species, molecules lacking at least one of two neighbors lacked both in 84% of 489 observations, largely from four loci, compared with 10% expected under independent excision but just below the 85% required. Pooled reads from three other species showed joint loss at 10–15 kb (not plotted).

**Limitations.** The sludge species are only relatives of the freshwater myxobacterium and could carry ordinary mobile elements. Linkage was not shown beyond 15 kb, distant sites seemed unlinked, and few chromosome copies are estimated to lose all elements.

- **Data:** Virginia sludge long reads (D3); Utrecht sludge reads (D4); GenBank draft genome
- **Inputs:** PacBio HiFi reads of Virginia sludge containing JAEUKA01 sp044228505 (NCBI SRA SRR30545106, used for the main counts at 150- to 290-fold coverage, and SRR30545107), and a 94% complete draft genome of a sister strain (GenBank GCA_044228505.1). Nanopore reads of eight Utrecht samples (PRJNA1474467) and of other activated sludge (PRJEB83983). Further PacBio HiFi reads (SRR35571890, SRR35571891, PRJNA1552241) and fosmid pools of San Jose sludge (PRJNA203656). Short reads of close relatives from five further projects (SRR14172119, DRR438524, SRR33545297, SRR37993752, SRR19038524).
- **Method:** Long reads were aligned to draft genomes, and deletions with exact ends were called without a prior list of sites. Matches between read length and element length were compared with the number expected by chance. Molecules that lacked just one of two neighboring elements were counted by distance and compared with the number expected under independent excision. A sister species (JAEUKA01 sp016794465) and a Nannocystales relative were each tested alone, and the pooled count combined the sister species with two others. Hi-C contacts were compared with those expected under independent and all-or-none excision. Nanopore reads were sorted into groups by strain similarity, with exploratory bounds, and classed by the presence of each element and by nearby alleles. Thresholds for the ring, linkage (85% in Virginia) and Nannocystales tests were specified in advance.
- **Outputs:** Full-length ring reads compared with chance, elements and ring junctions per population, the fraction of copies lacking each element, linkage by distance, and sites at which both lineages show both states.

## Validation

_None._

## Follow-ups

*If a freshwater myxobacterium restores dozens of interrupted genes by precisely excising DNA elements…*

### Q1. Do the excised rings return to their own sites, making dozens of kinase genes reversible switches?

Germline and somatic genomes usually occupy separate cells or nuclei, but one bacterial chromosome might alternate between these roles. A *Streptococcus pyogenes* prophage toggles DNA repair by excising and reintegrating [11], and in a mycobacterial phage, one protein controls whether a serine integrase inserts or excises [12]. Some myxobacterial elements have serine-integrase-type ends, and reinsertion could explain why excised DNA seems to persist without detectable replication genes. An answer could reveal cells that set and reset their combinations of working kinases.

### Q2. Did the elements spread through kinase genes by targeting DNA that encodes conserved catalytic motifs?

A whole gene family could come under common control because mobile DNA recognizes what its members share. Most restored genes encode protein kinases, which are unusually numerous in some myxobacteria [13] and whose conserved motifs could offer one integrase many similar targets. Likewise, animal *Dada* transposons target conserved sites in multicopy RNA genes [14], and self-splicing inteins surveyed across the tree of life tend to occupy conserved protein regions [15]. The answer might show whether expanded gene families predispose bacteria to ciliate-like genomes.

## Data sources

### D1. Freshwater biofilm DNA

Short-read DNA of laboratory freshwater biofilms containing the uncultured myxobacterium, plus one control sample

- [PRJNA594786](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA594786)
- [SRR10663360](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10663360)
- [SRR10663362](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10663362)
- [SRR10663364](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10663364)
- [SRR10663365](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10663365)
- [SRR10663366](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10663366)
- [SRR10663367](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10663367)
- [SRR10663368](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10663368)

### D2. Biofilm RNA

RNA of six biofilm libraries from the same kind of reactor

- [PRJNA669586](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA669586)
- [SRR12835383](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12835383)
- [SRR12835384](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12835384)
- [SRR12835385](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12835385)
- [SRR12835386](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12835386)
- [SRR12835387](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12835387)
- [SRR12835388](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12835388)

### D3. Virginia sludge long reads

Long accurate reads of pilot-plant sludge and the draft genome of JAEUKA01 sp044228505

- [SRR30545106](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30545106)
- [SRR30545107](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30545107)
- [GCA_044228505.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_044228505.1/)

### D4. Utrecht sludge reads

Nanopore DNA reads and RNA reads of a Dutch treatment plant, and nanopore reads of other activated sludge

- [PRJNA1474467](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1474467)
- [PRJNA1419821](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1419821)
- [PRJNA1422168](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1422168)
- [PRJEB83983](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB83983)

### D5. Other relatives’ reads

Reads of CALFML01, two JACKDW01 species, JAEUKA01 sp016794365, cultured strain MRC-1, and close relatives of the freshwater strain in five projects; fosmid pools of San Jose sludge

- [SRR29844870](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29844870)
- [SRR17907852](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17907852)
- [SRR24442553](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24442553)
- [DRR668358](https://www.ncbi.nlm.nih.gov/sra/?term=DRR668358)
- [GCA_055378245.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_055378245.1/)
- [SRR35571890](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35571890)
- [SRR35571891](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35571891)
- [PRJNA1552241](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1552241)
- [PRJNA203656](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA203656)
- [SRR14172119](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14172119)
- [DRR438524](https://www.ncbi.nlm.nih.gov/sra/?term=DRR438524)
- [SRR33545297](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33545297)
- [SRR37993752](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37993752)
- [SRR19038524](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19038524)

### D6. Pfam

Protein domain models used to call domains across junctions and recombinases in elements

## References

1. Mageeney et al. 2020, Nucleic Acids Research. “New candidates for regulated gene integrity revealed through precise mapping of integrative genetic elements.” Mapping integrative elements across 2168 genomes recovered known regulated-gene-integrity cases, including excision restoring *sigK*/*spsM* in spore mother cells, though the known heterocyst cases (*nifD*/*hupL*/*fdxN*) were not fully recovered, and found 19 new candidates. [Link](https://doi.org/10.1093/nar/gkaa156)
2. Qiu et al. 2019, bioRxiv. “Developmentally Regulated Genome Editing in Terminally Differentiated N2-Fixing Heterocysts of *Anabaena cylindrica* ATCC 29414.” Heterocyst genome sequencing of *Anabaena cylindrica* revealed at least six DNA elements (about 0.12 Mbp) deleted during differentiation, restoring interrupted *nifH1*, *nifD*, and *hupL*, and named 33 further potential deletions. [Link](https://doi.org/10.1101/629832)
3. Hilton et al. 2016, PLoS ONE. “Surveying DNA Elements within Functional Genes of Heterocyst-Forming Cyanobacteria.” Searching 3 kb flanking recombinase (*xis*) genes in 38 genomes, the survey found 101 gene-interrupting elements, up to 11 in *Calothrix* sp. PCC 7103. [Link](https://doi.org/10.1371/journal.pone.0156034)
4. Uesaka et al. 2024, Plant and Cell Physiology. “Restoration of the Functional nif Gene Cluster by Complex Recombination Events during Heterocyst Development in the Nitrogen-Fixing Cyanobacterium *Calothrix* sp. NIES-4101.” Reported seven excisions at nitrogen fixation genes of *Calothrix* NIES-4101 and five preliminary ones at other genes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11249958/)
5. Arnaiz et al. 2012, PLoS Genetics. “The *Paramecium* Germline Genome Provides a Niche for Intragenic Parasitic DNA: Evolutionary Dynamics of Internal Eliminated Sequences.” Sequencing the *Paramecium tetraurelia* germline cataloged about 45,000 short internal eliminated sequences, precisely excised from somatic DNA by the domesticated transposase PiggyMac, many within genes. [Link](https://doi.org/10.1371/journal.pgen.1002984)
6. Pérez et al. 2008, Proceedings of the National Academy of Sciences. “Eukaryotic-like protein kinases in the prokaryotes and the myxobacterial kinome.” Surveyed 626 prokaryotic genomes for eukaryotic-like protein kinases, finding that seven myxobacterial strains together encoded 892, some at eukaryote-like genomic densities. [Link](https://doi.org/10.1073/pnas.0806851105)
7. MacDonald et al. 2006, Nature. “Structural basis for broad DNA-specificity in integron recombination.” The crystal structure of an integron integrase bound to a cassette site showed that recognition depends on the position of two flipped-out bases rather than on canonical DNA. [Link](https://doi.org/10.1038/nature04643)
8. Richard et al. 2024, Science Advances. “Cassette recombination dynamics within chromosomal integrons are regulated by toxin-antitoxin systems.” Examined how chromosomal integron cassette recombination is controlled, showing that promoter-containing toxin-antitoxin cassettes kill cells when overall cassette excision rates become too high. Engineered *Vibrio cholerae* excised 120 of 179 cassettes at least once, and single clones of a related strain lost up to 104, without mending genes. [Link](https://doi.org/10.1126/sciadv.adj3498)
9. Pasternak et al. 2010, PLoS Genetics. “Irradiation-Induced *Deinococcus radiodurans* Genome Fragmentation Triggers Transposition of a Single Resident Insertion Sequence.” In *Deinococcus radiodurans*, excision of an *ISDra2* derivative from *tetA* required TnpA, restored tetracycline resistance at about 2×10^-3, and rose roughly tenfold after irradiation. [Link](https://doi.org/10.1371/journal.pgen.1000799)
10. Lechner et al. 2009, BMC Microbiology. “Genomic island excisions in *Bordetella petrii*.” In *Bordetella petrii* cultures, genomic islands excised from the chromosome, with circular intermediates detected for six of seven islands, and variants lost four islands entirely. [Link](https://doi.org/10.1186/1471-2180-9-141)
11. Scott et al. 2008, Journal of Bacteriology. “Phage-Associated Mutator Phenotype in Group A Streptococcus.” A *Streptococcus pyogenes* prophage controlled mismatch repair by excising and reintegrating in response to growth, replicating separately while excised. [Link](https://doi.org/10.1128/jb.01569-07)
12. Ghosh et al. 2006, PLoS Biology. “Control of Phage Bxb1 Excision by a Novel Recombination Directionality Factor.” In mycobacteriophage Bxb1, the protein gp47 bound complexes of the serine integrase with DNA, blocking integration and enabling excision. [Link](https://doi.org/10.1371/journal.pbio.0040186)
13. Treuner-Lange 2010, PLoS ONE. “The Phosphatomes of the Multicellular Myxobacteria Myxococcus xanthus and Sorangium cellulosum in Comparison with Other Prokaryotic Genomes.” The genomes of the myxobacteria *Myxococcus xanthus* and *Sorangium cellulosum* encoded more eukaryotic-like protein kinases than all other genomes analyzed. [Link](https://doi.org/10.1371/journal.pone.0011164)
14. Kojima and Jurka 2013, PLoS ONE. “A Superfamily of DNA Transposons Targeting Multicopy Small RNA Genes.” *Dada* DNA transposons targeted well-conserved sequences in multicopy small nuclear RNA and transfer RNA genes, with one family found in fishes and several invertebrates. [Link](https://doi.org/10.1371/journal.pone.0068260)
15. Swithers et al. 2009, BMC Evolutionary Biology. “Conservation of intron and intein insertion sites: implications for life histories of parasitic genetic elements.” In a survey across the three domains of life, inteins and most group I introns lay preferentially in conserved regions of their host proteins. [Link](https://doi.org/10.1186/1471-2148-9-303)

## Related conjectures

- [73. Several tarsonemid mites may restore reading frames by excising short transposon-like elements from somatic DNA](../../05-genome-rearrangement/073-possible-dna-excision-in-mites/conjecture.md)
- [60. Bdelloid rotifers may precisely excise hundreds of DNA segments from the genome in most of their cells](../../05-genome-rearrangement/060-rotifer-dna-in-two-forms/conjecture.md)
- [164. Oncaeid copepods may excise transposon-filled intron segments and even exons from within genes in somatic cells](../../05-genome-rearrangement/164-dna-excision-within-copepod-genes/conjecture.md)
- [123. Pigeon lice may excise giant Crypton transposons from somatic DNA but retain them in sperm](../../05-genome-rearrangement/123-transposon-loss-in-pigeon-lice/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). A freshwater myxobacterium may restore dozens of interrupted kinase genes by precisely excising DNA elements (Version 6). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/19

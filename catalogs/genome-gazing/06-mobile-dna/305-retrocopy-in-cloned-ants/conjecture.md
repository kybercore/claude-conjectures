---
id: 305
title: "A retrocopy in paternally cloned ants may derive from maternal mRNA of another species"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Invertebrates", "Mobile elements", "Horizontal transfer", "Mobile genetic elements", "Horizontal gene transfer", "Retroelements", "Gene transfer", "Germline", "Insects", "Evolutionary genomics", "Social insect reproduction", "retrocopy", "social hybridogenesis", "androgenetic cloning", "Harvester ants Messor structor (clonal males) and M. ibericus", "Animals", "Genes and RNA", "Evolution", "DNA reads", "Genomes", "RNA reads"]
related: [110, 304, 18, 286]
version: 1
released_at: "2026-12-17T16:22:05Z"
source: "https://conjectures.claude.com/genome-gazing/305"
---

# 305. A retrocopy in paternally cloned ants may derive from maternal mRNA of another species

## Teaser

Queens of one ant species clone males of another, and one clonal line carries an intron-free gene copy with nucleotides typical of the queens’ species.

## Significance if true

Queens of the harvester ant *Messor ibericus* clone males of another species, *M. structor*, whose sperm they need to produce hybrid workers. Although these cloned sons develop from the queens’ eggs, they are thought to inherit nuclear genes only from their father. If the conjecture is correct, one clonal line would be an exception, with a queen’s mRNA copied into a son’s genome and the copy inherited by later clones. Maternal mRNA could thus carry gene sequences between animal species.

## Summary

Nuclear genes occasionally pass between species, for example into a parasitic plant [1] or paternally cloned clams [2]. Some transfers are proposed to have occurred through RNA [3], including maternal cytoplasmic retrotransposon RNA entering androgenetic stick insect offspring [4]. Because mRNA can be reverse-transcribed into a genome [5], such a transfer could leave an intron-free gene copy (retrocopy) that matches the donor species. A reanalysis of published genomic reads [6] now reveals a retrocopy of a lipoprotein-receptor gene in 24 cloned *M. structor* males of one line, but not in their wild, nonclonal conspecifics (Fig. 1a). Although inserted in *M. structor* DNA, this retrocopy matches *M. ibericus* at eight of ten sites that distinguish the two species (Fig. 1b). The matching nucleotides are absent from the males’ endogenous gene and could not be traced to any allele sampled from wild *M. structor*. The retrocopy may instead derive from an *M. ibericus* queen’s mRNA that was copied into the DNA of her cloned sons (Fig. 1a).

![An M. ibericus queen’s spliced mRNA is proposed to be reverse-transcribed into the DNA of her cloned M. structor sons, which carry a retrocopy at a site that is empty in wild M. structor, above charts showing that the retrocopy, unlike the endogenous gene, matches M. ibericus at eight of ten sites and that it was not found in wild M. structor or three related species.](figures/figure.svg)

**Fig. 1.** A retrocopy (intron-free gene copy) in one line of cloned *Messor structor* males may derive from an *M. ibericus* queen’s mRNA. (a) Queens clone these males from sperm. In the proposed route (dashed), a queen’s spliced lipoprotein-receptor mRNA would have been reverse-transcribed into a son’s genome, although no exact source allele was found. The observed retrocopy (solid) occupies a site that is empty in wild, nonclonal *M. structor*. Boxes mark exons (not to scale). (b) In 24 males of one clonal line, the retrocopy matches *M. ibericus* at eight of ten sites that distinguish the species and matches *M. structor* at two. All eight *M. ibericus* matches lie in the retrocopy’s first 45%. The males’ endogenous, intron-containing gene (control) matches *M. structor* at all ten. (c) The retrocopy was found in all 24 cloned males but in none of 68 sequencing runs in which the empty site was read (of 69 runs examined from wild *M. structor* and three related species).

## Outcome

_None._

## Evidence

### E1. Genomic reads show that one line of cloned *M. structor* males carries a lipoprotein-receptor retrocopy whose 5′ part matches the queens’ species, *M. ibericus*.

Published reads from 24 cloned males [6] contained two forms of a lipoprotein-receptor gene: the endogenous gene, with its introns, and a 2,147-nucleotide retrocopy that spans ten exon junctions. The retrocopy is inserted in *M. structor* DNA and has a 4-nucleotide target-site duplication, but it lacks the poly(A) tail seen when LINE-1 retrotransposons copy host mRNA into poxvirus genomes [7]. Consistent with a single insertion, the retrocopy’s read depth was 0.9–1.4 times that of the endogenous gene. If the retrocopy had been made from this gene, the two should have the same nucleotides. However, the endogenous gene matched *M. structor* at all ten diagnostic sites that distinguish the two species, whereas the retrocopy matched *M. ibericus* at the first eight. Over its whole length, the retrocopy differed from the gene at 15 positions, and at 14 of these it had the nucleotide that is common in *M. ibericus*. All 14 positions lie in the first 45% of the retrocopy (Fig. 2), so this part derives from an *M. ibericus*-type sequence.

![An alignment of ten diagnostic sites shows the cloned males’ endogenous gene matching M. structor at all ten and their intron-free retrocopy matching the queens’ species, M. ibericus, at the first eight, above a map of the retrocopy whose first 45% holds all 14 M. ibericus-type differences from the gene.](figures/ev-copy-chart.svg)

**Fig. 2.** In 24 cloned *Messor structor* males, the 5′ part of a lipoprotein-receptor retrocopy (an intron-free gene copy) matches the queens’ species, *M. ibericus*. Above, circles represent nucleotides at ten sites that distinguish the species (in order, not to scale), and vertical lines mark matches. The males’ endogenous, intron-containing gene (control) matches wild *M. structor* at all ten, whereas the retrocopy matches *M. ibericus* at the first eight. Below, the whole 2,147-nucleotide retrocopy is drawn to scale. Of its 15 differences from the endogenous gene, 14 match *M. ibericus*, and these lie in the retrocopy’s first 45%.

**Limitations.** The retrocopy could be a library artifact, because its insertion junctions were read only in short reads. Transfer as RNA remains untested, and searches of other ants’ eggs for the retrocopy’s splice form were inconclusive or negative.

- **Data:** Cloned male reads (D2); Messor oertzeni genome (D6)
- **Inputs:** Illumina whole-genome reads from 24 cloned males of one line (PRJNA1145159) [6], a reconstructed sequence of the retrocopy and its flanks, and the *M. oertzeni* reference genome (GCA_973577575.1). In this reference, the gene lies at OZ313617.1:4,562,136–4,592,873, and the insertion site lies near 7.554 Mb on OZ313613.1.
- **Method:** A custom program used allele-neutral 24-mers to retrieve read pairs, which were aligned with BWA-MEM and deduplicated. A fragment was assigned to the endogenous gene if it extended at least 10 nucleotides into an intron, and to the retrocopy if it extended equally far into the next exon or a flank. Nucleotides were then counted at ten sites that distinguish most sampled *M. ibericus* from wild *M. structor*. Support for the conjecture required that at least 95% of reads have the *M. structor* nucleotide at nine or more endogenous sites, in at least three males separately. It also required successful controls and, for the retrocopy at diagnostic sites 2394, 2961, and 2973 (labels, not positions in the retrocopy), at least 95% of reads with the *M. ibericus* nucleotide. This test, the search for a wild source allele, and a search of other ants’ eggs for the retrocopy’s exon 4–5 splice form were specified in advance, after contigs from one clone had been seen.
- **Outputs:** Reads with each species’ nucleotide at each diagnostic site, counted separately for the retrocopy and the endogenous gene. Read-depth ratio at each diagnostic site (males pooled), and nucleotide counts in the flanking DNA.

### E2. Genomic reads from wild *M. structor* and three related species do not reveal the retrocopy or any allele from which it could have been made.

Published sequencing runs from wild ants [6] were used to test whether the retrocopy could have arisen without any transfer between species. Its insertion site was empty in 68 of 69 runs (Fig. 1c), and the remaining run had too few reads to be genotyped. The retrocopy could nevertheless have been made from an *M. structor* allele with the same eight diagnostic *M. ibericus* nucleotides, but these were nearly absent from the pooled *M. structor* runs (at most 2 reads per site, compared with at least 941 with the *M. structor* nucleotide). Runs from the three related species did not reveal a matching allele either. Although six of the eight nucleotides do occur in other species, the remaining two, which lie 12 nucleotides apart and so form one linked mark, appear specific to *M. ibericus* among the *Messor* species examined. Neither of these two nucleotides was seen on more than one read in any of the 65 wild runs with sufficient coverage of the gene. Moreover, the retrocopy as a whole was closer to *M. ibericus* (3 nucleotide differences) than to the related *M. ponticus* (7) or to *M. structor* (14). None of 34 other species-specific retrocopies in wild *Messor* mostly matched *M. ibericus*, although this is too few to show a difference in rate. Together, these results argue against any sampled wild allele as the retrocopy’s source.

**Limitations.** The source could still be an unsampled *M. structor* allele, because the survey was shallow. Both apparently *M. ibericus*-specific nucleotides occur in nine RNA-seq runs labeled *M. structor*, although these predate that species’ taxonomic split.

- **Data:** Wild structor, kin reads (D3); Messor genome reads (D1)
- **Inputs:** Illumina whole-genome reads from 69 wild runs (PRJNA1145159) [6], comprising 51 *M. structor*, 8 *M. ponticus* (one a hybrid with *M. structor*), 6 *M. mcarthuri*, and 4 *M. muticus*. The two runs with an exon-junction read, both labeled MAU4M, are SRR30210546 and SRR30210565. The retrocopy sequence and the ten diagnostic sites were the same as for the cloned males.
- **Method:** A custom program counted exon junctions and, using 27- to 37-mers, both alleles at each diagnostic site in whole runs. A run was genotyped if it had at least four reads at two or more of sites 2394, 2961, and 2973. Finding *M. ibericus* nucleotides at two of these sites in any nonhybrid *M. structor* run would have counted against the conjecture. Fragments were retrieved from up to 4 Gb per run, and the empty insertion site was detected by exact match or through a single-nucleotide variant. Specificity to *M. ibericus* was assessed in public *Messor* runs and genomes available up to November 2026.
- **Outputs:** Allele counts at each site, exon-junction reads, and empty-site reads for each run. Numbers of fragments assigned to the retrocopy or the endogenous gene.

### E3. Genomic reads from *M. ibericus* and its hybrids suggest that the retrocopy arose from an unidentified allele after cloning began, with workers’ sons as one possible route of transfer.

Published sequencing runs from queens, males, and hybrid workers [6] were examined to date the retrocopy and trace its source. The retrocopy was absent from pure *M. ibericus* runs and from an apparently cloned male of another *M. structor* line. One worker’s reads also revealed an empty insertion site in her apparently cloned father, who carried four of the five other retrocopies in the 24 cloned males’ line. Because this father lies on the deepest branch of the clones’ phylogeny, the retrocopy probably arose within the clonal line. The retrocopy’s exact source allele, however, was not found in *M. ibericus*-type ants (searches of 91 runs and of 231 genomes), even in one ant predicted to carry it. The closest allele matched the retrocopy at nine of ten diagnostic sites. An unsampled *M. ibericus* allele could still match fully, because the *M. structor* nucleotides at the retrocopy’s last two diagnostic sites are ancestral in *Messor* and occur in southern *M. ibericus*. Such an allele could have reached the clones through a queen’s mRNA or through hybrid workers, which in *Messor* can produce sons with genes from both parental lineages [8]. In *M. ibericus*, such sons were not found in the field, but three were reported from queenless laboratory colonies [6]. On reanalysis, all three had chromosome tracts from both species, and one carried the retrocopy.

**Limitations.** The retrocopy could have arrived through DNA from a worker’s son rather than a queen’s mRNA. The clones share old variation with *M. ibericus* at 2.1% of examined sites, so an unsampled *M. structor* source remains possible.

- **Data:** Messor genome reads (D1); M. ibericus long reads (D5); Other typed males (D4)
- **Inputs:** Illumina whole-genome reads from 233 runs of queens, males, and hybrid workers deposited as *M. ibericus* (PRJNA1145159) [6], and one retrocopy-free *M. ibericus* PacBio run (SRR35647191). The Illumina runs include the male of another line (SRR30210502), the worker whose father lies on the deepest branch (SRR30210618), and the apparent sons of hybrid workers (SRR30210479, SRR30210748, and SRR30210753). Marker panels comprised five *M. ibericus* and six *M. structor* runs.
- **Method:** Custom programs genotyped the ten diagnostic sites with 27-mers, using five pure *M. ibericus* runs and three hybrid workers as controls. The source allele was sought in 91 retrocopy-free runs and, separately, in 231 genomes, all of the *M. ibericus* type. The ancestry of selected males was estimated in an exploratory analysis of 60 markers in 24 random 1,000-nucleotide segments of the *M. oertzeni* genome, and in a second test on 200 random 500-nucleotide segments. Mitochondrial ancestry was assigned from 170 nucleotides of *cox1*. Because his divergence was even along the genome, the father on the deepest branch was inferred to be a clone.
- **Outputs:** Genotypes at the diagnostic sites and presence of the retrocopy or the empty insertion site in each run. Species ancestry of each segment and mitochondrial type for selected males.

## Validation

_None._

## Follow-ups

*If a queen ant’s mRNA became a gene copy in cloned males of another species…*

### Q1. Can a queen’s mRNA also overwrite genes that her cloned sons already have?

A clonal lineage cannot shed harmful mutations through sex, but maternal mRNA that reaches the lineage’s DNA might occasionally correct one. In human cells, mRNA can template DNA repair [9], and in *Dictyostelium* amoebae, lost introns suggest gene conversion by reverse-transcribed mRNA [10]. Such copying within a single exon is mostly invisible because RNA and gene normally match, but a queen’s mRNA would leave patches of *Messor ibericus* sequence confined to *M. structor* exons. These patches could reveal how often RNA rewrites an animal’s germline DNA.

### Q2. Do the queens’ retrotransposons repeatedly invade the cloned males’ genome through the egg?

Transposons jump between species by largely unknown routes, and cross-species cloning may provide a recurring one. If an ordinary mRNA crossed, retrotransposon RNAs, which encode their own insertion machinery, should cross more readily. In transgenic rodents, such RNA persisted through fertilization [11] and made somatic insertions, and in *Drosophila*, two retrotransposons were expressed in ovaries after Piwi knockdown but inserted into embryonic chromatin [12], one probably after renewed expression in the embryo. Since insects more often exchange DNA transposons [13] than retrotransposons, an influx of mainly retrotransposons might show that reproductive mode shapes which parasites a genome acquires.

## Data sources

### D1. Messor genome reads

Illumina genome reads of cloned *M. structor* males, wild *M. structor*, *M. ibericus*, and related species

- [PRJNA1145159](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1145159)

### D2. Cloned male reads

Genome reads of 24 cloned *M. structor* males of one clone line

- [SRR30210497](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210497)
- [SRR30210518](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210518)
- [SRR30210519](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210519)
- [SRR30210520](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210520)
- [SRR30210521](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210521)
- [SRR30210522](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210522)
- [SRR30210524](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210524)
- [SRR30210525](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210525)
- [SRR30210527](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210527)
- [SRR30210528](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210528)
- [SRR30210529](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210529)
- [SRR30210531](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210531)
- [SRR30210704](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210704)
- [SRR30210705](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210705)
- [SRR30210706](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210706)
- [SRR30210709](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210709)
- [SRR30210710](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210710)
- [SRR30210723](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210723)
- [SRR30210744](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210744)
- [SRR30210745](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210745)
- [SRR30210746](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210746)
- [SRR30210768](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210768)
- [SRR30210843](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210843)
- [SRR30210846](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210846)

### D3. Wild structor, kin reads

Genome reads of 51 wild *M. structor* and 18 *M. ponticus*, *M. mcarthuri*, and *M. muticus*

- [SRR30210539](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210539)
- [SRR30210544](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210544)
- [SRR30210546](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210546)
- [SRR30210547](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210547)
- [SRR30210548](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210548)
- [SRR30210549](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210549)
- [SRR30210550](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210550)
- [SRR30210551](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210551)
- [SRR30210552](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210552)
- [SRR30210554](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210554)
- [SRR30210555](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210555)
- [SRR30210560](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210560)
- [SRR30210563](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210563)
- [SRR30210564](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210564)
- [SRR30210565](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210565)
- [SRR30210567](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210567)
- [SRR30210570](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210570)
- [SRR30210571](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210571)
- [SRR30210572](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210572)
- [SRR30210581](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210581)
- [SRR30210584](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210584)
- [SRR30210585](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210585)
- [SRR30210589](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210589)
- [SRR30210610](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210610)
- [SRR30210611](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210611)
- [SRR30210613](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210613)
- [SRR30210614](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210614)
- [SRR30210615](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210615)
- [SRR30210616](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210616)
- [SRR30210619](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210619)
- [SRR30210620](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210620)
- [SRR30210621](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210621)
- [SRR30210622](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210622)
- [SRR30210623](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210623)
- [SRR30210624](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210624)
- [SRR30210625](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210625)
- [SRR30210626](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210626)
- [SRR30210627](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210627)
- [SRR30210654](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210654)
- [SRR30210655](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210655)
- [SRR30210656](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210656)
- [SRR30210657](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210657)
- [SRR30210661](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210661)
- [SRR30210662](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210662)
- [SRR30210664](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210664)
- [SRR30210672](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210672)
- [SRR30210673](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210673)
- [SRR30210674](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210674)
- [SRR30210679](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210679)
- [SRR30210681](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210681)
- [SRR30210685](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210685)
- [SRR30210686](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210686)
- [SRR30210687](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210687)
- [SRR30210688](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210688)
- [SRR30210689](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210689)
- [SRR30210711](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210711)
- [SRR30210733](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210733)
- [SRR30210734](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210734)
- [SRR30210760](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210760)
- [SRR30210769](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210769)
- [SRR30210770](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210770)
- [SRR30210772](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210772)
- [SRR30210783](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210783)
- [SRR30210784](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210784)
- [SRR30210785](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210785)
- [SRR30210786](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210786)
- [SRR30210787](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210787)
- [SRR30210788](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210788)
- [SRR30210789](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210789)

### D4. Other typed males

Genome reads of a cloned-type male of another line and three apparent sons of hybrid workers

- [SRR30210502](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210502)
- [SRR30210479](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210479)
- [SRR30210748](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210748)
- [SRR30210753](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30210753)

### D5. M. ibericus long reads

PacBio genome reads of one *M. ibericus*

- [SRR35647191](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35647191)

### D6. Messor oertzeni genome

Reference assembly used for gene, insertion-site, and marker coordinates

- [GCA_973577575.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_973577575.1/)
- [OZ313617.1](https://www.ncbi.nlm.nih.gov/nuccore/OZ313617.1)
- [OZ313613.1](https://www.ncbi.nlm.nih.gov/nuccore/OZ313613.1)

## References

1. Yoshida et al. 2010, Science. “Horizontal Gene Transfer by the Parasitic Plant *Striga hermonthica*.” A nuclear gene conserved among grasses occurred in the eudicot witchweed *Striga hermonthica*, was absent from other eudicots, and clustered phylogenetically with its host sorghum’s genes. [Link](https://doi.org/10.1126/science.1187145)
2. Hedtke et al. 2011, Proceedings of the National Academy of Sciences. “Rare gene capture in predominantly androgenetic species.” Mitochondrial and nuclear gene trees showed otherwise androgenetic *Corbicula* lineages occasionally captured low levels of maternal nuclear DNA from other species. [Link](https://doi.org/10.1073/pnas.1106742108)
3. Marquis et al. 2024, Journal of Medical Virology. “The primate‐specific presence of interferon regulatory factor‐5 pseudogene 1.” The primate processed pseudogene *IRF5P1* was proposed to derive from another animal’s *IRF5* mRNA, reverse-transcribed into the primate genome by way of a retrovirus. [Link](https://doi.org/10.1002/jmv.29879)
4. Scavariello et al. 2017, Scientific Reports. “Hybridogenesis and a potential case of R2 non-LTR retrotransposon horizontal transmission in *Bacillus* stick insects (Insecta Phasmida).” Inferred horizontal transfer of an R2 retrotransposon between hybridizing *Bacillus* stick insects, possibly by maternal-haploset exclusion or, in androgenetic offspring, by cytoplasmic R2 RNA. [Link](https://doi.org/10.1038/srep41946)
5. Ono et al. 2015, Scientific Reports 5:12281. “Double strand break repair by capture of retrotransposon sequences and reverse-transcribed spliced mRNA sequences in mouse zygotes.” Cas9-induced breaks in mouse zygotes were sometimes repaired by capturing intron-lacking, reverse-transcribed *Pcnt* and *Inadl* mRNA sequences, alongside retrotransposon insertions. [Link](https://doi.org/10.1038/srep12281)
6. Juvé et al. 2025, Nature. “One mother for two species via obligate cross-species cloning in ants.” *Messor ibericus* queens cloned *M. structor* males from stored sperm; the males’ nuclear genomes matched solely *M. structor*, a species diverged over 5 million years. [Link](https://doi.org/10.1038/s41586-025-09425-w)
7. Fixsen et al. 2022, eLife. “Poxviruses capture host genes by LINE-1 retrotransposition.” Vaccinia captured host-expressed *K3L* transcripts carrying spliced introns, poly(A) tails, and LINE-1 target-site duplications, and cowpox *vGAAP* showed similar signatures, implicating LINE-1 retrotransposition. [Link](https://doi.org/10.7554/elife.63332)
8. Romiguier et al. 2016, Dryad (data for Romiguier et al. 2017, Molecular Ecology 26:1108). “Data from: Convergent evolution of social hybridogenesis in *Messor* harvester ants.” Workers of hybridogenetic *Messor* harvester ants produced males carrying genes of both genetic lineages, raising the possibility of rare gene flow that could maintain interdependent lineage pairs. [Link](https://doi.org/10.5061/dryad.6gr08)
9. Jalan et al. 2025, Nature Communications. “RNA transcripts serve as a template for double-strand break repair in human cells.” Messenger RNA served as a template for double-strand break repair in human cells, and cancer genomes contained whole-intron deletions, a signature of repair guided by spliced mRNA. [Link](https://doi.org/10.1038/s41467-025-59510-x)
10. Ma et al. 2015, BMC Evolutionary Biology. “Evaluation of the mechanisms of intron loss and gain in the social amoebae Dictyostelium.” Patterns of precise intron loss in two *Dictyostelium* species supported a model of gene conversion between genomic DNA and cDNA copied from mature mRNA. [Link](https://doi.org/10.1186/s12862-015-0567-y)
11. Kano et al. 2009, Genes & Development. “L1 retrotransposition occurs mainly in embryogenesis and creates somatic mosaicism.” In transgenic rodents, LINE-1 retrotransposon RNA was carried through fertilization and produced somatic insertions in offspring that had not inherited the transgene. [Link](https://doi.org/10.1101/gad.1803909)
12. Varoqui et al. 2025, Nucleic Acids Research. “Temporal and spatial niche partitioning in a retrotransposon community of the Drosophila melanogaster genome.” The *Drosophila* retrotransposons *gtwin* and *ZAM* were expressed in somatic cells of the female gonad and inserted into chromatin that was accessible during embryogenesis. [Link](https://doi.org/10.1093/nar/gkaf516)
13. Peccoud et al. 2017, Proceedings of the National Academy of Sciences. “Massive horizontal transfer of transposable elements in insects.” A survey of 195 insect genomes inferred at least 2,248 horizontal transfers of transposable elements, with DNA transposons transferring more often than retrotransposons. [Link](https://doi.org/10.1073/pnas.1621178114)

## Related conjectures

- [110. Some gut Clostridia may acquire genes from other bacteria by reverse transcribing whole mRNAs](../../06-mobile-dna/110-bacterial-gene-copies-from-mrna/conjecture.md)
- [304. RNA edits made by ADAR may be inherited as DNA changes in some human retrocopies](../../03-splicing/304-rna-edits-in-retrocopies/conjecture.md)
- [18. A sesame L1 retrotransposon may copy many host mRNAs into ribosomal DNA](../../02-gene-editors/018-gene-copies-in-ribosomal-dna/conjecture.md)
- [286. Horizontal transfer may have repeatedly moved multi-kilobase DNA segments between families of corals and anemones](../../06-mobile-dna/286-dna-transfer-among-corals-and-anemones/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). A retrocopy in paternally cloned ants may derive from maternal mRNA of another species (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/305

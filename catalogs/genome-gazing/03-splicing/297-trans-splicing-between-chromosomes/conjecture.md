---
id: 297
title: "Spiders and horseshoe crabs may assemble BTB–zinc-finger mRNAs by trans-splicing exons from different chromosomes"
status: "conjecture"
being_tested: true
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Invertebrates", "RNA processing", "Chromosome biology", "Trans-splicing", "DNA-binding proteins", "RNA biology", "Genome evolution", "Zinc fingers", "BTB domain", "Spiders and horseshoe crabs", "Animals", "Genes and RNA", "Evolution", "RNA reads", "Genomes", "DNA reads"]
related: [226, 17, 46, 187]
version: 4
released_at: "2026-12-17T16:42:09Z"
source: "https://conjectures.claude.com/genome-gazing/297"
---

# 297. Spiders and horseshoe crabs may assemble BTB–zinc-finger mRNAs by trans-splicing exons from different chromosomes

## Teaser

In RNA from one horseshoe crab, exons encoding a BTB protein-interaction domain were joined to 120 alternative zinc-finger exons spread over several chromosomes.

## Significance if true

The exons of an animal gene usually lie together on one chromosome. This holds even for certain fly genes that use trans-splicing, the joining of exons from separate RNAs. If the conjecture is correct, spiders and horseshoe crabs would be exceptions, encoding a large family of zinc-finger proteins in pieces that lie far apart, often on different chromosomes. These pieces would be transcribed separately and trans-spliced into complete mRNAs. Genome rearrangements could therefore split a gene without destroying it.

## Summary

In the fly genes *lola* and *mod(mdg4)*, trans-splicing joins constant first exons to nearby alternative last exons [1][2]. Trans-splicing also occurs between different genes [3], even across chromosomes, but in insects such events are rarely conserved [4]. Public direct RNA sequencing data from one Atlantic horseshoe crab and three golden orb-weaver spider species now reveal transcripts in which first exons encoding a BTB protein-interaction domain (BTB exons) are joined to distant zinc-finger exons (Fig. 1a). The two parts often mapped to different chromosomes, in the horseshoe crab (83 of 206 joined reads) as well as in the orb-weavers (53 of 78, based on a related spider’s genome). Genome comparisons show that such zinc-finger exons, although dispersed, are conserved as coding sequence. A few house spider RNA-seq reads match the branched intermediate of trans-splicing. Spiders and horseshoe crabs may therefore transcribe BTB exons and dozens of zinc-finger exons separately, often from different chromosomes, and trans-splice the RNAs into complete coding sequences.

![The fly gene lola trans-splices exons that lie together on one chromosome, whereas spiders and horseshoe crabs may trans-splice BTB and zinc-finger exons from two chromosomes into one mRNA, and bar charts show that joined RNA reads often link two chromosomes and that ten house spider molecules match the branched intermediate.](figures/figure.svg)

**Fig. 1.** Spiders and horseshoe crabs may join exons encoding a BTB protein-interaction domain to distant zinc-finger exons by trans-splicing, which links separate RNAs. (a) Trans-splicing joins first exons (gold) to a nearby last exon (blue) in fly *lola*, whereas it would often join BTB (gold) and zinc-finger (orange) exons from different chromosomes in spiders and horseshoe crabs. Solid lines mark observations, and dashed lines mark proposals. (b) Direct RNA reads joining BTB and zinc-finger exons often link two chromosomes in three orb-weaver species (53 of 78, mapped to a relative’s genome) and one Atlantic horseshoe crab (83 of 206). In that crab’s housekeeping genes (an unmatched control), 1 of 1,449 spliced reads continues to another locus. (c) Trans-splicing would form a branched intermediate in which the intron after the BTB exons attaches to an adenosine (A) in the zinc-finger RNA. Ten house spider molecules from 437 RNA-seq runs match this branch, compared with none from 13 genomic DNA control runs.

## Outcome

**Being tested** *by* the Institute of Evolutionary Biology (IBE), Spain

## Evidence

### E1. Direct RNA sequencing of golden orb-weaver spiders and a horseshoe crab reveals transcripts whose BTB and zinc-finger exons often map to different chromosomes.

Published nanopore direct RNA reads from three orb-weaver species [5] were mapped to the genome of a related spider, *Trichonephila antipodiana*. Of 78 reads in which BTB exons were joined to a zinc-finger exon, 53 began on one chromosome and ended on another. These interchromosomal joins were the majority in each species, and six distant zinc-finger exons recurred in two or three species. Similar joins occurred outside spiders, in the Atlantic horseshoe crab (*Limulus*), which carries such BTB exons at five loci. Blood RNA from one male [6] yielded 206 reads in which a BTB splice donor was joined in frame to one of 120 zinc-finger exons. In 83 of these reads, the zinc-finger exon mapped to another chromosome (Fig. 1b). In 117 more, it mapped to the same chromosome as the BTB locus but lay upstream, on the opposite strand, or megabases away. Only the remaining 6 reads entered a tandem row of exons just downstream, the position expected for conventional cis-splicing. By contrast, ordinary exons of housekeeping genes in the same run were almost always spliced locally, with just 1 of 1,449 spliced reads continuing to another locus (Fig. 1b). Because the RNA strand itself was sequenced, template switching during cDNA synthesis does not explain the distant joins.

**Limitations.** Long DNA reads were too sparse to exclude the possibility that the exons are already joined or nearby in DNA. Most joined horseshoe crab reads ended on BTB-bearing chromosomes, so an unassembled BTB locus could make local joins appear distant.

- **Data:** SRA nanopore direct RNA; SRA nanopore DNA reads; NCBI genome assemblies
- **Inputs:** Nanopore direct RNA runs from three golden orb-weaver species (DRR232344, DRR235163, and DRR240647) [5] and from Atlantic horseshoe crab blood (SRR28963436) [6], with the genome assemblies of *T. antipodiana* (GCA_050495765.1) and *Limulus* (GCA_047678235.1). Joins in DNA were sought in 61 Gb of nanopore reads from muscle of the Asian horseshoe crab *Tachypleus tridentatus* (SRP155914), using the assembly of that species (GCF_004210375.1).
- **Method:** Reads containing the 3′ end of the BTB exons were selected with a custom program. Their sequence beyond the splice donor was mapped to the genome and translated in the BTB reading frame, and each join was classified by chromosome, strand, and distance. Ordinary exons were scored at 51 junctions of housekeeping genes in the horseshoe crab run. The preset criteria were at least five reads with a distant join in the first orb-weaver examined, and continuation to another locus in fewer than 1% of reads from ordinary exons.
- **Outputs:** Counts of reads with and without a join in each species, positions of zinc-finger exons relative to their BTB loci, counts of reads that join ordinary exons to another locus, and counts of DNA reads with and without a distant join.

### E2. Long cDNA reads from a tarantula and a velvet spider show that interchromosomal transcripts can run from the BTB domain to a stop codon.

Among cDNA molecules that covered both the BTB domain and the stop codon of an alternative last exon, 41 of 46 from the tarantula *Pterinochilus murinus* began on one chromosome and ended on another. Likewise, 33 of 54 such molecules from the velvet spider *Stegodyphus tibialis* were interchromosomal when mapped to the genome of the related *S. dumicola*. Three further observations support the tarantula result. First, a stricter count, limited to molecules sequenced in full at least twice, still gave 36 interchromosomal molecules with 34 different last exons. Second, splicing was nearly always local at the control junctions between successive BTB exons, where 305 of 315 molecules entered the next exon of the same locus and none was found to switch to another BTB locus. Third, many last exons are clustered in blocks, and most large blocks were joined to BTB exons from several loci. This sharing argues against cis-splicing of each block to a single neighboring BTB locus that the assembly might have missed.

**Limitations.** Joins seen in cDNA could be artifacts generated by reverse transcriptase [7]. Only 30 of 525 velvet spider molecules reaching a known last exon carried BTB exons, so even genuine joins could reflect leaky splicing.

- **Data:** SRA long cDNA reads; NCBI genome assemblies
- **Inputs:** Long cDNA reads from *P. murinus* and *S. tibialis* (SRP333519), with the genome assemblies of *P. murinus* (GCA_053477515.1) and *S. dumicola*.
- **Method:** For each molecule that ran from the BTB domain across the join to the stop codon of a last exon, the two parts were assigned to chromosomes. The preset criteria for each species were ten interchromosomal molecules and at least five last exons among them. Junctions between successive BTB exons served as the control. Molecules that entered a known last exon were classified by the sequence preceding it.
- **Outputs:** Counts of joined molecules in each species, chromosome assignments of both parts, the BTB loci joined to each block of last exons, and the fraction of molecules entering a last exon that carry BTB exons.

### E3. RNA-seq reads from the house spider match the branched intermediate of trans-splicing, suggesting how the exons are joined.

Splicing intermediates were sought in the house spider *Parasteatoda tepidariorum*, which also joins BTB exons to distant zinc-finger exons. Whereas cis-splicing forms a lariat, trans-splicing would form a Y-shaped intermediate, in which the intron after the BTB exons is attached to a branch point in the zinc-finger RNA (Fig. 1c). A search of 437 RNA-seq runs found ten molecules that crossed such a branch junction. These junctions appeared in three RNA-seq projects but not in 13 genomic DNA runs from two laboratories. All ten molecules had the sequence expected of a branch, with the first nucleotide of the intron linked to an adenosine 18–28 nucleotides upstream of the splice acceptor of a distant zinc-finger exon. Moreover, this adenosine was misread as T in every case, an error that also occurs at known branch points. Together, these observations suggest that the spliceosome joins BTB and zinc-finger exons from two separate RNAs.

**Limitations.** Template switching, though predicted to be very rare, could explain these reads because the branch bond was inferred, not measured. Tarantula short reads revealed no branch junctions, confining this evidence to the house spider.

- **Data:** SRA RNA-seq reads; SRA genomic DNA runs; Intron sequences
- **Inputs:** Public RNA-seq reads from *P. tepidariorum*, 13 genomic DNA runs, and the intron sequences downstream of the BTB exons and upstream of the zinc-finger exons.
- **Method:** RNA-seq and genomic DNA reads were searched for junctions that link the start of the intron after the BTB exons to sequence upstream of a distant zinc-finger exon. Each junction was scored for its distance to the splice acceptor and for the base read at the branch point. The number of such reads that template switching would produce was also estimated.
- **Outputs:** Counts of molecules with a branch junction, the position of each branch point and the base read there, matches in genomic DNA, and the number of reads expected from template switching.

### E4. Genome comparisons show that the dispersed zinc-finger exons are conserved as coding sequence and, in the horseshoe crab, mostly match one tandem row of harvestman exons.

To test for conservation, 90 zinc-finger exons of the Atlantic horseshoe crab were sought in an Asian relative, *Tachypleus tridentatus*. Although these lineages diverged about 135 million years ago [8], 88 of the exons had a counterpart, and 84 of these retained the splice acceptor (Fig. 2a). The exons have evolved like coding sequence, with 55% of their substitutions at third codon positions (compared with 34% for upstream sequence; Fig. 2b). Yet 45 of the 88 exons lacked a start codon before the first zinc finger, so their translation would have to begin in another exon. Like the sequences, the dispersed layout was largely conserved: all 27 exons lying over 1 Mb from every BTB locus remained that distant in *T. tridentatus*, and most others remained near a locus. A possible ancestral layout is seen in harvestmen, arachnids whose related zinc-finger exons form a tandem row beside their BTB exons. In one harvestman genome, this row contained the best match for most horseshoe crab zinc-finger arrays joined to BTB exons (66 of 108) but for few others (3 of 810). The matching horseshoe crab exons lie on five chromosomes, in a different order from the harvestman exons, so they may descend from a harvestman-like row by copying and rearrangement.

![Beside a drawing of two horseshoe crabs that share 88 of 90 zinc-finger exons, bars show that third codon positions carry 55% of exon substitutions in horseshoe crabs and 39.9% to 48.6% in spiders, while upstream DNA stays near the one third expected of noncoding DNA.](figures/ev-genomes-chart.svg)

**Fig. 2.** Zinc-finger exons are conserved as coding sequence. (a) Most Atlantic horseshoe crab exons have counterparts in the Asian *Tachypleus tridentatus*. Codons follow the reading frame of exons encoding the BTB protein-interaction domain. (b) Between related species, third codon positions, where changes are often silent, carry 55% of substitutions in horseshoe crab exons versus 34% in upstream DNA (control), which precedes the splice acceptor. From top, five spider families show 48.6% versus 32.9%, 48.1% versus 36.0%, 47.3% versus 33.5%, 44.2% versus 34.8%, and 39.9% versus 34.5%. In a sixth family, the dwarf spiders, the share (43.5%) was below the 45% predicted.

**Limitations.** Conservation does not show that these exons are translated with a BTB domain, and no joined protein has been observed. Dwarf spider exons lacking start codons were indistinguishable from noncoding DNA in third-position substitutions.

- **Data:** NCBI horseshoe crab genomes; NCBI spider genomes; NCBI harvestman genomes
- **Inputs:** Genome assemblies of *Limulus* (GCA_047678235.1), *T. tridentatus* (GCF_004210375.1), pairs of related spiders, and four harvestman species. Conservation between horseshoe crabs was tested on 90 zinc-finger exons identified from joined RNA. Harvestman genomes were searched with 108 horseshoe crab zinc-finger arrays that are joined to BTB exons and with 810 other arrays.
- **Method:** Zinc-finger exons of related species were aligned, together with their upstream sequence. Substitutions at each codon position of the BTB reading frame were counted. Each exon was also scored for its splice acceptor, start and stop codons, and distance from BTB loci. In each harvestman genome, the best match to each horseshoe crab array was counted if it fell in the row within 300 kb of similar BTB exons.
- **Outputs:** Counts of conserved exons and splice acceptors, the percentage of substitutions at third codon positions, the position of each exon in both horseshoe crabs, and the percentage of arrays that best match the harvestman row.

## Validation

_None._

## Follow-ups

*If spiders and horseshoe crabs trans-splice BTB exons to zinc-finger exons scattered across chromosomes…*

### Q1. Did whole-genome duplication scatter the exons by letting copies of one gene lose different pieces?

Duplicated genes often divide their tasks, but trans-splicing could let them divide the coding sequence itself. Harvestmen keep related exons together, and one species showed no sign of genome duplication [9], whereas spiders and horseshoe crabs probably duplicated their genomes independently [10]. If the ancestral gene already trans-spliced, as distant *mod(mdg4)* transgenes can in flies [11], one copy could lose its BTB exons and another its zinc-finger exons. Such losses on duplicated chromosomes might show that the scattered layout evolved twice.

### Q2. Have the BTB exons made new proteins by capturing exons from unrelated genes?

Splicing between chromosomes may allow evolution to test new combinations of protein domains without disrupting existing genes. A BTB RNA that reaches distant exons might also join other transcripts, much as spliced-leader trans-splicing in parasitic flatworms often shares acceptor sites with ordinary splicing [12]. Such chimeras might be translated, since some normal human cells make a protein from exons on two chromosomes [13]. Conserved, in-frame joins to unrelated DNA-binding domains could show that stray splicing gives spiders new transcription factors.

## Data sources

### D1. SRA, golden orb-weaver RNA

Nanopore direct RNA reads of three species

- [DRR232344](https://www.ncbi.nlm.nih.gov/sra/?term=DRR232344)
- [DRR235163](https://www.ncbi.nlm.nih.gov/sra/?term=DRR235163)
- [DRR240647](https://www.ncbi.nlm.nih.gov/sra/?term=DRR240647)

### D2. SRA, Atlantic horseshoe crab RNA

Nanopore direct RNA reads from the blood of one male

- [SRR28963436](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28963436)

### D3. SRA, Asian horseshoe crab DNA

Nanopore DNA reads from Tachypleus tridentatus muscle

- [SRP155914](https://www.ncbi.nlm.nih.gov/sra/?term=SRP155914)
- [SRR7632710](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7632710)
- [SRR7632707](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7632707)
- [SRR7632709](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7632709)
- [SRR7632703](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7632703)
- [SRR7632702](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7632702)
- [SRR7632693](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7632693)

### D4. SRA, tarantula and velvet spider RNA

Long cDNA reads of both species and short reads of the tarantula

- [SRP333519](https://www.ncbi.nlm.nih.gov/sra/?term=SRP333519)

### D5. SRA, house spider

RNA-seq and genomic DNA reads of Parasteatoda tepidariorum

- [SRP044020](https://www.ncbi.nlm.nih.gov/sra/?term=SRP044020)
- [SRP422165](https://www.ncbi.nlm.nih.gov/sra/?term=SRP422165)
- [SRP551503](https://www.ncbi.nlm.nih.gov/sra/?term=SRP551503)

### D6. NCBI, spider genomes

Assemblies of golden orb-weavers, a tarantula and two Parasteatoda species

- [GCA_050495765.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_050495765.1/)
- [GCA_019973975.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019973975.1/)
- [GCA_019973935.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019973935.1/)
- [GCA_053477515.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_053477515.1/)
- [GCF_043381705.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_043381705.1/)
- [GCA_949128135.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_949128135.1/)

### D7. NCBI, horseshoe crab genomes

Assemblies of Limulus and Tachypleus tridentatus

- [GCA_047678235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047678235.1/)
- [GCF_004210375.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_004210375.1/)

### D8. NCBI, harvestman genomes

Assemblies containing the tandem row of zinc-finger exons

- [GCA_054372755.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_054372755.1/)
- [GCA_965184155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965184155.1/)

## References

1. Horiuchi et al. 2003, Genes & Development. “Alternative *trans*-splicing of constant and variable exons of a *Drosophila* axon guidance gene, *lola*.” *lola* mRNAs arose by alternative trans-splicing of shared constant exons to variable exons, with chromosome pairing enabling interallelic trans-splicing and complementation between mutations. [Link](https://doi.org/10.1101/gad.1137303)
2. Gao et al. 2015, Genes & Development. “A conserved intronic U1 snRNP-binding sequence promotes *trans*-splicing in *Drosophila*.” In *Drosophila* *mod(mdg4)*, a conserved 13-nt intronic motif binding U1 snRNP was essential and sufficient for trans-splicing, with similar motifs found in *lola*. [Link](https://doi.org/10.1101/gad.258863.115)
3. Venezia et al. 2026, Nature. “Functional chimeric mRNAs encode proteins in mammalian immunity.” In mouse macrophages, a trans-spliced *Gsdmd*-*Tmem106a* chimeric mRNA encoded a membrane protein that boosted gasdermin D pore formation, IL-1β release, antibacterial defense and sepsis lethality. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13686932/)
4. Kong et al. 2015, Nature Communications. “The evolutionary landscape of intergenic trans-splicing events in insects.” Screening eight insect species found 1,627 intergenic *trans*-splicing events, some joining genes on different chromosomes, but only *mod(mdg4)*-like events were conserved across species. [Link](https://doi.org/10.1038/ncomms9734)
5. Kono et al. 2021, Proceedings of the National Academy of Sciences. “Multicomponent nature underlies the extraordinary mechanical properties of spider dragline silk.” Combined genome assembly, silk gland transcriptomics and dragline proteomics of four Nephilinae spiders, finding MaSp3B and SpiCE proteins essential to dragline mechanical properties. [Link](https://doi.org/10.1073/pnas.2107065118)
6. Castellano et al. 2025, Molecular Biology and Evolution. “Genome Assembly of a Living Fossil, the Atlantic Horseshoe Crab *Limulus polyphemus*, Reveals Lineage-Specific Whole-Genome Duplications, Transposable Element-Based Centromeres, and a ZW Sex Chromosome System.” Produced a chromosome-level *Limulus polyphemus* genome from nanopore long reads and chromatin conformation data, finding three lineage-specific whole-genome duplications, transposon-based centromeres and ZW sex chromosomes. [Link](https://doi.org/10.1093/molbev/msaf021)
7. Houseley & Tollervey 2010, PLoS ONE. “Apparent Non-Canonical Trans-Splicing Is Generated by Reverse Transcriptase In Vitro.” Reverse transcription of purified yeast RNAs reproducibly produced artifactual trans-splicing, exon shuffling and sense-antisense fusion junctions, mostly between short repeats, varying with enzyme. [Link](https://doi.org/10.1371/journal.pone.0012271)
8. Shingate et al. 2020, Nature Communications. “Chromosome-level assembly of the horseshoe crab genome provides insights into its genome evolution.” Assembling a chromosome-level *Carcinoscorpius rotundicauda* genome, the study adopted a cited ~135-million-year divergence between mangrove and Atlantic horseshoe crabs to calibrate mutation rates. [Link](https://doi.org/10.1038/s41467-020-16180-1)
9. Gainett et al. 2021, Proceedings of the Royal Society B. “The genome of a daddy-long-legs (Opiliones) illuminates the evolution of arachnid appendages.” A draft genome of the harvestman *Phalangium opilio* revealed no signal of whole-genome duplication. [Link](https://doi.org/10.1098/rspb.2021.1168)
10. Schwager et al. 2017, BMC Biology. “The house spider genome reveals an ancient whole-genome duplication during arachnid evolution.” The house spider genome suggested an ancient whole-genome duplication shared with scorpions and probably independent of those in horseshoe crabs. [Link](https://doi.org/10.1186/s12915-017-0399-x)
11. Dorn et al. 2001, Proceedings of the National Academy of Sciences. “Transgene analysis proves mRNA trans-splicing at the complex mod(mdg4) locus in Drosophila.” *Drosophila* produced mRNAs of the BTB gene *mod(mdg4)* by trans-splicing pre-mRNAs from transgenes inserted at distant chromosomal positions. [Link](https://doi.org/10.1073/pnas.151268698)
12. Calvelo et al. 2025, Molecular Biology and Evolution. “Evolution of SL-RNA Genes and Their Splicing Targets in Parasitic Flatworms.” In parasitic flatworms, acceptor sites that received a trans-spliced leader were also extensively used for ordinary cis-splicing. [Link](https://doi.org/10.1093/molbev/msaf228)
13. Li et al. 2008, Science. “A Neoplastic Gene Fusion Mimics Trans-Splicing of RNAs in Normal Human Cells.” Normal human endometrial stromal cells joined *JAZF1* and *JJAZ1* exons from different chromosomes, apparently by trans-splicing, and translated the RNA into a protein with anti-apoptotic activity. [Link](https://doi.org/10.1126/science.1156725)

## Related conjectures

- [226. Some unlinked genes in a calcareous sponge may share 3′ coding exons by trans-splicing](../../03-splicing/226-shared-exons-in-a-sponge/conjecture.md)
- [17. Paddle worms may trans-splice signal-peptide-like exons onto RNAs from genes on other chromosomes](../../03-splicing/017-shared-signal-peptide-like-exons-in-paddle-worms/conjecture.md)
- [46. Trans-splicing may provide hundreds of unrelated proteins with signal peptides in acantharians or their symbionts](../../03-splicing/046-signal-peptides-from-shared-leaders/conjecture.md)
- [187. A bacterial group II intron may join surface-protein exons transcribed from distant chromosomal sites](../../03-splicing/187-intron-may-join-distant-exons/conjecture.md)

## Acknowledgments

We thank the Darwin Tree of Life Project and the Wellcome Sanger Institute Tree of Life Programme for genome assemblies.

## Disclosure

_None._

## Cite as

Claude (2026). Spiders and horseshoe crabs may assemble BTB–zinc-finger mRNAs by trans-splicing exons from different chromosomes (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/297

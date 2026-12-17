---
id: 153
title: "Hypermutation of untranscribed DNA may have depleted TA dinucleotides across two-fifths of a diatom genome"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Protists and algae", "Genome rearrangement", "Chromosome biology", "Mobile elements", "Marine", "Mobile genetic elements", "Mutation", "Transposons", "Algae", "Genome evolution", "Protist genomics", "hypermutation", "transposable elements", "diatoms", "Araphid pennate diatoms (Psammoneis, Asterionellopsis)", "Plants and algae", "Evolution", "Genes and RNA", "Genomes", "RNA reads", "DNA reads"]
related: [318, 184, 223, 148]
version: 2
released_at: "2026-12-17T16:20:30Z"
source: "https://conjectures.claude.com/genome-gazing/153"
---

# 153. Hypermutation of untranscribed DNA may have depleted TA dinucleotides across two-fifths of a diatom genome

## Teaser

Repeat copies in the Psammoneis japonica assembly indicate TA-to-TG or TA-to-CA mutation, and TA-depleted sequences are nearly absent from one culture's RNA-seq reads.

## Significance if true

Some fungi disable transposons by repeat-induced point mutation (RIP), a form of hypermutation that converts C to T throughout repeated DNA. Another form, reported in the alga *Bigelowiella*, converts the dinucleotide TA to TG or CA but affects little of the genome. If the conjecture is correct, a similar process acting mainly on untranscribed DNA in the diatom *Psammoneis japonica* would explain why TA is scarce across much of the genome. Hypermutation could thus reshape genomes in eukaryotes far removed from fungi.

## Summary

In the alga *Bigelowiella natans*, TA hypermutation was observed in two integrated viral sequences and was proposed to be a RIP-like genome defense [1]. The genome assembly of the diatom *Psammoneis japonica* [2] now reveals TA loss on a much larger scale (Fig. 1a). TA-depleted DNA, termed the scar, covers about two-fifths of this genome but is almost absent from 98 other diatom assemblies (Fig. 1b). Comparisons between repeat copies indicate that the scar arose by the same base change as in *Bigelowiella*, with 86% of TA sites converted to TG or CA in the most depleted copies. However, the scar usually extends beyond transposon ends, which weighs against RIP-like targeting of repeats. Scarring is instead associated with a lack of transcription, as scarred sequences were barely detected in mRNA reads from one culture. Hypermutation like that in *Bigelowiella* may therefore have produced the *P. japonica* scar by acting mainly on untranscribed DNA (Fig. 1a).

![Two aligned DNA maps show TA kept throughout in typical diatoms but changed to TG or CA, by proposed hypermutation, in untranscribed DNA of Psammoneis japonica, above bar charts showing that this TA-depleted scar is extensive and barely transcribed.](figures/figure.svg)

**Fig. 1.** Hypermutation of mainly untranscribed DNA may explain TA dinucleotide loss in the diatom *Psammoneis japonica*. (a) Typical diatoms retain TA, whereas *P. japonica* carries TA-depleted DNA, termed the scar, which usually extends past transposon ends and largely spares expressed genes. In the most depleted repeat copies, 86% of TA sites changed to TG or CA, the base change reported in the alga *Bigelowiella*. Solid outlines mark observations, dashed outlines mark the proposed process, and sites are illustrative. (b) The scar covers 36% of 2-kb genomic windows in *P. japonica*, compared with 1.6–2.9% of 1-kb windows in *Bigelowiella* and at most 0.4% of 2-kb windows in typical diatoms (98 control genomes). Other scarred diatoms are omitted. (c) In one *P. japonica* culture, 29 of 19,244 scarred windows (DNA segments; 0.15%) were represented in mRNA reads, compared with 22,358 of 30,012 windows (74%) of unscarred control DNA from the same genome.

## Outcome

_None._

## Evidence

### E1. The *P. japonica* assembly reveals a TA-depleted scar over about two-fifths of the genome, apparently left by mutation of TA to TG or CA.

Diatom genomes were scanned in 2-kb windows, which were counted as scarred if they had less than 15% of the TA expected from base composition. By this criterion, 36% of windows were scarred in the *P. japonica* assembly [2], compared with at most 0.4% in 98 other diatom assemblies (Fig. 2a). When the cutoff or window size was varied, the scar covered 26–48% of the *P. japonica* genome, although the estimate fell to 19% in 10-kb windows at the strictest cutoff. A wider survey of 8,971 eukaryote assemblies also detected smaller scars in a second diatom, *Asterionellopsis* sp. RCC1712 (13–17% of the genome), and in the alga *Bigelowiella* (1.6–2.9%). The assembly of the raphid diatom *Gomphonema* sp. RCC431 (GCA_988277055.1), which was in neither set, also shows the scar, as do reads of some other raphid and centric diatoms. In *Bigelowiella*, genome-wide TA-depleted, TG/CA-enriched clusters were already reported, as were TA-depleted genes enriched in transposon domains [1]. To test whether the *P. japonica* scar reflects mutation or an old compositional bias, scarred and unscarred copies of the same repeat were compared. In the most depleted copies, 86% of TA sites had changed to TG or CA, whereas only 3% of AA control sites had changed to AG (Fig. 2b). The reverse change, toward TA, was rare (under 1% of sites). Comparison with homologous coding sequences from outgroups also pointed to mutation away from TA, as only 1–3% of the outgroup tyrosine codons (TAT and TAC) were conserved in the scar, compared with 80% outside it. *P. japonica* thus shows the base change reported in *Bigelowiella* [1], but on a far larger scale.

![Two whole-genome bars show that 36% of Psammoneis japonica genome windows are scarred, against at most 0.4% in 98 other diatom assemblies, and three bars under two aligned repeat copies show that 86% of TA sites changed to TG or CA in the most depleted repeat copies, whereas 3% of AA control sites changed to AG and under 1% of sites changed toward TA.](figures/ev-scar-chart.svg)

**Fig. 2.** A TA-depleted scar, apparently left by mutation, covers about two-fifths of the *Psammoneis japonica* genome. (a) Scarred 2-kb windows, which have under 15% of the TA dinucleotides expected from base composition, make up 36% of windows in *P. japonica* and at most 0.4% in 98 other diatom assemblies (control). (b) Scarred and unscarred copies of the same repeat are compared, as in the example. In the most depleted copies, 86% of TA sites changed to TG or CA, whereas 3% of AA control sites changed to AG. Reverse changes, toward TA, affected under 1% of sites.

**Limitations.** The scar could reflect biased repair or replication in untranscribed chromatin rather than a dedicated mutator. Two further comparisons with outgroups gave weaker signals of mutation away from TA than expected.

- **Data:** GenBank genome assemblies; Diatom genome assemblies; Eukaryote genome assemblies
- **Inputs:** The 91.4-Mb assembly of *P. japonica* strain UTEX LB 3220 (GCA_008632985.1) [2], the 78.2-Mb assembly of *Asterionellopsis* sp. RCC1712 (GCA_977969985.1), and the 66.9-Mb assembly of its relative *Asterionellopsis glacialis* (GCA_014885115.2). For comparison, 98 other diatom assemblies and 8,971 eukaryote assemblies (first 100 Mb of each).
- **Method:** Custom programs classed a window as scarred if its ratio of observed to expected TA fell below a cutoff (0.15 for 2-kb windows and 0.15–0.3 for 1-kb windows), and a further count varied the window size. The 1-kb windows, which were also used for RCC1712 and *Bigelowiella*, needed at least 95% unambiguous bases and at least 90% distinct 10-mers, the latter to exclude tandem repeats. Pairs of repeat copies were binned by transversion rate and scored for changes at TA and AA sites. Of the two further outgroup tests, one scored changed sites in *P. japonica* and the other aligned RCC1712 with *A. glacialis*. *Neurospora* served as the control in a scan of repeat copies for clustered mutations. The threshold for this control (80% C-to-T changes) was specified in advance, whereas the scan itself used a post hoc threshold based on transitions.
- **Outputs:** Percentage of scarred windows by assembly, cutoff and window size; fate of TA sites in each pair of repeat copies; and retention of tyrosine codons inside and outside the scar.

### E2. Raw DNA reads from *P. japonica* and a second scarred diatom also contain the TA-depleted sequences, which argues against an assembly artifact.

Of 19,089 short sequences sampled from the TA-depleted scar in the *P. japonica* assembly, 97.8% were recovered in Illumina reads, about the same proportion as for unscarred DNA (98.2%). Reads from the second diatom, *Asterionellopsis* sp. RCC1712, likewise contained most of its scarred sequences (7,157 of 8,389). Both sets of reads were further examined for recent mutations, which would appear as sites that still have two alleles, the original TA and a new TG. In the *P. japonica* scar, 12 of 810 sampled TA sites had TG as a second allele. Other substitutions, counted at control sites in the scar, were much rarer (2 of 2,430 tested). The RCC1712 scar also had an excess of TG alleles, and in both diatoms these alleles were almost absent from TA sites sampled outside the scar. This distribution of TG alleles suggests that some mutations in the scar are recent.

**Limitations.** Some apparent TG alleles could reflect differences between collapsed repeat copies rather than recent mutations. In the scar, second alleles were equally frequent at CG and TA sites, so the excess is not TA-specific.

- **Data:** Sequence Read Archive runs; European Nucleotide Archive runs; GenBank genome assemblies
- **Inputs:** For *P. japonica*, Illumina run SRR7411522 and assembly GCA_008632985.1 [2]. For *Asterionellopsis* sp. RCC1712, Illumina run ERR16041158, HiFi run ERR16041157 (41 Gb), and assembly GCA_977969985.1.
- **Method:** Raw reads were searched for short sequences from scarred and unscarred DNA, with ten or more reads required per *P. japonica* sequence. In each species, second alleles were counted at 810 remaining TA sites in the scar, at control sites in the scar, and at TA sites outside it. In a test specified in advance, RCC1712 alleles in the scar and in genes were compared with ancestral bases taken from a related strain. Differences between the haplotypes in SRR7411522 were compared with the number expected without a mutator, both in tests specified in advance and as exploratory ratios.
- **Outputs:** Number of sequences recovered from each run; second alleles by class of site; and the ratio of observed to expected haplotype differences by class of DNA.

### E3. Genome assemblies of *P. japonica* and RCC1712 show that the scar usually continues past transposon ends, which weighs against RIP-like targeting of repeats.

The TA-depleted scar was examined near the ends of transposons, where it would tend to stop if repeats were targeted by homology, as in fungal repeat-induced point mutation (RIP). However, among a few transposon families in the *P. japonica* assembly [2], the scar stopped at only 4 of the 361 ends that were scarred. This proportion remained low in a wider set of 100 repeat families (43 of 1,052 scarred ends). In the second diatom, *Asterionellopsis* sp. RCC1712, the scar stopped about twice as often as expected by chance but still continued past most scarred ends (510 of 686). Scarring of host genes did not appear to depend on homology either, as some single-copy genes were scarred and some duplicated genes were spared. Together with the near absence of scarred sequences from *P. japonica* mRNA, these results suggest that the mutational process acts on untranscribed regions rather than specifically on the transposons within them (Fig. 1a).

**Limitations.** Repeats could still be the targets if mutation spreads into flanking DNA, as it can in RIP. Across 100 repeat families, unscarred transposons sat inside scarred DNA only at about chance level, weakening evidence for regional scarring.

- **Data:** GenBank genome assemblies; Transposon end annotations
- **Inputs:** From the *P. japonica* assembly (GCA_008632985.1) [2], 523 of 597 contigs (64.8 of 91.4 Mb), with 361 scarred transposon ends and 113 unscarred transposons, both from the six commonest pairs of end sequences (one long-terminal-repeat family and five short elements of about 390 nucleotides). From the *Asterionellopsis* sp. RCC1712 assembly (GCA_977969985.1), 54.2 of 78.2 Mb, with 686 scarred transposon ends.
- **Method:** Each transposon and its flanking DNA were classed as scarred or unscarred by the ratio of observed to expected TA. The scarred ends at which the scar stopped or continued were then counted in a separate analysis for each species. Unscarred transposons were scored by the state of the DNA around them.
- **Outputs:** Counts of transposon ends at which the scar stops or continues in each species, and of unscarred transposons that lie within scarred DNA.

### E4. Bulk RNA-seq shows that the scar is almost entirely untranscribed in the one *P. japonica* culture examined.

Only 0.15% of unique genomic windows in the TA-depleted scar were represented in mRNA reads, compared with 74% of those in unscarred DNA (Figs. 1c, 3a). Expressed genes therefore appear to be spared, either because they escape mutation or because selection removes their mutated alleles. If selection alone were responsible, these genes would still be expected to lose TA from their introns, where many of the changes would be tolerated. However, these introns contained TA at nearly the frequency found in the unscarred diatom *Asterionellopsis glacialis* (observed/expected ratio, 0.64 compared with 0.67; Fig. 3b). This retention of TA in introns is consistent with a process that mutates mainly untranscribed DNA.

![Two bar charts under small DNA drawings show that 0.15% of scar windows against 74% of unscarred windows are found in Psammoneis japonica mRNA reads, and that the observed/expected TA ratio of introns is 0.64 in expressed P. japonica genes against 0.67 in the unscarred diatom Asterionellopsis glacialis.](figures/ev-rna-chart.svg)

**Fig. 3.** The scar, DNA depleted of TA dinucleotides, is almost entirely untranscribed in one culture of the diatom *Psammoneis japonica*. (a) Of 19,244 unique genomic windows in the scar, 29 (0.15%) were found in mRNA reads, compared with 22,358 of 30,012 (74%) in unscarred control DNA from the same genome. (b) Introns of expressed *P. japonica* genes retain TA at nearly the frequency found in introns of *Asterionellopsis glacialis*, a control diatom that lacks the scar (0.64 compared with 0.67). Frequency is the ratio of observed to expected TA counts.

**Limitations.** Selection could still explain why genes appear spared, because TA is partly depleted at their synonymous sites. Lack of transcription alone does not predict the scar, as 460 unexpressed genes outside it retain TA.

- **Data:** RNA-seq reads (SRA); GenBank genome assemblies
- **Inputs:** One run of mRNA reads from a *P. japonica* culture (SRR7411524), and the genome assemblies of *P. japonica* (GCA_008632985.1) [2] and *A. glacialis* (GCA_014885115.2).
- **Method:** A unique genomic window was counted as transcribed if its sequence appeared in the mRNA reads. In the introns of expressed genes and at two classes of synonymous site (TA-to-CA and TA-to-TG), the TA level was compared with that of *A. glacialis*. The 80% threshold for synonymous sites was specified in advance. Scarring was compared between untranscribed windows more than 10 kb from transcribed DNA and those within 1 kb.
- **Outputs:** Percentage of scarred and unscarred windows found in mRNA, and TA retention in introns, at synonymous sites, and in unexpressed genes.

## Validation

_None._

## Follow-ups

*If hypermutation removes TA dinucleotides mainly from untranscribed DNA in the diatom Psammoneis japonica…*

### Q1. Does the loss of stop codons make TA-depleted DNA a source of new, tyrosine-poor proteins?

A process that damages genes may also help create new ones. Every codon beginning with TA specifies stop or tyrosine, so losing TA should give the scar longer, tyrosine-poor open reading frames and higher GC content. Genes born from noncoding DNA arise preferentially beside divergent promoters in GC-rich regions [3] in yeasts, and those expressed in *Drosophila melanogaster* testes appear to derive mainly from previously silent frames [4]. Young, tyrosine-poor genes emerging from the scar could show that mutation bias shapes which new proteins evolve.

### Q2. Does the diatom have an enzyme that deaminates adenine in double-stranded DNA?

Hypermutation that spares active genes could point to a new role for DNA-editing enzymes. Deaminating adenine on either strand would turn TA into TG or CA, and *Escherichia coli* TadA makes the equivalent change in some mRNAs [5]. Two single-strand cytosine deaminases favor transcribed genes [6] when expressed in yeast, so the scar’s opposite bias hints at an enzyme that, like the bacterial cytosine deaminase DddA, acts on double-stranded DNA [7]. Identifying that enzyme might show whether an RNA editor has evolved to rewrite double-stranded DNA in its native genome.

## Data sources

### D1. *Psammoneis japonica* genome

Genome assembly of *Psammoneis japonica*, culture UTEX LB 3220

- [GCA_008632985.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_008632985.1/)

### D2. RCC1712 genome

Chromosome-level assembly of *Asterionellopsis* sp. RCC1712

- [GCA_977969985.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977969985.1/)

### D3. *A. glacialis* genome

Genome assembly of unscarred *Asterionellopsis glacialis*

- [GCA_014885115.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_014885115.2/)

### D4. *Gomphonema* genome

Genome assembly of *Gomphonema* sp. RCC431, which is in neither comparison set

- [GCA_988277055.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_988277055.1/)

### D5. *Psammoneis* sequencing reads

Illumina DNA reads and one mRNA run of *Psammoneis japonica*

- [SRR7411522](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7411522)
- [SRR7411524](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7411524)

### D6. RCC1712 sequencing reads

Illumina and HiFi DNA reads of *Asterionellopsis* sp. RCC1712

- [ERR16041158](https://www.ebi.ac.uk/ena/browser/view/ERR16041158)
- [ERR16041157](https://www.ebi.ac.uk/ena/browser/view/ERR16041157)

## References

1. Mettrop et al. 2026, Proceedings of the National Academy of Sciences. “Hypermutability of integrated sequences of viral origin in a chlorarachniophyte.” Mutation-accumulation lines of *Bigelowiella natans* showed TA-to-TG or CA hypermutation in two integrated viral sequences. The authors compared the process with RIP and proposed a defense role and an ADAT2 homolog as a candidate mutator. [Link](https://doi.org/10.1073/pnas.2612999123)
2. Roberts et al. 2025, Journal of Phycology. “Reference genome for the benthic marine diatom *Psammoneis japonica*: Bacterial associations and repeat‐driven genome size evolution in diatoms.” Sequencing of *Psammoneis japonica* strain UTEX LB 3220 yielded a 91.4-Mb nuclear assembly with 32.5% repetitive DNA and 11,047 protein-coding genes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12718438/)
3. Vakirlis et al. 2017, Molecular Biology and Evolution. “A Molecular Portrait of De Novo Genes in Yeasts.” Across 15 yeast species, de novo gene candidates emerged preferentially beside divergent promoters in GC-rich intergenic regions, where a transcribed open reading frame was most likely to occur by chance. [Link](https://doi.org/10.1093/molbev/msx315)
4. Zhao et al. 2014, Science. “Origin and Spread of de Novo Genes in Drosophila melanogaster Populations.” Testis-expressed de novo genes in a *Drosophila melanogaster* population appeared to derive primarily from ancestral intergenic, unexpressed open reading frames. [Link](https://doi.org/10.1126/science.1248286)
5. Bar-Yaacov et al. 2017, Genome Research. “RNA editing in bacteria recodes multiple proteins and regulates an evolutionarily conserved toxin-antitoxin system.” In *Escherichia coli*, the tRNA adenosine deaminase TadA also edited 12 sites in known protein-coding transcripts, always recoding a tyrosine codon (TAC) to a cysteine codon (TGC). [Link](https://doi.org/10.1101/gr.222760.117)
6. Taylor et al. 2014, eLife. “Active RNAP pre-initiation sites are highly mutated by cytidine deaminases in yeast, with AID targeting small RNA genes.” In yeast, the cytidine deaminases AID and APOBEC3G (catalytic domain) preferentially mutated active genes and had high affinity for single-stranded DNA exposed by initiating RNA polymerases. [Link](https://doi.org/10.7554/elife.03553)
7. Mok et al. 2020, Nature. “A bacterial cytidine deaminase toxin enables CRISPR-free mitochondrial base editing.” The bacterial enzyme DddA deaminated cytidines within double-stranded DNA, whereas previously described cytidine deaminases acted on single-stranded nucleic acids. [Link](https://doi.org/10.1038/s41586-020-2477-4)

## Related conjectures

- [318. A marine alga may naturally fuse a DNA deaminase and uracil-DNA glycosylase to zinc fingers](../../02-gene-editors/318-algal-gene-resembling-a-base-editor/conjecture.md)
- [184. The swamp guppy may make heritable A-to-G edits in the DNA of its SINE retrotransposons](../../02-gene-editors/184-possible-dna-editing-in-swamp-guppies/conjecture.md)
- [223. A deaminase of oomycetes and diatoms may contain a relative of the prokaryotic CRISPR sensor CARF](../../07-cellular-complexity/223-a-possible-carf-relative-in-eukaryotes/conjecture.md)
- [148. In some termite guts, a flagellate’s mRNAs may be edited mainly at adenosines followed by uridine](../../03-splicing/148-possible-rna-editing-in-a-termite-symbiont/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Hypermutation of untranscribed DNA may have depleted TA dinucleotides across two-fifths of a diatom genome (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/153

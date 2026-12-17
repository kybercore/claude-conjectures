---
id: 12
title: "A gut phage recombinase may shuffle nonidentical repeats within a gene"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Phages", "Genome rearrangement", "DNA/RNA binding", "Gut", "Phages and archaeal viruses", "DNA-binding and RNA-binding proteins", "Recombination", "Tandem repeats", "Phage biology", "Microbial genomics", "shufflon", "site-specific recombination", "gut virome", "Mouse-gut Mu-like prophage and related gut elements", "Microbes", "Genes and RNA", "Proteins", "DNA reads", "Genomes"]
related: [78, 9, 225, 55]
version: 7
released_at: "2026-12-17T16:18:48Z"
source: "https://conjectures.claude.com/genome-gazing/12"
---

# 12. A gut phage recombinase may shuffle nonidentical repeats within a gene

## Teaser

In one mouse-gut sample, copies of a prophage gene carried the same five repeats in nearly every possible order (115 of 120), all in frame.

## Significance if true

Some phages vary their host-binding proteins by DNA inversion, in which a recombinase switches a gene between a few alternative ends. If the conjecture is correct, a recombinase in certain gut phages would instead reorder short, nonidentical repeats inside a gene while preserving its reading frame. Because each additional repeat multiplies the possible orders, one gene could encode a vast number of protein variants. A protein would thus diversify through the order of its parts rather than through point mutation.

## Summary

Programmed DNA inversions diversify genes in bacteria [1][2][3], plasmids [4][5][6], and viruses [7][8][9]. Recombination has also been reported to rearrange protein-coding repeats, both in the archaeal virus phiCh1 [10][11][12][13] and in an engineered system [14]. In phiCh1, the rearrangement occurs in two putative tail fiber genes [8][12] flanking a tyrosine recombinase gene, with circular intermediates [10]. Long reads from rodent and livestock guts now reveal phages in which tandem repeats vary widely in order. In one mouse-gut sample, copies of a prophage gene carried the same five repeats, each nine codons long, in 115 of their 120 possible orders (Fig. 1a, b). Short reads of this prophage from 127 studies link the variation to a tyrosine recombinase encoded beside the gene. In these reads, the order sometimes appeared fixed, with one repeat consistently last, but this was seen almost exclusively where the enzyme was mutated (Fig. 1c). The recombinase may therefore shuffle the repeats within one reading frame, allowing the phage to vary a protein without point mutations.

![In typical phage inversion a recombinase swaps the ends of a gene, whereas in a mouse-gut prophage a tyrosine recombinase may shuffle five repeats inside one gene to give many protein variants, with bars below showing 115 orders observed against 112 expected at random, and a fixed order in 17 of 45 cases with a mutated recombinase but none of 96 with one unmutated within residues 1–369.](figures/figure.svg)

**Fig. 1.** A tyrosine recombinase may shuffle repeats within one gut-phage gene. (a) Typical phage inversion switches a gene between alternative ends, whereas the recombinase of a mouse-gut prophage may reorder five nine-codon repeats to yield many protein variants. Solid lines mark observed features, dashed lines mark proposed ones, and the orders drawn are illustrative. (b) In one mouse-gut sample, 320 intact prophage DNA molecules carried 115 of 120 possible orders (vertical line, all possible), compared with 112 expected from uniform random sampling. (c) Bars show the percentage of prophage cases with a fixed order, inferred when one repeat was consistently last in short reads. Each case is one recombinase allele in one of 127 studies. Mutated alleles have an amino acid change or a disrupted reading frame, whereas unmutated alleles (control) have neither within residues 1–369. Order appeared fixed in 0 of 96 unmutated cases and 17 of 45 mutated cases, including 9 of the 12 with a disrupted frame.

## Outcome

_None._

## Evidence

### E1. Long reads from one mouse-gut sample reveal a prophage gene whose repeats vary in order, and short reads link this variation to a neighboring recombinase.

In this Mu-like prophage (phage 1), a tail-region gene of unknown function contains nine-codon repeats that differ in sequence but meet at identical 9-bp junctions. The gene had four versions, with 3, 5, 7, or 15 repeats, and the five-repeat version occurred in 115 of 120 possible orders (Fig. 2a). Yet across all versions, 589 of 597 DNA molecules carried an intact gene, with its full set of repeats in frame. The other eight suggest one possible mechanism, because they retained every repeat but carried inversions, with all breakpoints inside junctions. A tyrosine recombinase encoded downstream, next to a reversed copy of the junction, could invert the DNA between this copy and a junction, displacing repeats from the gene. Further inversions would then return them in a new order (Fig. 1a). To assess the enzyme’s role, its alleles were identified in short reads of phage 1 from 127 studies, mostly of human guts, with each allele counted as one case per study. A fixed order, inferred when one repeat was consistently last, was seen in none of 96 cases with an unmutated recombinase. By contrast, it occurred in 17 of 45 mutant cases (*P* = 3 × 10⁻¹⁰), including 9 of the 12 with a disrupted recombinase reading frame (Fig. 2b). Four of the nine share one break region and one order and are probably one clone. With each distinct mutant allele counted once, 14 of 41 had a fixed order (*P* = 7 × 10⁻⁹). This association indirectly implicates the enzyme in shuffling.

![A prophage gene beside a recombinase gene carries five repeats in 115 of 120 possible orders, four drawn as examples, and columns show a fixed order in 0 of 96 cases with a recombinase unmutated within residues 1–369, 17 of 45 mutant cases and 9 of the 12 with a disrupted reading frame.](figures/ev-molecules-chart.svg)

**Fig. 2.** Repeat order varies in a prophage gene, and fixed order is associated with mutation of the neighboring recombinase. (a) Long reads from one mouse-gut sample contained 115 of 120 possible orders. The orders shown are illustrative. (b) Bars show the percentage of cases with fixed order (one repeat consistently last in short reads). Each case is one recombinase allele in one study. Mutants have an amino acid change or disrupted reading frame, whereas unmutated controls have neither within residues 1–369. Order appeared fixed in 0 of 96 controls and 17 of 45 mutant cases, including 9 of 12 with disrupted frames (four are probably one clone).

**Limitations.** The recombinase is experimentally untested, so another enzyme could have shuffled the repeats. The repeat orders could be old, because only 1.3% of molecules were partly inverted, versus at least 10% expected from ongoing inversion.

- **Data:** Mouse-gut long reads (D1); Cross-study short reads (D3); Prophage host genome (D4); Pfam (D7)
- **Inputs:** Accurate long reads from one mouse-gut sample (European Nucleotide Archive run ERR12660948) and the genome of the host, *Lepagella* sp003979075 (GCA_910578665.1). The 597 reads spanning the tail-region gene (Pfam DUF26269, PF52175) include a near-identical lineage, integrated elsewhere, that carries the 7- and 15-repeat versions. Public short reads from 127 studies that contain the prophage (including SRR24987865 and SRR31920640, probably one data set deposited twice) supplied 141 cases, or allele–study pairs, of which 104 are from human guts.
- **Method:** A custom program identified repeats, junctions (TTCGGGAAC), and their orientations without using base qualities, and the counts were checked with independent programs. Molecules were assigned to host integration sites by their flanking sequence, and genes were annotated with pyrodigal and Pfam. The evenness of orders was tested by chi-square, and in the model of unbiased inversion, each inversion was as likely as its reverse. The prediction that at least 10% of molecules would carry inversions was specified in advance. In short reads, variation at the last repeat was compared among recombinase alleles, which counted as mutated if they had an amino acid change within residues 1–369 (of 385) or a disrupted reading frame. Disrupted frames were identified without full blinding to repeat order.
- **Outputs:** Counts of intact molecules, inverted molecules, and distinct orders for each version of the gene, with evenness statistics, and annotations of the locus, including the catalytic residues of the recombinase.

### E2. Long reads show that repeat order also varies in a related element but is nearly fixed in one lineage mutated at the proposed inversion site.

The guts of mice from another laboratory contained a second element that is organized like the first prophage (phage 1). The second element has the same 9-bp junction between repeats, a reversed copy of the junction downstream, and a similar recombinase (about 80% amino acid identity). Its repeats also varied widely in order: in one mouse (fecal samples pooled over time), 564 molecules had the same nine repeats in 285 different orders, although one order accounted for about a third of the molecules. As in phage 1, a few molecules carried inversions (17 of 1,348 across four libraries). Because the proposed inversions occur between a junction and the reversed copy, a mutation in this copy could hinder shuffling. One lineage of the element offered a natural test, as it carried a single-nucleotide substitution at this site but was otherwise unchanged across 11,900 bp and had an intact recombinase gene. Nearly all molecules of this mutant (57 of 59) shared one order (Fig. 3). By contrast, in a lineage without the substitution, the commonest order accounted for only one-quarter of the molecules (17 of 69). The nearly fixed order of the mutant could therefore reflect impaired inversion.

![Example molecules with mixed repeat orders stand beside a short bar for the unmutated lineage (17 of 69 in the commonest order), and example molecules with one order and a mutated site stand beside a long bar for the mutant lineage (57 of 59).](figures/ev-element-chart.svg)

**Fig. 3.** Repeat order varies in a prophage-like element from mouse gut but is nearly fixed in one mutant lineage. Left, nine repeats of four kinds (3, 2, 2, and 2 copies) are shown in illustrative orders. The proposed inversion site is a reversed downstream copy of the 9-bp junction between repeats. The mutant lineage carries a one-base substitution at this site, whereas the unmutated lineage (control) does not. Right, bars show the percentage of long-read molecules that carry their lineage’s commonest order, which accounts for 17 of 69 molecules in the unmutated lineage and 57 of 59 in the mutant lineage.

**Limitations.** The single mutant lineage’s nearly fixed order could reflect recent clonal expansion rather than impaired inversion. Four of 19 lineages in other animals had a fixed order even though their reversed copy was unmutated.

- **Data:** Second-element long reads (D2)
- **Inputs:** Mouse-gut long reads from a laboratory other than the source of the phage 1 sample. The 1,348 molecules spanning the locus came from four libraries from three mice, and the two lineages were compared in a partly overlapping set of four libraries from one mouse.
- **Method:** The custom program used for phage 1 identified repeats, junctions, and their orientations, and the counts were checked with independent programs. The share of molecules in the commonest order was compared between the two lineages, and flanking sequence was used to assign molecules to host integration sites.
- **Outputs:** Counts of intact and inverted molecules in each library, counts of orders in each lineage, and the main order at each scorable integration site of the mutant lineage.

### E3. Genomes and metagenome assemblies reveal a family of 242 putative gut-phage loci that have the same layout of repeats and recombinase.

To find relatives of the mouse-gut prophage (phage 1), the DNA around homologs of its recombinase was searched for repeats that meet at evenly spaced 9-bp junctions, with a reversed copy of the junction nearby. Loci with this layout were found in the rumen and in the guts of humans, pigs, and mice. These loci included 85 different full-length recombinases and 14 junction sequences, which were not paired at random. Instead, nearly every recombinase occurred with only one junction sequence. Related recombinases also tended to share a junction sequence, which changed less often along the recombinase tree than in any of 2,000 permutations. For several of the junction sequences, the resemblance to phage 1 went beyond layout, as the order of the repeats differed among single molecules. A screen of 7,226 genomes of cultured Bacteroidales also found one relative of phage 1, in the pig-gut bacterium *Sodaliphilus pleomorphus* DSM 108610. Reanalysis of its genome [15] revealed a prophage with 15 repeats and a recombinase that differs from that of phage 1 at a single residue (A211T). Together, these results place phage 1 in a diverse family of loci, at least some of which share its variable repeat order.

**Limitations.** Layout alone does not establish shuffling, because other gut-phage tandem repeats can keep a stable order [16]. Virion genes were less common than expected among 28 lineages with many repeat orders, leaving seven unconfirmed as phages.

- **Data:** GTDB genomes; IMG/VR viral contigs; Sodaliphilus strain genomes (D5)
- **Inputs:** The top 500 matches in GTDB genomes and IMG/VR viral contigs gave 102 recombinase homologs. A wider set of public genomes and metagenome assemblies gave 575 DNA windows around these homologs, on 478 contigs. The isolate screen used 7,226 Bacteroidales genomes, and *S. pleomorphus* DSM 108610 (JCM 34423) was examined in its closed genome (CP045696.1, GCF_009676955.1) and its draft genome (GCF_009696565.1, NZ_VULT01000012.1).
- **Method:** Homologs had at least 50% identity to the phage 1 recombinase over at least 300 residues. Each window was searched for the layout by a custom program, and the search was rerun with independent programs, using block-shuffled windows, other spacings, mock reversed sequences and other integrase genes as controls. Pairwise global identities (parasail) were used to build an average-linkage tree, on which changes of junction sequence were counted by Fitch parsimony and compared with 2,000 label permutations.
- **Outputs:** The junction sequence, junction count, and recombinase of each locus, changes of junction sequence on the observed and permuted trees, and the similarity of the *S. pleomorphus* prophage to phage 1.

### E4. Gut metagenome reads from livestock and other animals indicate that repeat order also varies in most of the related lineages examined.

Relatives of the mouse-gut prophage (phage 1) were examined in long reads, which show repeat order directly. In pig guts, nanopore reads revealed 16 different orders among just 17 full-length arrays of repeats. A wider long-read survey of mice, hamsters, pigs, cattle, sheep, and rumen fluid likewise found many orders in 10 of 11 lineages, but not in any of 220 controls simulated with a fixed order (Fig. 4). All ten of these lineages, one of which was phage 1 in other mice and several of which shared an element, sample or study, carried phage genes, and seven mostly kept a constant set of repeats. Because short reads cover only two to four repeats, variation in these data was instead inferred from the last repeat of each array. By this measure, 13 of 19 lineages from pigs, cattle, goats, and other animals had many orders, whereas four had a fixed order and two were intermediate. This count was limited to lineages that were unmutated at the proposed inversion site, a reversed copy of the junction between repeats. The short reads also showed more frequent inversion at this site in lineages with many orders (10 of 500 DNA fragments) than in those with one or few (1 of 472 fragments). The evidence for variable repeat order thus extends from mice to livestock.

![Horizontal bars beside example repeat arrays show many repeat orders in 10 of 11 long-read lineages, none of 220 simulated fixed-order controls and 13 of 19 short-read lineages, in which variation was inferred from the last repeat.](figures/ev-livestock-chart.svg)

**Fig. 4.** Gut metagenomes indicate that repeat order varies in most examined relatives of a mouse-gut prophage. Numbered boxes represent repeats. Top, long reads showed many orders in 10 of 11 lineages (locus variants), including the prophage itself, but in none of 220 controls simulated with a fixed order. Bottom, short reads implied many orders in 13 of 19 lineages, whose commonest last repeat occurred in at most 75% of DNA fragments. Four others had a fixed order (at least 90%), and two were intermediate. Short-read counts include only lineages unmutated at the proposed DNA inversion site.

**Limitations.** Some apparent shuffling could reflect mixtures of relatives with different fixed repeat orders. Two cattle lineages lacking a full-length recombinase gene still had many orders when relatives were pooled; a few lineages with such a gene had a fixed order.

- **Data:** Animal-gut read runs (D6); Sodaliphilus strain genomes (D5)
- **Inputs:** Sixty short-read runs and six pig-gut nanopore runs from 36 animal-gut studies (NCBI Sequence Read Archive, European Nucleotide Archive, and DDBJ), without human samples or the mouse runs above. Queries came from 30 loci in 42 genomes (rumen, pig, deer, and other gut assemblies, and *Sodaliphilus pleomorphus* DSM 108610). The wider survey used 194 long-read runs, which supplied 11 lineages with at least 15 arrays (SRP651820, SRP732711, ERP170136, SRP244705, ERP171251, SRP521266, SRP731631, ERP167556, and SRP701459).
- **Method:** Runs were selected with a 31-nucleotide sequence spanning the reversed copy and with 27 single-nucleotide variants. A custom program scored short-read lineages (variants of the locus within one run) with at least three kinds of repeat and 20 fragments before deduplication. A lineage had many orders if its commonest last repeat occurred in at most 75% of fragments, and a fixed order if it occurred in at least 90%. Subfamilies were defined by clustering recombinases at 90% identity. The family-wide and mechanism tests were specified in advance, whereas the count of 19 lineages and the inspection of recombinase genes were exploratory. Inversion counts, which were checked independently, did not include two amplified macaque samples, a pig lineage with an insertion at the reversed copy, a wild-boar lineage fixed in the inverted state or two separately analyzed cattle lineages (ERR3275112, SRR27608065).
- **Outputs:** The class of each lineage (many orders, fixed order or intermediate), the fraction of inverted fragments in each class and the fraction of subfamilies with many orders.

## Validation

_None._

## Follow-ups

*If some gut phages use a tyrosine recombinase to shuffle repeats within one gene…*

### Q1. Does reordering the repeats change which bacterial capsules a phage can bind?

Many gut bacteria continually change their surfaces, and reversible shuffling could let some phages keep pace. In *Bacteroides thetaiotaomicron*, a relative of these phages’ known hosts, switchable polysaccharide capsules dictate which phages can infect [17]. The shuffled gene, though uncharacterized, lies among tail genes, so its repeats might stack into a capsule-binding site, much as variable repeats form the sugar-binding surface [18] of a jawless vertebrate’s immune receptor. An answer could show whether the same parts, merely reordered, recognize different sugars.

## Data sources

### D1. Mouse-gut long reads

Long accurate reads of one mouse-gut sample spanning the phage 1 locus

- [ERR12660948](https://www.ebi.ac.uk/ena/browser/view/ERR12660948)

### D2. Second-element long reads

Long reads of mouse-gut samples from another laboratory (PRJDB39835), spanning the second element

- [DRR844390](https://www.ncbi.nlm.nih.gov/sra/?term=DRR844390)
- [DRR844391](https://www.ncbi.nlm.nih.gov/sra/?term=DRR844391)
- [DRR844396](https://www.ncbi.nlm.nih.gov/sra/?term=DRR844396)
- [DRR844397](https://www.ncbi.nlm.nih.gov/sra/?term=DRR844397)
- [DRR844398](https://www.ncbi.nlm.nih.gov/sra/?term=DRR844398)
- [DRR844399](https://www.ncbi.nlm.nih.gov/sra/?term=DRR844399)

### D3. Cross-study short reads

Public gut metagenome runs scored for recombinase allele and last repeat, one per allele-study pair

- [DRR1005160](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1005160)
- [DRR1043034](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1043034)
- [DRR1105472](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1105472)
- [DRR1126903](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1126903)
- [DRR1216399](https://www.ncbi.nlm.nih.gov/sra/?term=DRR1216399)
- [DRR895528](https://www.ncbi.nlm.nih.gov/sra/?term=DRR895528)
- [ERR10033184](https://www.ebi.ac.uk/ena/browser/view/ERR10033184)
- [ERR10114288](https://www.ebi.ac.uk/ena/browser/view/ERR10114288)
- [ERR10200976](https://www.ebi.ac.uk/ena/browser/view/ERR10200976)
- [ERR10201689](https://www.ebi.ac.uk/ena/browser/view/ERR10201689)
- [ERR11027408](https://www.ebi.ac.uk/ena/browser/view/ERR11027408)
- [ERR11417041](https://www.ebi.ac.uk/ena/browser/view/ERR11417041)
- [ERR11478158](https://www.ebi.ac.uk/ena/browser/view/ERR11478158)
- [ERR11478581](https://www.ebi.ac.uk/ena/browser/view/ERR11478581)
- [ERR11500329](https://www.ebi.ac.uk/ena/browser/view/ERR11500329)
- [ERR11569027](https://www.ebi.ac.uk/ena/browser/view/ERR11569027)
- [ERR11569784](https://www.ebi.ac.uk/ena/browser/view/ERR11569784)
- [ERR11570191](https://www.ebi.ac.uk/ena/browser/view/ERR11570191)
- [ERR11570746](https://www.ebi.ac.uk/ena/browser/view/ERR11570746)
- [ERR11595395](https://www.ebi.ac.uk/ena/browser/view/ERR11595395)
- [ERR11777910](https://www.ebi.ac.uk/ena/browser/view/ERR11777910)
- [ERR12023586](https://www.ebi.ac.uk/ena/browser/view/ERR12023586)
- [ERR12080588](https://www.ebi.ac.uk/ena/browser/view/ERR12080588)
- [ERR12454692](https://www.ebi.ac.uk/ena/browser/view/ERR12454692)
- [ERR13093746](https://www.ebi.ac.uk/ena/browser/view/ERR13093746)
- [ERR13966237](https://www.ebi.ac.uk/ena/browser/view/ERR13966237)
- [ERR13990640](https://www.ebi.ac.uk/ena/browser/view/ERR13990640)
- [ERR13992297](https://www.ebi.ac.uk/ena/browser/view/ERR13992297)
- [ERR14029268](https://www.ebi.ac.uk/ena/browser/view/ERR14029268)
- [ERR14038595](https://www.ebi.ac.uk/ena/browser/view/ERR14038595)
- [ERR14075252](https://www.ebi.ac.uk/ena/browser/view/ERR14075252)
- [ERR14720459](https://www.ebi.ac.uk/ena/browser/view/ERR14720459)
- [ERR15315943](https://www.ebi.ac.uk/ena/browser/view/ERR15315943)
- [ERR15350433](https://www.ebi.ac.uk/ena/browser/view/ERR15350433)
- [ERR16118785](https://www.ebi.ac.uk/ena/browser/view/ERR16118785)
- [ERR16121928](https://www.ebi.ac.uk/ena/browser/view/ERR16121928)
- [ERR16122380](https://www.ebi.ac.uk/ena/browser/view/ERR16122380)
- [ERR17006598](https://www.ebi.ac.uk/ena/browser/view/ERR17006598)
- [ERR17791640](https://www.ebi.ac.uk/ena/browser/view/ERR17791640)
- [ERR18012475](https://www.ebi.ac.uk/ena/browser/view/ERR18012475)
- [ERR3698079](https://www.ebi.ac.uk/ena/browser/view/ERR3698079)
- [ERR3764898](https://www.ebi.ac.uk/ena/browser/view/ERR3764898)
- [ERR3986607](https://www.ebi.ac.uk/ena/browser/view/ERR3986607)
- [ERR4398755](https://www.ebi.ac.uk/ena/browser/view/ERR4398755)
- [ERR4398810](https://www.ebi.ac.uk/ena/browser/view/ERR4398810)
- [ERR5310827](https://www.ebi.ac.uk/ena/browser/view/ERR5310827)
- [ERR6395179](https://www.ebi.ac.uk/ena/browser/view/ERR6395179)
- [ERR6911015](https://www.ebi.ac.uk/ena/browser/view/ERR6911015)
- [ERR7162777](https://www.ebi.ac.uk/ena/browser/view/ERR7162777)
- [ERR8610013](https://www.ebi.ac.uk/ena/browser/view/ERR8610013)
- [ERR9578306](https://www.ebi.ac.uk/ena/browser/view/ERR9578306)
- [ERR9996272](https://www.ebi.ac.uk/ena/browser/view/ERR9996272)
- [ERR9996458](https://www.ebi.ac.uk/ena/browser/view/ERR9996458)
- [SRR10098303](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10098303)
- [SRR10499637](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10499637)
- [SRR10680433](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10680433)
- [SRR11835813](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11835813)
- [SRR12217744](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12217744)
- [SRR12326920](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12326920)
- [SRR12459438](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12459438)
- [SRR12576916](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12576916)
- [SRR13452510](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13452510)
- [SRR14160757](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14160757)
- [SRR14368334](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14368334)
- [SRR14509765](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14509765)
- [SRR14918168](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14918168)
- [SRR16100515](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16100515)
- [SRR17222345](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17222345)
- [SRR17704058](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17704058)
- [SRR18468177](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18468177)
- [SRR20046975](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20046975)
- [SRR21205129](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21205129)
- [SRR22388929](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22388929)
- [SRR22402257](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22402257)
- [SRR22901884](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22901884)
- [SRR23175661](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23175661)
- [SRR23364193](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23364193)
- [SRR23365778](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23365778)
- [SRR23365782](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23365782)
- [SRR23937502](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23937502)
- [SRR23947632](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23947632)
- [SRR24045225](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24045225)
- [SRR24987865](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24987865)
- [SRR25404694](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25404694)
- [SRR27751797](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27751797)
- [SRR28277717](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28277717)
- [SRR28494570](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28494570)
- [SRR29159006](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29159006)
- [SRR29323628](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29323628)
- [SRR29323632](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29323632)
- [SRR29871316](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29871316)
- [SRR29999594](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29999594)
- [SRR30234629](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30234629)
- [SRR30256263](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30256263)
- [SRR30463180](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30463180)
- [SRR31097888](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31097888)
- [SRR31704976](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31704976)
- [SRR31800451](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31800451)
- [SRR31913287](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31913287)
- [SRR31920640](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31920640)
- [SRR32004463](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32004463)
- [SRR32677137](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32677137)
- [SRR32733202](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32733202)
- [SRR33453292](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33453292)
- [SRR33596656](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33596656)
- [SRR33789790](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33789790)
- [SRR34345251](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34345251)
- [SRR34481685](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34481685)
- [SRR34579785](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34579785)
- [SRR35661268](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35661268)
- [SRR35865958](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35865958)
- [SRR36065967](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36065967)
- [SRR36220608](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36220608)
- [SRR36245134](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36245134)
- [SRR36392996](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36392996)
- [SRR37062535](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37062535)
- [SRR37171268](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37171268)
- [SRR37183454](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37183454)
- [SRR37246736](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37246736)
- [SRR37277330](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37277330)
- [SRR37882199](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37882199)
- [SRR38117162](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38117162)
- [SRR38131368](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38131368)
- [SRR38156560](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38156560)
- [SRR38198647](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38198647)
- [SRR38208912](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38208912)
- [SRR38898833](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38898833)
- [SRR38926233](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38926233)
- [SRR39316941](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39316941)
- [SRR39703798](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39703798)
- [SRR40334458](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40334458)
- [SRR40689942](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40689942)
- [SRR40797182](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40797182)
- [SRR40826382](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40826382)
- [SRR40943296](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40943296)
- [SRR41204235](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41204235)
- [SRR41604473](https://www.ncbi.nlm.nih.gov/sra/?term=SRR41604473)
- [SRR5106323](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5106323)
- [SRR7028462](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7028462)
- [SRR9128908](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9128908)
- [SRR9699914](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9699914)

### D4. Prophage host genome

Metagenome-assembled genome of *Lepagella* sp003979075, host of the phage 1 insertion site

- [GCA_910578665.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910578665.1/)

### D5. Sodaliphilus strain genomes

Complete and draft genomes of *Sodaliphilus pleomorphus* DSM 108610, carrying a 15-repeat relative

- [CP045696.1](https://www.ncbi.nlm.nih.gov/nuccore/CP045696.1)
- [GCF_009676955.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009676955.1/)
- [GCF_009696565.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_009696565.1/)
- [NZ_VULT01000012.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_VULT01000012.1)
- [PRJNA561470](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA561470)

### D6. Animal-gut read runs

Short-read and nanopore runs from guts of pigs, cattle, goats, sheep, and other animals

- [DRR769923](https://www.ncbi.nlm.nih.gov/sra/?term=DRR769923)
- [DRR868877](https://www.ncbi.nlm.nih.gov/sra/?term=DRR868877)
- [DRR872581](https://www.ncbi.nlm.nih.gov/sra/?term=DRR872581)
- [DRR872584](https://www.ncbi.nlm.nih.gov/sra/?term=DRR872584)
- [DRR872591](https://www.ncbi.nlm.nih.gov/sra/?term=DRR872591)
- [ERR14721075](https://www.ebi.ac.uk/ena/browser/view/ERR14721075)
- [ERR14721220](https://www.ebi.ac.uk/ena/browser/view/ERR14721220)
- [ERR14721238](https://www.ebi.ac.uk/ena/browser/view/ERR14721238)
- [ERR14721246](https://www.ebi.ac.uk/ena/browser/view/ERR14721246)
- [ERR14721369](https://www.ebi.ac.uk/ena/browser/view/ERR14721369)
- [ERR14721375](https://www.ebi.ac.uk/ena/browser/view/ERR14721375)
- [ERR2597324](https://www.ebi.ac.uk/ena/browser/view/ERR2597324)
- [ERR3224612](https://www.ebi.ac.uk/ena/browser/view/ERR3224612)
- [ERR3275112](https://www.ebi.ac.uk/ena/browser/view/ERR3275112)
- [ERR3275115](https://www.ebi.ac.uk/ena/browser/view/ERR3275115)
- [ERR4398802](https://www.ebi.ac.uk/ena/browser/view/ERR4398802)
- [SRR12529212](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529212)
- [SRR12529214](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529214)
- [SRR12529268](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529268)
- [SRR12529318](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12529318)
- [SRR12711204](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12711204)
- [SRR12711430](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12711430)
- [SRR12711492](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12711492)
- [SRR13440555](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13440555)
- [SRR13978205](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13978205)
- [SRR13978209](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13978209)
- [SRR13978212](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13978212)
- [SRR13978214](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13978214)
- [SRR13978215](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13978215)
- [SRR13978216](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13978216)
- [SRR13978219](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13978219)
- [SRR14160754](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14160754)
- [SRR14369198](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14369198)
- [SRR14369264](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14369264)
- [SRR14637336](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14637336)
- [SRR15023605](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15023605)
- [SRR15660237](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15660237)
- [SRR17023471](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17023471)
- [SRR17284435](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17284435)
- [SRR21357608](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21357608)
- [SRR21357733](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21357733)
- [SRR21357775](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21357775)
- [SRR21357790](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21357790)
- [SRR21576026](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21576026)
- [SRR22213180](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22213180)
- [SRR25030029](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25030029)
- [SRR25030046](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25030046)
- [SRR25030051](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25030051)
- [SRR25030058](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25030058)
- [SRR25030062](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25030062)
- [SRR25429229](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25429229)
- [SRR25542784](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25542784)
- [SRR27608065](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27608065)
- [SRR30616792](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30616792)
- [SRR3181152](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3181152)
- [SRR32473520](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32473520)
- [SRR33322329](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33322329)
- [SRR33343743](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33343743)
- [SRR34880726](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34880726)
- [SRR34880796](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34880796)
- [SRR35087669](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35087669)
- [SRR39316918](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39316918)
- [SRR39316936](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39316936)
- [SRR5371505](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5371505)
- [SRR5786452](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5786452)
- [SRR9184936](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9184936)

### D7. Pfam

Protein family profiles used to annotate the tail-region gene and recombinase

## References

1. Milman et al. 2023, Nucleic Acids Research. “Systematic identification of gene-altering programmed inversions across the bacterial domain.” Over 11,000 gene-altering programmed inversion loci were predicted across bacteria, including Type II restriction-modification targets, with long-read data confirming intra-population heterogeneity. [Link](https://doi.org/10.1093/nar/gkac1166)
2. Manso et al. 2014, Nature Communications. “A random six-phase switch regulates pneumococcal virulence via global epigenetic changes.” In pneumococcal strain D39, inverted-repeat recombination among *hsdS* genes, presumed Cre-recombinase-mediated, generated six SpnD39III specificities altering methylation, gene expression, opacity, and virulence. [Link](https://doi.org/10.1038/ncomms6055)
3. Chanin et al. 2024, Nature. “Intragenic DNA inversions expand bacterial coding capacity.” Reported invertons lying entirely within bacterial genes, previously unreported, as a novel mechanism of preprogrammed gene variation expanding coding capacity. [Link](https://doi.org/10.1038/s41586-024-07970-4)
4. Sandmeier et al. 1990, Proceedings of the National Academy of Sciences. “Site-specific DNA recombination system Min of plasmid p15B: a cluster of overlapping invertible DNA segments.” Min recombinase inverted overlapping segments of plasmid p15B between six *mix* crossover sites, a model predicting 240 isomeric forms and confirmed by sequencing. [Link](https://doi.org/10.1073/pnas.87.3.1109)
5. Sandmeier et al. 1992, Journal of Bacteriology. “DNA inversion regions Min of plasmid p15B and Cin of bacteriophage P1: evolution of bacteriophage tail fiber genes.” The p15B Min inversion region carried a tail fiber operon, and Min inversion allowed alternative expression of six tail fiber gene variants, suggesting host range variation. [Link](https://doi.org/10.1128/jb.174.12.3936-3944.1992)
6. Sekizuka et al. 2017, Scientific Reports. “Elucidation of quantitative structural diversity of remarkable rearrangement regions, shufflons, in IncI2 plasmids.” Quantified the structural diversity of Rci-rearranged shufflons in IncI2 plasmids, which varies even within an isolated clone. [Link](https://doi.org/10.1038/s41598-017-01082-y)
7. Mavrich et al. 2018, Scientific Reports. “Characterization and induction of prophages in human gut-associated *Bifidobacterium* hosts.” *Bifidobacterium* prophages carried a putative Rin shufflon whose predicted tyrosine-family invertase swapped 95–100-residue receptor-binding-protein C-termini onto a constant 168-residue N-terminus. [Link](https://doi.org/10.1038/s41598-018-31181-3)
8. Klein et al. 2012, Molecular Microbiology. “Haloarchaeal myovirus φCh1 harbours a phase variation system for the production of protein variants with distinct cell surface adhesion specificities.” In *Natrialba magadii* virus phiCh1, inversion of a region holding tail-fiber ORFs 34 and 36 exchanged C-termini, producing fibers with distinct host-binding specificities, only one of which bound the host, in a galactose-dependent way. [Link](https://doi.org/10.1111/j.1365-2958.2011.07921.x)
9. Baldridge et al. 2026, Research Square (preprint). “Distinct Evolutionary Selection Patterns in Temperate and Filamentous Phages of *Phocaeicola vulgatus* in Health and IBD.” In *Phocaeicola vulgatus* BV01-like phages, a shufflon of three cassettes beside a recombinase gene gave six tail fiber variants. [Link](https://doi.org/10.21203/rs.3.rs-10845320/v1)
10. Rössler et al. 2004, Molecular Microbiology. “Inversion within the haloalkaliphilic virus φCh1 DNA results in differential expression of structural proteins.” The haloalkaliphilic virus φCh1 carried 30 bp repeat clusters within ORF34 and ORF36 whose repeat number varied across the population, alongside inversion exchanging protein C-termini. [Link](https://doi.org/10.1111/j.1365-2958.2003.03983.x)
11. Beer 2024, thesis, University of Vienna. “Influence of Int1 and the repeat clusters on the inversion of the central region of PhiCh1.” States that the phiCh1 clones sequenced in 2004 differ in the number and position of their repeats.
12. Dimmel 2013, thesis, University of Vienna. “Construction of an ORF34 deletion φCh1 strain and secretion of putative tail fibre proteins.” Describes recombination at clusters of 30-bp repeats inside two putative tail fiber genes of phiCh1.
13. Till 2011, thesis, University of Vienna. “Deletion of the tail fibre protein of φCh1 and further characterization of the inversion within its gene locus.” States that recombination at 30-bp repeats in two phiCh1 genes can occur several times within one DNA strand, making many variants of the region possible. [Link](https://services.phaidra.univie.ac.at/api/object/o:1278236/get)
14. Katalinić 2023, thesis, Imperial College London. “A recombination-based platform for generating LRR domain libraries to find new plant pathogen effector binders.” Reported an engineered shufflon, driven by the recombinase Rci, that shuffles DNA encoding leucine-rich repeats. [Link](https://doi.org/10.25560/130543)
15. Wylensek et al. 2020, Nature Communications. “A collection of bacterial isolates from the pig intestine reveals functional and taxonomic diversity.” A closed genome of *Sodaliphilus pleomorphus* DSM 108610T, the first pig isolate of *Muribaculaceae*, was sequenced using PacBio and Illumina and deposited under PRJNA561470. [Link](https://doi.org/10.1038/s41467-020-19929-w)
16. de Jonge et al. 2019, Viruses. “Evolution of BACON Domain Tandem Repeats in crAssphage and Novel Gut Bacteriophage Lineages.” In the crAssphage lineage, each position of the eight-domain BACON tandem array formed a distinct clade, showing conserved domain order and a stable array built by single-domain duplications. [Link](https://doi.org/10.3390/v11121085)
17. Porter et al. 2020, Nature Microbiology. “Phase-variable capsular polysaccharides and lipoproteins modify bacteriophage susceptibility in Bacteroides thetaiotaomicron.” In *Bacteroides thetaiotaomicron*, phase-variable capsular polysaccharides dictated host tropism for a collection of 71 phages, and phage predation selected for expression of nonpermissive capsules. [Link](https://doi.org/10.1038/s41564-020-0746-5)
18. Han et al. 2008, Science. “Antigen Recognition by Variable Lymphocyte Receptors.” A jawless vertebrate’s antigen receptor, assembled combinatorially from leucine-rich repeats, bound a blood-group trisaccharide on the repeats’ concave surface, with a variable insert contributing to specificity. [Link](https://doi.org/10.1126/science.1162484)

## Related conjectures

- [78. Some giant phages may diversify a protein by copying stored DNA cassettes into its gene](../../05-genome-rearrangement/078-cassette-arrays-in-giant-phages/conjecture.md)
- [9. A mouse gut bacterium may vary a surface protein by accurately copying dozens of stored templates](../../05-genome-rearrangement/009-stored-templates-for-one-gene/conjecture.md)
- [225. Resolvases, known for separating fused DNA circles, may also assemble gene cassette arrays in flavobacteria](../../02-gene-editors/225-gene-cassette-arrays-in-flavobacteria/conjecture.md)
- [55. Gar cells may switch expression between two CD2-family genes by somatic DNA inversion](../../05-genome-rearrangement/055-an-invertible-exon-in-gars/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). A gut phage recombinase may shuffle nonidentical repeats within a gene (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/12

---
id: 123
title: "Pigeon lice may excise giant Crypton transposons from somatic DNA but retain them in sperm"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Invertebrates", "Genome rearrangement", "Mobile elements", "Mobile genetic elements", "DNA elimination", "Transposons", "Germline", "Insects", "Genome biology", "Transposable elements", "Crypton transposons", "somatic excision", "germline-restricted DNA", "Pigeon lice (Columbicola); lice of the Brueelia complex", "Animals", "Genes and RNA", "Evolution", "DNA reads", "Genomes"]
related: [73, 164, 60, 52]
version: 1
released_at: "2026-12-17T16:20:09Z"
source: "https://conjectures.claude.com/genome-gazing/123"
---

# 123. Pigeon lice may excise giant Crypton transposons from somatic DNA but retain them in sperm

## Teaser

Two-ended giant Cryptons, estimated to be 30–100 kb long, leave their insertion sites almost without scars, whereas a 7-kb relative stays in place.

## Significance if true

Ciliates and some copepods keep transposons in the germline but remove them from the somatic genome by programmed DNA elimination. If the conjecture is correct, this pattern would extend to an insect, the pigeon louse. Each generation of lice would inherit giant Cryptons, transposons that encode a Cre-like recombinase, and then excise two-ended copies in nearly all somatic cells while sparing the germline. Transposon excision could thus be one route by which programmed DNA elimination evolves.

## Summary

Somatic genomes can lose transposons by programmed elimination [1][2][3][4] or by excision of individual copies, which in *Drosophila mauritiana* removes *mariner* from the *white* gene [5] and in worms can leave scars [6]. Whole-body DNA reads of captive pigeon lice now show that inherited giant Cryptons with both ends intact are almost completely lost from their insertion sites and rarely leave scars. A heterozygous insertion that stays in place should be present in half of the DNA from its site. In probable females, however, giant Cryptons were present in only 0.9% of this DNA, compared with 45% for a 7-kb relative (Fig. 1a, b). Probable males, recognized by extra DNA from one parental haplotype, retained giant Cryptons almost exclusively on that haplotype (Fig. 1c), in amounts that matched the extra DNA. Sperm would supply this DNA if the males transmit mainly one haplotype, as male human lice do [7]. Pigeon lice may thus retain two-ended giant Cryptons in sperm while excising them from somatic DNA.

![Beside a pigeon louse, an inherited 7-kb transposon stays in most cells while a giant Crypton is lost from them but kept in a dashed, proposed sperm, above bars showing giant Crypton sites 0.9% filled in probable females against 45% for the relative, and 62% of copies detected on the haplotype with extra DNA in probable males against 0.7% on the other.](figures/figure.svg)

**Fig. 1.** Pigeon lice lose two-ended giant Crypton transposons from most cells but may retain them in sperm. (a) Giant Cryptons (orange, with two dark ends) leave their insertion sites, apparently by excision, whereas a 7-kb relative, the control, stays in place. Dashed parts are proposed. (b) Bars show the percentage of whole-body DNA from heterozygous insertion sites that contains the transposon in probable females, which lack extra DNA from either parental haplotype. A retained transposon should reach 50% (dashed line), but giant Cryptons reach only 0.9% (pooled over 267 lice), compared with 45% (median) for the relative. (c) Bars show the percentage of inherited copies detected in probable males, which carry extra DNA from one haplotype, perhaps from sperm. Of the giant Crypton copies on that haplotype, 62% (190 of 306) were detected, compared with 0.7% (2 of 271) on the other, whereas 94% of the relative’s copies were detected on each.

## Outcome

_None._

## Evidence

### E1. Whole-body DNA reads of probable female pigeon lice show that inherited giant Cryptons are almost entirely missing from their insertion sites.

Two kinds of giant Crypton, estimated to be 30–50 kb and about 100 kb long, were examined in a reanalysis of short reads from 587 pigeon lice [8]. Their insertion sites differ among lice, and carriers of each insertion were identified by the flanking haplotype, whether or not the element itself was detected. If an element stays in place, a heterozygous site should be half filled, meaning that half of its DNA contains the element. In probable females, however, the heterozygous sites of giant Cryptons were only 0.9% filled, compared with 45% for those of a 7-kb relative (Fig. 2). Even in the few homozygotes, which had inherited a copy from each parent, giant Crypton sites were just 1.4% filled, whereas those of the relative reached 82% (Fig. 2). Like the relative, about 100 remnants of giant Cryptons, each lacking one end, stayed in place. To look for scars, 11,417 junctions at empty sites were scored in carriers of both inferred sexes. Imprecise junctions were more numerous than expected from the rate in noncarriers (45 compared with 21), but they made up less than 0.5% of the total. This count cannot detect scars of up to four nucleotides or scars that recur among lice, such as those of worm *Tc1* [6]; a separate count found about 15 small insertions or deletions in 11,286 junctions. Two-ended giant Cryptons thus appear to be excised, almost without scars, from both maternal and paternal chromosomes.

![Beside a pigeon louse and drawings of the inherited chromosome pairs, bars show giant Crypton sites only 0.9% filled with one inherited copy, where 50% is expected, and 1.4% filled with two, against 45% and 82% for the control, a 7-kb relative.](figures/ev-females-chart.svg)

**Fig. 2.** Inherited giant Crypton transposons are almost entirely missing from their insertion sites in probable female pigeon lice. Bars show the percentage of whole-body DNA from these sites that contains the element. At heterozygous sites (top), where 50% is expected if the element stays in place (dashed line), this percentage is 0.9% for giant Cryptons and 45% for the control, a related 7-kb transposon. At homozygous sites (bottom), the percentages are 1.4% and 82%, respectively. Values are pooled over n louse–site pairs (one site in one carrier), except that the control’s heterozygous value is a median.

**Limitations.** Whole-body DNA leaves open whether the female germline retains giant Cryptons. Probable laying females should have more ovarian tissue, yet their sites were at most slightly more filled than in lice without signs of either sex.

- **Data:** Pigeon louse reads (D1); Pigeon louse genome (D2)
- **Inputs:** Short reads of the probable females (and, for the junction count, of both inferred sexes) among 587 single, whole *Columbicola columbae* (PRJNA1038774) [8]. For giant Cryptons, the heterozygous comparison covered 165 sites in 267 lice, and the homozygous comparison covered 23 sites in 29 lice.
- **Method:** Giant Crypton lengths were estimated from read depth. Lice without a genome-wide excess of one parental haplotype were classed as probable females, and laying was inferred from gene amplification at probable eggshell loci. Carriers were assigned by leave-one-out matching of flanking haplotypes, and custom programs counted filled and empty reads. A junction was scored as imprecise if it was unique to one louse and had more than four mismatches to the reference in one flank but at most two in the other. The heterozygous comparison and the modified analysis of pooled sequencing runs were post hoc, whereas the second analysis, of 300 of the lice, used criteria specified in advance.
- **Outputs:** Estimated element lengths, the filled share of each louse-site pair, and observed and expected numbers of imprecise junctions.

### E2. Whole-body DNA reads of probable males show that giant Cryptons persist almost exclusively on an overrepresented parental haplotype, whose extra DNA may come from sperm.

Of 587 pigeon lice, 245 contained extra DNA from one parental haplotype and were classed as probable males, because sperm would produce this skew if males transmit mainly one haplotype. Male human lice do so, consistent with paternal genome elimination [7][9], in which males pass on their maternal chromosomes alone, as controlled crosses have shown in a *Liposcelis* booklouse, among the closest free-living relatives of parasitic lice [10]. In pigeon lice, four inferred fathers apparently passed on their overrepresented haplotype without recombination. Of the giant Cryptons that the probable males had inherited on the overrepresented haplotype, 62% were detected, compared with only 0.7% of those inherited on the other (Fig. 3a). This difference was not seen for a 7-kb relative. Moreover, the scarcity of DNA from other lice argued against contamination as the cause, and normal flanking read depth argued against underreplication. The difference could arise if giant Cryptons were lost from the chromosomes of only one parent, but probable females appear to lose them from the chromosomes of both parents. If the elements instead survive only in the extra DNA, they should be as abundant as that DNA. Indeed, copies on the overrepresented haplotype were present in 7.1% of the DNA from their sites, close to the share of extra DNA (7.3%; Fig. 3b). This match suggests that giant Cryptons persist in probable sperm but are excised from cells that contain both parental haplotypes.

![Under a drawing of a louse, a cell with both haplotypes and a dashed sperm with only the overrepresented one, columns show 62% of giant Crypton copies detected on the overrepresented haplotype of probable male pigeon lice and 0.7% on the other, against 94% on each for a 7-kb relative, and giant Cryptons in 7.1% of the DNA from their sites, close to the 7.3% share of extra DNA.](figures/ev-males-chart.svg)

**Fig. 3.** In probable male pigeon lice, giant Crypton transposons persist almost exclusively on the overrepresented haplotype, the parental haplotype that contributes extra DNA, perhaps from sperm. (a) Whole-body reads detected 190 of 306 inherited copies (each representing one site in one louse) on this haplotype, compared with 2 of 271 on the other. For the control, a 7-kb relative, the corresponding counts were 95 of 101 and 93 of 99. (b) Giant Cryptons on the overrepresented haplotype were present in 7.1% of the DNA from their insertion sites, close to the share of extra DNA (7.3%).

**Limitations.** The extra DNA could come from somatic cells lacking paternal chromosomes rather than sperm, because the surveyed lice were neither sexed nor dissected. The one recorded male pigeon louse showed no detectable haplotype skew.

- **Data:** Pigeon louse reads (D1); Pigeon louse genome (D2)
- **Inputs:** Short reads of 587 single, whole *Columbicola columbae* (PRJNA1038774) from 16 of 24 aviary populations [8]. The 527 lice not used for discovery supplied the haplotype counts. Reads were mapped to assembly GCA_016920875.1, supplemented with contigs that it lacks. Skew was also measured in 60 *Columbicola* of recorded sex (PRJNA296666), in *Polyplax* lice, and in six male fungus gnats.
- **Method:** Both element ends were mapped at 556 giant Crypton sites and at 436 sites of the 7-kb relative. Lice whose squared genome-wide skew exceeded 0.0004 were classed as probable males. Carriers shared over 150 kb of flanking haplotype and were assigned without using filled reads, and custom programs scored each louse-site pair. Transmission was inferred from four father-offspring pairs in a genome-based pedigree, and insertion sites were compared between early and late pooled samples. In *Columbicola* of recorded sex, the skew cutoff that excluded all 54 females was exploratory.
- **Outputs:** Filled and empty read counts for each louse-site pair and parental haplotype, and the filled share compared with the share of extra DNA.

### E3. DNA reads of 110 pigeon lice show that a Crypton fixed in the population is missing from part of every louse’s DNA, suggesting partial excision in each generation.

Pigeon lice also carry a 24.5-kb Crypton in an intron of *activin-β*. Unlike the giant Cryptons, this element is fixed: an inherited empty allele was not found among the 220 chromosomes of 110 lice. Nevertheless, 49% of the DNA from its site lacked the element (Fig. 4a). In 60 of the 77 lice whose parental chromosomes could be distinguished, each chromosome occurred both with the element (filled) and without it (empty), which argues against a hidden duplicate locus as the source of the empty copies. The site could instead be emptied by excision, which is known for an algal Crypton [11], a ciliate transposon [12], and the proviral DNA of some wasps [13]. If the Cre-like recombinase that Cryptons encode is responsible, it should exchange strands within a short core sequence and join the two ends of the element. Consistent with this mechanism, all 710 informative reads mapped the exchange to the same three nucleotides. Moreover, short reads contained joined ends in 97 of the 110 lice but did not contain any of the 9,183 mock junctions used as negative controls (Fig. 4b). Across the genus *Columbicola*, filled and empty forms coexisted in 53 of 58 taxa. Together, these observations fit excision by site-specific recombination.

![Under a drawing of proposed excision, bars show that all 220 inherited chromosomes carry the 24.5-kb Crypton while 49% of the DNA from its site in 110 pigeon lice is empty, and that 97 of 110 lice have joined Crypton ends against none of 9,183 mock junctions.](figures/ev-activin-chart.svg)

**Fig. 4.** A Crypton transposon fixed in pigeon lice is missing from part of every louse’s DNA, suggesting partial excision. (a) The Crypton’s site in *activin-β* either carries the element (filled) or lacks it (empty). No inherited empty allele was found among 220 chromosomes, yet reads from the same 110 lice showed that 49% of the DNA from the site lacked the element. (b) Short reads contained junctions between the Crypton’s two ends (joined ends), perhaps from circles or tandem copies, in 97 of 110 lice (88%) but contained none of the 9,183 mock junctions used as negative controls. Dashed lines mark proposed features.

**Limitations.** Joined ends could come from tandem copies rather than excised circles. The excising enzyme is unidentified; a louse enzyme rather than a Crypton recombinase could be cutting the element out.

- **Data:** Pigeon louse reads (D1); Pigeon louse genome (D2); Columbicola taxa reads (D3)
- **Inputs:** Short reads of 110 single *Columbicola columbae*, nanopore reads, and 89 runs from 58 *Columbicola* taxa, most represented by one run. In assembly GCA_016920875.1, the element spans JADMLL010000004.1:5,499,845-5,524,335.
- **Method:** Custom programs counted reads that spanned the two filled-site junctions, the empty-site junction, the joined ends or the mock junctions. Each parental chromosome of a heterozygous louse was scored separately. Breakpoints of exact or near-exact inversions in unique DNA were compared with Crypton targets.
- **Outputs:** Empty share for each louse and taxon, detection of joined ends in each louse, and position of the exchange in each empty-site read.

### E4. DNA reads from another louse group, the *Brueelia* complex, show that most individuals carry a related Crypton in only a small minority of their *SSRP1* copies.

The *SSRP1* gene was examined in short reads from 146 lice of the *Brueelia* complex, which mainly parasitize songbirds. A filled form of the gene, in which a Crypton truncates the coding sequence before the HMG box, was detected in 124 of these lice, compared with 0 of 19 lice outside the complex. Across the 146 lice, however, this form made up a median of only 3% of gene copies. The other copies could have lost the element by excision, much as a *Bacillus subtilis* gene loses a prophage during sporulation [14]. Consistent with excision, joined ends of the element were detected in 98 lice, and in the one louse sequenced with long reads, each haplotype occurred in both filled and empty forms. More closely related lice also carried more similar elements (rank correlation 0.89), which fits inheritance along the louse phylogeny. Together, these results suggest that each generation inherits this Crypton and then excises it from most gene copies, paralleling the loss of giant Cryptons in pigeon lice.

**Limitations.** Crypton-bearing gene copies have not been traced to germ cells. Only 14 of 20 songbird louse species had multiple Crypton-bearing reads in a second analysis, while two of five lice outside the complex had at least one.

- **Data:** Brueelia complex reads (D4)
- **Inputs:** Short reads of 146 lice of the *Brueelia* complex and 19 outside it, and long reads of one louse (SRR21534498). The second analysis used 20 songbird louse species and five lice outside the complex, including one that is recorded as *Philopteroides* but has a *Brueelia*-type site (SRR14887884).
- **Method:** Lice of the complex were included if they had at least 20 empty reads at *SSRP1*. Custom programs counted filled, empty and joined-end reads, and flanking variants were used to phase the filled and empty reads. Across 149 lice with at least 300 nucleotides of sequence from the element’s ends or recombinase gene, whether or not a filled junction was read, sequence distances between elements were compared with distances between lice by rank correlation. The test for mobility, a search for the same element ends at other genomic sites, was specified in advance.
- **Outputs:** Share of filled gene copies and detection of joined ends in each louse, the phase of filled and empty reads, and the correlation between element and louse distances.

## Validation

_None._

## Follow-ups

*If pigeon lice excise giant Crypton transposons from somatic cells but retain them in sperm…*

### Q1. Do the germline’s own transposon defenses preserve giant Cryptons by blocking their excision?

Silencing normally works against transposons, but one that deletes itself when active may be inherited only if silenced. In *Caenorhabditis elegans*, *Tc1* transposons jump in somatic cells but are silenced in the germline by RNA interference [15]. *Drosophila* makes silencing RNAs from loci rich in defective transposons [16], and the louse’s one-ended Crypton remnants might likewise supply germline RNAs against the Crypton recombinase. If weakening this defense erases Cryptons instead of multiplying them, ordinary silencing could be what turns self-excision into programmed elimination.

### Q2. Does clean excision let giant Cryptons settle inside genes that only the soma needs?

An animal could inherit broken genes and stay healthy if development repairs them in time. In *Paramecium*, short sequences interrupt 47% of genes [17] until precisely excised from somatic DNA, and some cyanobacteria remove insertions from nitrogen-fixation genes [18] as nitrogen-fixing cells differentiate. Giant Cryptons rarely leave scars, so they might likewise be tolerated in muscle or neuronal exons that germ cells never use. Finding Cryptons there could show how transposons make their host dependent on programmed DNA elimination.

## Data sources

### D1. Pigeon louse reads

Whole-body short reads of 587 single *Columbicola columbae* lice from 16 aviary populations of one captive experiment [8]

- [PRJNA1038774](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1038774)

### D2. Pigeon louse genome

*Columbicola columbae* reference assembly; lacks the giant elements; *activin-β* site on one scaffold

- [GCA_016920875.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016920875.1/)
- [JADMLL010000004.1](https://www.ncbi.nlm.nih.gov/nuccore/JADMLL010000004.1)

### D3. Columbicola taxa reads

89 runs of 58 *Columbicola* taxa read at the *activin-β* site

- [SRR16503059](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16503059)
- [SRR3161936](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3161936)
- [SRR3161954](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3161954)

### D4. Brueelia complex reads

Short reads of lice of the *Brueelia* complex and one long-read louse, read at *SSRP1*

- [SRR21534498](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21534498)
- [SRR8142479](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8142479)
- [SRR23302922](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23302922)

## References

1. Nowacki et al. 2009, Science. “A Functional Role for Transposases in a Large Eukaryotic Genome.” In *Oxytricha trifallax*, germline-limited transposase genes were expressed during development, and silencing them by RNA interference caused abnormal genome-wide DNA rearrangement in offspring. [Link](https://doi.org/10.1126/science.1170023)
2. Sun et al. 2014, BMC Genomics. “Billions of basepairs of recently expanded, repetitive sequences are eliminated from the somatic genome during copepod development.” Sequencing germline and somatic genomes of *Mesocyclops edax* showed chromatin diminution removed about 12 Gb, mostly transposable elements and likely-TE repeats, preferentially younger elements. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4029161/)
3. Sellis et al. 2021, PLoS Biology. “Massive colonization of protein-coding exons by selfish genetic elements in *Paramecium* germline genomes.” Germline genomes of nine *Paramecium* species showed excised IESs largely arose from transposon waves, then shortened and became efficiently excised, paralleling proposed spliceosomal intron evolution. [Link](https://doi.org/10.1371/journal.pbio.3001309)
4. Seah et al. 2022, bioRxiv. “MITE infestation of germline accommodated by genome editing in *Blepharisma*.” Assembling forty thousand germline-eliminated sequences of *Blepharisma stoltei* revealed an abundant MITE, leading to the argument that domesticated transposases facilitate junk DNA accumulation. [Link](https://doi.org/10.1101/2022.05.02.489906)
5. Bryan et al. 1987, Science. “Heritable Somatic Excision of a *Drosophila* Transposon.” In a *Drosophila mauritiana* strain with mosaic eyes, the *mariner* transposon was excised from the *white* gene in somatic cells, at a rate set by a dominant factor on chromosome 3. [Link](https://doi.org/10.1126/science.3029874)
6. Ruan & Emmons 1987, Nucleic Acids Research. “Precise and imprecise somatic excision of the transposon Tcl in the nematode *C. elegans*.” Sequencing eleven somatic *Tc1* excision products from two sites found eight precise, while three from one site retained four extra nucleotides, suggesting position effects. [Link](https://pubmed.ncbi.nlm.nih.gov/2821484/)
7. de la Filia et al. 2017, Medical and Veterinary Entomology. “The unusual reproductive system of head and body lice (*Pediculus humanus*).” Family genotyping showed head and body louse males transmitted one allele per locus, consistent with paternal genome elimination, though paternal chromosomes occasionally escaped, especially in body lice. [Link](https://doi.org/10.1111/mve.12287)
8. Baldwin-Brown et al. 2025, Genome Biology and Evolution. “Genomics of Experimental Adaptive Radiation in the Cryptic Coloration of Feather Lice.” Lice from wild feral pigeons were seeded onto 96 captive pigeons in 24 isolated aviaries, forming 24 experimental *Columbicola columbae* populations that were resequenced over four years. [Link](https://doi.org/10.1093/gbe/evaf083)
9. McMeniman & Barker 2006, Heredity. “Transmission ratio distortion in the human body louse, *Pediculus humanus* (Insecta: Phthiraptera).” In human body lice, heterozygous males passed on only their maternally inherited alleles, although one male transmitted both alleles in a Mendelian way. [Link](https://doi.org/10.1038/sj.hdy.6800760)
10. Hodson et al. 2017, Genetics. “Paternal Genome Elimination in *Liposcelis* Booklice (Insecta: Psocodea).” In a *Liposcelis* booklouse species, controlled crosses that followed a genetic marker over several generations showed that males transmit only genes inherited from their mother, indicating paternal genome elimination. [Link](https://doi.org/10.1534/genetics.117.199786)
11. López-Cortegano et al. 2022, Genome Research. “Rates and spectra of de novo structural mutations in *Chlamydomonas reinhardtii*.” Long-read sequencing of *Chlamydomonas reinhardtii* mutation accumulation lines found that a Crypton and a novel DNA element caused 71% of de novo chromosomal rearrangements in one strain, and observed clean excisions of the Crypton. [Link](https://doi.org/10.1101/gr.276957.122)
12. Jacobs et al. 2003, Eukaryotic Cell. “Tec3, a New Developmentally Eliminated DNA Element in *Euplotes crassus*.” Described *Euplotes crassus* Tec3 transposons carrying a degenerate tyrosine-type recombinase ORF; Tec3-1 was excised during macronuclear development, forming free circles. [Link](https://pubmed.ncbi.nlm.nih.gov/12582127/)
13. Burke et al. 2013, PLoS Pathogens. “Mutualistic Polydnaviruses Share Essential Replication Gene Functions with Pathogenic Ancestors.” In *Microplitis demolitor*, RNAi knockdown of bracovirus tyrosine recombinase genes *vlf-1* or *int-1* left almost no rejoined empty locus, indicating near-complete loss of segment B excision. [Link](https://doi.org/10.1371/journal.ppat.1003348)
14. Abe et al. 2014, PLoS Genetics. “Developmentally-Regulated Excision of the SPβ Prophage Reconstitutes a Gene Required for Spore Envelope Maturation in *Bacillus subtilis*.” Showed the *Bacillus subtilis* SPβ prophage was precisely excised, via SprA and SprB, only in the mother cell during sporulation, reconstituting *spsM* while spores retained the prophage. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4191935/)
15. Sijen and Plasterk 2003, Nature. “Transposon silencing in the Caenorhabditis elegans germ line by natural RNAi.” In *Caenorhabditis elegans*, *Tc1* transposons jumped in somatic cells but were silenced in the germline, where RNA interference suppressed transposase expression. [Link](https://doi.org/10.1038/nature02107)
16. Brennecke et al. 2007, Cell. “Discrete Small RNA-Generating Loci as Master Regulators of Transposon Activity in Drosophila.” Most *Drosophila* Piwi-interacting RNAs (piRNAs) came from discrete loci made mainly of defective transposon sequences, and some of these loci were known regulators of transposon activity. [Link](https://doi.org/10.1016/j.cell.2007.01.043)
17. Dubois et al. 2012, International Journal of Evolutionary Biology. “Transposon Invasion of the Paramecium Germline Genome Countered by a Domesticated PiggyBac Transposase and the NHEJ Pathway.” A review reported that short sequences interrupted 47% of genes in the *Paramecium* germline genome and were precisely excised during development of the somatic nucleus. [Link](https://doi.org/10.1155/2012/436196)
18. Hilton et al. 2016, PLoS ONE. “Surveying DNA Elements within Functional Genes of Heterocyst-Forming Cyanobacteria.” Many cyanobacteria that form nitrogen-fixing cells, called heterocysts, carried DNA elements that interrupted key nitrogen-fixation genes and were excised as these cells differentiated. [Link](https://doi.org/10.1371/journal.pone.0156034)

## Related conjectures

- [73. Several tarsonemid mites may restore reading frames by excising short transposon-like elements from somatic DNA](../../05-genome-rearrangement/073-possible-dna-excision-in-mites/conjecture.md)
- [164. Oncaeid copepods may excise transposon-filled intron segments and even exons from within genes in somatic cells](../../05-genome-rearrangement/164-dna-excision-within-copepod-genes/conjecture.md)
- [60. Bdelloid rotifers may precisely excise hundreds of DNA segments from the genome in most of their cells](../../05-genome-rearrangement/060-rotifer-dna-in-two-forms/conjecture.md)
- [52. Sharks and their relatives may delete CD3 genes in somatic cells by excising a piggyBac transposon](../../05-genome-rearrangement/052-transposon-excision-in-sharks/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Pigeon lice may excise giant Crypton transposons from somatic DNA but retain them in sperm (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/123

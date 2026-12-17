---
id: 134
title: "A green algal mobile element may target different DNA motifs depending on its last exon"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Protists and algae", "Mobile elements", "DNA/RNA binding", "Mobile genetic elements", "DNA-binding and RNA-binding proteins", "Transposons", "DNA-binding proteins", "Algae", "Algal genomics", "transposable elements", "target-site selection", "DNA-binding domains", "green alga strain AAM2 and an unnamed green alga", "Plants and algae", "Genes and RNA", "Evolution", "Genomes", "DNA reads", "RNA reads"]
related: [133, 21, 201, 230]
version: 1
released_at: "2026-12-17T16:20:16Z"
source: "https://conjectures.claude.com/genome-gazing/134"
---

# 134. A green algal mobile element may target different DNA motifs depending on its last exon

## Teaser

Copies of the element that carry certain last-exon variants lie beside characteristic short motifs in host DNA more often than expected by chance.

## Significance if true

Eukaryotic DNA transposons are often thought to select their targets through the enzyme that inserts them, a transposase or integrase. If the conjecture is correct, some copies of a green algal mobile element would instead be guided by a small DNA-binding domain, encoded in the last exon of one of their genes. Copies with different versions of this exon would favor different host sequences without needing different enzymes. A mobile element could thus gain a new target by changing a single exon.

## Summary

Dedicated targeting proteins or domains are known in bacterial Tn7-like transposons [1][2] and some retrotransposons [3][4], and replacing such a module can redirect insertion [3]. The genome of green algal strain AAM2 now reveals a mobile element that encodes a candidate targeting module in the last exon of one gene. This exon varies between copies, and six to ten of its roughly 20 types are firmly associated with particular short motifs in the flanking host DNA. Of 193 exon-bearing insertions, 56 lay beside the motif predicted from their exon type, compared with a mean of 7.1 when exon labels were shuffled among insertions (Fig. 1a). The association recurs in a second alga for certain types, and comparison of AAM2 with a sister strain shows that the motifs are present before insertion, as targets must be (Fig. 1b, c). Some last exons may therefore encode small DNA-binding domains that direct insertion toward different host motifs (Fig. 1a).

![A typical transposon's enzyme picks its own target, whereas last exons A and B of a green algal element may encode domains that bind host motifs A and B so that copies insert beside them, above bars showing the predicted motif beside insertions in two algae and at empty sites more often than chance, with one inconclusive test.](figures/figure.svg)

**Fig. 1.** Some last exons of a green algal mobile element may encode DNA-binding domains that guide insertion. (a) A typical transposase selects its own target, whereas each proposed domain (two example types shown) would bind a host motif while the same unknown enzyme cuts nearby. Facing triangles mark inverted repeats, and dashes mark proposed or expected features. (b) The motif predicted from exon type (last-exon variant) flanks 56 of 193 insertions in strain AAM2 and 63 of 512 element–host junctions in a second alga, compared with means of 7.1 and 21.0 with exon labels shuffled among sites. Element ends (DNA just inside the repeat) could instead set the target, and a test among copies with closely similar ends in three algae was inconclusive (10 of 76 beside the motif, compared with 9.5 with labels shuffled). (c) Of 59 empty sites, where AAM2 lacks an element present in a sister strain, 24 already carry the predicted motif, compared with 2.7 expected by chance (calculated with one site counted twice).

## Outcome

_None._

## Evidence

### E1. In the AAM2 genome, some copies of the element lie beside a short host motif predicted by their last-exon type and its linked subterminal sequence.

The AAM2 element has terminal inverted repeats, and its copies fall into about 20 types according to the last exon of one gene. Each type is usually linked to a characteristic subterminal sequence (the DNA just inside the repeat nearest the exon), so a copy can be classified even if its exon is absent or unassembled. Such exon-less copies were used to derive motifs of 5–7 bp in the flanking host DNA, and the 193 exon-bearing insertions served to test these motifs. The motif predicted from exon type lay beside 56 of the 193 (Fig. 2), compared with a mean of 7.1 when exon labels were shuffled. Three of the 37 type–motif pairs were not among the top-ranked 6-mers beside their type’s exon-less copies, and they account for 4 of the 56 matches. With each type’s motif fixed by rule as the top-ranked 6-mer beside its exon-less copies, so that the exon-bearing insertions were strictly held out, 38 of 193 matched (4.0 with shuffled labels; Fig. 2). This association was firm for six to ten types (depending on the analysis), although some types shared a motif. The motifs were likewise enriched beside insertions unique to a sister strain and beside insertions in two other green algae. In AAM2, the motifs occurred in either flank but favored one strand and had a preferred position, mostly ending 12–23 bp from the element. Such spacing would fit a domain that binds the motif while a tethered enzyme cuts nearby, an arrangement found in the homing endonuclease I-TevI [5].

![Two mobile element types, each with a last exon and linked subterminal sequence that predict its own host motif, stand above bars showing 56 of 193 exon-bearing AAM2 insertions beside the predicted motif against 7.1 with exon labels shuffled, and 38 against 4.0 in the strictly held-out test.](figures/ev-motifs-chart.svg)

**Fig. 2.** Some mobile element copies in the alga AAM2 lie beside their predicted host motif. Above, last-exon type and the linked subterminal sequence, the DNA just inside one inverted repeat (triangles), predict the motif. Below, bars count exon-bearing insertions with that motif in either flank. With all predicted motifs, 56 of 193 insertions matched, compared with a mean of 7.1 with exon labels shuffled among insertions (control). In the strict held-out test, which used only the top-ranked 6-mer beside each type’s exon-less copies, 38 matched, compared with 4.0 with exon labels shuffled.

**Limitations.** The subterminal sequence, rather than the exon, could set the target, because both usually predict the same motif. Copies lacking the exon lay beside the motif at least as often as copies carrying it.

- **Data:** AAM2 genome assembly (D1)
- **Inputs:** The 6,290 AAM2 insertions came from an assembly deposited as *Chloromonas* sp. AAM2 (GCA_004335635.1). This alga is closest to *Chlorococcum* in 18S and nuclear protein sequences, and it shares 93.7% of sampled 31-mers with an assembly deposited under another genus (GCA_004335845.1). Insertions not found in AAM2 came from reads of the sister strain (SRR37884745). Counts across three algae used contigs from the AAM2 species, a second alga (20 runs) and a third, unnamed green alga in two duckweed (*Lemna*) runs (SRR26858637 and SRR26858624). The fourth host was examined in 18 runs that include SRR23352644 (29 element ends) and in SRR31500675 and related runs (488 ends).
- **Method:** Exon-less copies were assigned to types through subterminal 13-mers. A first search, made without exon labels over all insertions, paired subterminal 14-mers with flanking 6-mers (8–44 bp from the element) that co-occurred at least four times with more than fourfold enrichment, and retained groups of pairs at hypergeometric log₁₀ *P* ≤ −7.4. The scored motifs came from a second step. Within each type’s exon-less copies, flanking 6-mers were ranked by binomial *P* against their frequency beside all insertions. For 34 of the 37 type–motif pairs, one to three of a type’s top four were then chosen by inspection, which was not blind to the exon-bearing insertions. Without the three pairs outside the top four (a second motif for one type and the motif of two rare subtypes), 52 of 193 matched (6.1 shuffled). Lists fixed by rule gave 38 of 193 for the top 6-mer (4.0 shuffled, maximum 12; control windows 5 and 1), 57 for the top two (6.7), 59 for the top three (8.6) and 64 for the top four (11.0). With five unscored exon types included, the top 6-mer gave 45 of 221 (4.5). Of the 1,118 copies used for ranking, 99 had an exon match that was not scored (an unscored segment or type, or an exon ending within 250 bp of the terminus). None of these copies is among the 193, and without the 99, the four lists gave 38, 45, 53 and 64. A separate count with independent code gave 31 of 132 insertions (4.7 shuffled), and 16 to 22 of 132 (3.3 to 4.1) with motifs chosen by program from exon-less ends alone. Matches were compared with the two control windows and with 2,000 shuffles of exon labels, not stratified by subterminal sequence. Across three algae, the motif of each subterminal sequence was taken from exon-less copies, and exon labels were also shuffled within lineages of closely similar subterminal sequences (similarity 0.6, or 0.5 for the looser count). Exon-encoded domains were modeled alone with ESMFold2, and six were modeled with DNA and zinc in OpenDDE.
- **Outputs:** Each insertion was scored for its type of exon and subterminal sequence, and for the presence, strand and distance of each motif. Each structure model received confidence scores.

### E2. Alleles lacking the element show that the motif predates insertion and suggest that the element inserts by end joining.

Sequencing reads of a sister strain were compared with the AAM2 genome to find empty alleles, which lack the element at a site where the other strain carries it. At 24 of 59 insertion sites in the sister strain, the empty AAM2 allele already contained the predicted motif, compared with 2.7 sites expected by chance (Fig. 3a). The motif at these sites therefore belongs to the host and could have served as a target. The reverse comparison, with 34 empty alleles from the sister strain, indicated how the element had been joined to AAM2 chromosomes. Insertion had left no fixed target-site duplication but had added stretches of DNA (fillers) at some element–host junctions. At 15 of the 22 loci with a filler of at least 6 nucleotides, a filler shared at least 6 consecutive nucleotides with the empty allele of the same locus (5.8 expected by chance; Fig. 3b). Junctions with these features resemble those made by end-joining repair, for which polymerase theta is a candidate because its loss suppresses the random integration of transgenes in a related alga, *Chlamydomonas reinhardtii* [6]. Together, the results fit a model in which an enzyme breaks the chromosome near the motif and host repair then seals the element in place.

![Two pairs of alleles, without and with the mobile element, stand above bars showing that 24 of 59 empty alleles already carry the motif, against 2.7 expected by chance, and that at 15 of 22 loci a junction filler shares at least 6 nucleotides with the same locus, against 5.8.](figures/ev-joints-chart.svg)

**Fig. 3.** Empty alleles, which lack the mobile element, show that the host motif predates insertion and suggest insertion by end joining. (a) At 24 of 59 sister-strain insertion sites, the empty allele in algal strain AAM2 already carries the motif predicted from the element’s last exon, compared with 2.7 expected by chance. (b) Of 34 AAM2 insertion sites compared with empty sister-strain alleles, 22 have a filler (DNA added at element–host junctions) of at least 6 nucleotides, and at 15 sites a filler shares at least 6 nucleotides with the same locus, compared with 5.8 expected by chance. Alleles are not drawn to scale.

**Limitations.** End joining is inferred from junction sequences alone and has not been tested in a repair assay. The enzyme that would break the chromosome near the motif remains unknown.

- **Data:** Sister-strain reads (D4); AAM2 genome assembly (D1)
- **Inputs:** AAM2 sequences came from the genome assembly (GCA_004335635.1). One set of sister-strain reads (SRR37884745) gave the 59 insertion sites, and soil reads (SRR25158396), assigned to the same strain by 96% of their element ends, gave the 34 empty alleles.
- **Method:** Empty AAM2 alleles were searched for the motif. AAM2 insertions were compared with their empty alleles to identify bases deleted, duplicated or added at the junctions. The number of loci where a filler matched the empty allele was then compared with a background expectation.
- **Outputs:** Each empty allele was scored for the motif, and each junction was scored for host bases deleted or duplicated, filler length and a stretch shared with the empty allele.

### E3. Sequencing reads from a second green alga partly replicate the association between exon type and motif, even though the subterminal sequences have diverged.

To assess whether the motif follows the exon or the subterminal sequence usually linked to it, the element was examined in a second, unnamed green alga found in duckweed and millet sequencing runs. This alga shared no detected insertion with AAM2, and only 34 of its 2,963 subterminal sequences resembled those in AAM2. Nevertheless, 63 of 512 element–host junctions lay beside the AAM2 motif of their assigned exon type, compared with a mean of 21.0 when exon labels were shuffled (Fig. 4). Most of these assignments were indirect, resting on subterminal or other sequence shared with related copies in this alga. However, the enrichment remained when exon and junction lay on the same long read or read pair (23 of 107 junctions, compared with 4.4 with shuffled labels). Of 15 exon types tested individually, 5 showed enrichment (uncorrected *P* < 0.01). For these five types, the AAM2 motif thus recurred although the subterminal sequence had diverged (Fig. 4), which argues against targeting by a long stretch of that sequence. For one of the five, support within the AAM2 species is mixed. One of this type’s three motifs lay beside only 1 of 38 insertions across both strains (0.5 expected), whereas the three combined lay beside 4 of 21 exon-bearing insertions in the AAM2 assembly (0.8 expected).

![Aligned mobile element ends of AAM2 and a second alga share exon type and, for five of 15 types, the host motif, although only 34 of 2,963 subterminal sequences resemble AAM2’s, and bars below show the motif beside 63 of 512 junctions and 23 of 107 same-read junctions, against 21.0 and 4.4 with exon labels shuffled.](figures/ev-secondalga-chart.svg)

**Fig. 4.** A second alga partly replicates alga AAM2’s association between a mobile element’s last-exon type and a flanking host motif. Above, 5 of 15 exon types show motif enrichment (uncorrected *P* < 0.01), although subterminal sequences, the DNA just inside element ends (left-pointing triangles), have diverged. Below, 63 of 512 second-alga element–host junctions lie beside their exon type’s AAM2 motif, compared with a mean of 21.0 with exon labels shuffled among junctions. Of the 107 junctions sharing a read or read pair with their exon, 23 lie beside the motif, compared with 4.4 with exon labels shuffled.

**Limitations.** The association could reflect shared descent or linked subterminal DNA rather than the exon itself. Only two of the five motif-enriched exon types stayed significant in a wider, nonredundant set of element–host junctions.

- **Data:** Second-alga short reads (D2); Second-alga long reads (D3)
- **Inputs:** Four duckweed short-read runs (SRR7548969, SRR7549002, SRR7548991 and SRR7548936) and one millet long-read run (SRR19634415) gave 3,461 junctions supported by at least two reads. Of these junctions, 512 could be assigned to an exon type that has a motif in AAM2.
- **Method:** Junctions were sampled from reads containing the element’s terminus, with the two ends of a copy counted separately. Direct assignments placed exon and junction on the same long read (98 junctions) or on the two reads of a short-read pair (9 junctions). Indirect assignments instead used 30-mers shared with read pairs encoding a single exon type, or type-specific subterminal 15-mers (the only route for 241 junctions). A subterminal sequence was counted as resembling those in AAM2 if it shared at least half of its 15-mers. Unchanged AAM2 motifs were scored against 2,000 shuffles of exon labels and three controls (reverse-complemented motifs and windows at 50–86 bp and 70–106 bp). The motifs, the controls and their limits were specified in advance, as was the test to separate exon from subterminal sequence. Junctions in the nonredundant set did not share any 40-mer.
- **Outputs:** Each exon type was scored for observed and expected matches, and each subterminal sequence was scored for the fraction of its 15-mers shared with AAM2.

### E4. Long reads from the second alga again link exon type to motif and suggest that the last exon encodes a separate protein module.

The motifs were further tested in accurate long reads, which place the last exon and the flanking DNA on one molecule. Of 126 exon-bearing insertions, 23 lay beside the AAM2 motif of their exon type, compared with a mean of 4.3 when exon labels were shuffled (Fig. 5a), and the motif favored the same strand as in AAM2. Some reads also spanned whole copies of 10–14 kb, revealing how the element is organized. These copies encode a protein-primed, Polinton-type DNA polymerase and, in most cases, a predicted cytosine-5 methyltransferase, but genes for a capsid, ATPase, integrase or known transposase were not found. The variable last exon belongs to another gene, which also encodes one of several predicted N-terminal domains. In separate RNA-seq data, two spliced transcripts joined such a domain to a last exon, and a wider survey of related algae found 13 of 21 exon types spliced in frame to an upstream coding exon. In the long reads, however, N-terminal domains and exon types combined freely rather than in fixed pairs (Fig. 5b). The last exon thus appears to encode a separate module, like the target recognition domains that move between methyltransferase genes in bacterial type III restriction-modification systems [7].

![Under two long reads that pair last exons with their host motifs, bars show 23 of 126 second-alga insertions beside the AAM2 motif of their exon type, against a mean of 4.3 with exon labels shuffled, while crossing lines pair N-terminal domains freely with last exons above a proposed two-part protein.](figures/ev-longreads-chart.svg)

**Fig. 5.** Long reads link a mobile element’s exon type (last-exon variant) to flanking host motifs. (a) Single reads from a second alga span the last exon and host DNA. Of 126 exon-bearing insertions, 23 lie beside the motif associated with their exon type in algal strain AAM2, compared with a mean of 4.3 with exon labels shuffled among insertions. (b) Predicted N-terminal domains and exon types combine freely among element copies, suggesting that the last exon encodes a separate protein module. Drawings show two of several domains and exon types.

**Limitations.** The exon could set the target of the element’s methyltransferase rather than guide insertion. Exon-less copies lay beside their motif about as often as exon-bearing ones, so the subterminal sequence could equally determine insertion sites.

- **Data:** Second-alga long reads (D3); Spliced transcripts (D5)
- **Inputs:** The millet long-read run (SRR19634415, filed as FL-cDNA but of genomic source) gave 126 exon-bearing insertions and 124 exon-less copies. The two transcripts came from RNA-seq runs SRR18233356 (Logan assembly, contig 15750) and SRR19134533. The wider survey used 20 RNA-seq runs containing unnamed related algae, 19 filed as plant samples and one as an alga (SRR18790656, SRR18790658, SRR11005134, SRR16889336, SRR16889338, SRR16961674, SRR16961679, SRR16961680, SRR21681985, SRR21681986, SRR21681991, ERR7681480, SRR8944223, SRR14140410, SRR14140431, SRR23117957, SRR3546769, SRR18233362, SRR10600341 and ERR3487413).
- **Method:** Each copy was reconstructed from a single long read, and its protein domains were assigned by amino acid motifs and by Foldseek searches of ESMFold2 models. Both strands of each flank were scored for the unchanged AAM2 motifs, with shuffled exon labels as the control. For exon-less copies, the motif was predicted from the subterminal sequence. Transcripts were searched for an open reading frame running from an N-terminal domain into a last exon.
- **Outputs:** Each copy was scored for length, gene content, N-terminal domain and exon type, and each insertion was scored for motif presence and strand.

## Validation

_None._

## Follow-ups

*If some last exons of an algal mobile element encode DNA-binding domains that guide insertion…*

### Q1. Do guided cutting and end joining let other DNA transposons spread without a transposase or integrase?

DNA transposons are classified by their insertion enzymes, so any that move without one could be overlooked. Polinton transposons of animals, fungi, and protists encode a DNA polymerase and an integrase [8], whereas the algal element has a similar polymerase but no detected integrase. Insertion junctions suggest that host repair seals copies into breaks near target motifs, much as *Arabidopsis* appears to capture *Agrobacterium* DNA at breaks [9]. Finding targeting domains in other integrase-free DNA transposons might reveal guided cutting with end-joining repair as a recurring transposition strategy.

### Q2. Has the element donated its DNA-binding exons to algal genes, creating new transcription factors?

New sequence-specific transcription factors need DNA-binding domains, and this element could offer several that already read different host motifs. The AP2 domain of plant transcription factors may derive from a mobile bacterial or viral endonuclease [10], and in primates a transposon became a host gene’s alternative last exon [11]. Because the algal exons combine freely with different upstream domains, one of these exons carried into a host intron might likewise be captured. Such fusions, if conserved, could show that specificities that evolved for insertion are reused to control transcription.

## Data sources

### D1. AAM2 genome assembly

Genome assembly deposited as *Chloromonas* sp. AAM2, source of 6,290 insertions

- [GCA_004335635.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004335635.1/)

### D2. Second-alga short reads

Duckweed sequencing runs containing an unnamed green alga

- [SRR7548969](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7548969)
- [SRR7549002](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7549002)
- [SRR7548991](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7548991)
- [SRR7548936](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7548936)

### D3. Second-alga long reads

Accurate long reads from a millet run containing whole element copies

- [SRR19634415](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19634415)

### D4. Sister-strain reads

Reads of a soil sister strain of AAM2 with 34 empty alleles

- [SRR25158396](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25158396)

### D5. Spliced transcripts

RNA reads with spliced transcripts joining N-terminal domain and last exon

- [SRR18233356](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18233356)
- [SRR19134533](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19134533)

## References

1. Faure et al. 2023, Molecular Cell. “Modularity and diversity of target selectors in Tn7 transposons.” Phylogenomic, structural and experimental work showed Tn7-like transposons modularly co-opt diverse target selectors, including CRISPR effectors and a recombinase-derived TnsF targeting *comM*, via a TniQ hub. [Link](https://doi.org/10.1016/j.molcel.2023.05.013)
2. Peters et al. 2017, Proceedings of the National Academy of Sciences. “Recruitment of CRISPR-Cas systems by Tn7-like transposons.” Phylogenetic analysis of CRISPR-carrying Tn7-like transposons indicated one ancestral type I-F capture and two type I-B captures, with spacers matching plasmids, phages, and adjacent chromosomal sequences. [Link](https://doi.org/10.1073/pnas.1709035114)
3. Zhu et al. 2003, Proceedings of the National Academy of Sciences. “Controlling integration specificity of a yeast retrotransposon.” Replacing the Ty5 integrase targeting domain with other peptide motifs redirected integration efficiently to DNA sites where the interacting protein partners were tethered. [Link](https://doi.org/10.1073/pnas.1036705100)
4. Shivram et al. 2011, Mobile Genetic Elements. “Targeting novel sites.” Showed that an R2-A clade element targeting a non-canonical site used N-terminal zinc fingers and Myb motifs, suggesting modified N-terminal DNA-binding domains enabled novel insertion targets. [Link](https://pubmed.ncbi.nlm.nih.gov/22479684/)
5. Stoddard 2014, Mobile DNA. “Homing endonucleases from mobile group I introns: discovery to genome engineering.” Reviewed homing endonucleases, describing I-TevI as a nuclease domain tethered to a DNA-binding region, requiring a CNNNG motif for cleavage, and usable in place of FokI in fusions. [Link](https://doi.org/10.1186/1759-8753-5-7)
6. Sizova et al. 2021, G3: Genes, Genomes, Genetics. “*Chlamydomonas* POLQ is necessary for CRISPR/Cas9-mediated gene targeting.” CRISPR-generated *polQ*, *ku80*, and *ku70* mutants of *Chlamydomonas reinhardtii* were compared, and *POLQ* loss reduced random plasmid integration to residual levels while KU deficiency did not. [Link](https://doi.org/10.1093/g3journal/jkab114)
7. Furuta & Kobayashi 2012, Nucleic Acids Research. “Movement of DNA sequence recognition domains between non-orthologous proteins.” Comparing Type III restriction-modification systems across *Helicobacter pylori* genomes showed target recognition domains moving between non-orthologous methyltransferase genes, likely through homologous recombination at conserved motifs. [Link](https://doi.org/10.1093/nar/gks681)
8. Kapitonov and Jurka 2006, Proceedings of the National Academy of Sciences. “Self-synthesizing DNA transposons in eukaryotes.” Polintons of protists, fungi, and animals were characterized by a protein-primed DNA polymerase, a retroviral-type integrase, and 6-bp target-site duplications. [Link](https://doi.org/10.1073/pnas.0600833103)
9. Kregten et al. 2016, Nature Plants. “T-DNA integration in plants results from polymerase-θ-mediated DNA repair.” In *Arabidopsis thaliana*, integration of *Agrobacterium* T-DNA depended on the host repair enzyme polymerase theta, and junction sequences indicated that integration occurred mainly by capture at genomic breaks. [Link](https://doi.org/10.1038/nplants.2016.164)
10. Magnani et al. 2004, The Plant Cell. “From Endonucleases to Transcription Factors: Evolution of the AP2 DNA Binding Domain in Plants.” Homologs of the plant AP2 domain were found in predicted endonucleases of a cyanobacterium, a ciliate, and phages, suggesting that plants may have acquired it by horizontal transfer. [Link](https://doi.org/10.1105/tpc.104.023135)
11. Pavelitz et al. 2013, Mobile DNA. “PGBD5: a neural-specific intron-containing piggyBac transposase domesticated over 500 million years ago and conserved from cephalochordates to humans.” A *piggyBac* element inserted in the primate *CSB* gene over 43 million years ago was described as an alternative last exon, yielding a conserved fusion protein. [Link](https://doi.org/10.1186/1759-8753-4-23)

## Related conjectures

- [133. Some mobile genes in marine plankton may partly encode their own insertion sites in TAL-like repeats](../../02-gene-editors/133-tal-like-repeats-in-plankton-mobile-genes/conjecture.md)
- [21. Treble-clef zinc fingers of some bacterial genomic islands may read insertion sites segment by segment](../../02-gene-editors/021-zinc-fingers-of-genomic-islands/conjecture.md)
- [201. Some archaeal mobile elements may encode guide RNAs that direct TasR to their empty insertion sites](../../02-gene-editors/201-archaeal-tasr-elements/conjecture.md)
- [230. Some IS1380 transposons may use their own RNA to guide a DDE transposase to tRNA genes](../../02-gene-editors/230-trna-matching-transposon-tail/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). A green algal mobile element may target different DNA motifs depending on its last exon (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/134

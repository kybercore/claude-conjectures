---
id: 321
title: "Telomerase protein and RNA genes may travel together on mobile elements and help build host telomeres"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Eukaryotic viruses", "Protists and algae", "Fungi", "Chromosome biology", "Mobile elements", "Horizontal transfer", "Gene evolution", "Mobile genetic elements", "Horizontal gene transfer", "Gene gain and loss", "Chromosomes", "Gene transfer", "Transposons", "Retroelements", "DNA viruses", "Genome evolution", "Telomerase", "Mobile DNA", "Microbes", "Evolution", "Genes and RNA", "Genomes", "DNA reads", "RNA reads"]
related: [141, 117, 239, 247]
version: 1
released_at: "2026-12-17T16:22:14Z"
source: "https://conjectures.claude.com/genome-gazing/321"
---

# 321. Telomerase protein and RNA genes may travel together on mobile elements and help build host telomeres

## Teaser

Telomeres of some farmed morels and one red seaweed plant contain variant sequences that match the predicted telomerase RNA of a mobile element.

## Significance if true

Telomerase maintains the ends of most eukaryotic chromosomes by copying an RNA template into telomere repeats. The genes for its catalytic protein and its RNA are regarded as fixed parts of the cell’s genome. If the conjecture is correct, they would also travel as a pair on transposons, viruses, and plasmid-like DNA. Such selfish DNA could then help build its host’s telomeres. A central enzyme of chromosome maintenance would thus not belong to cells alone.

## Summary

Some retroelements are known to maintain chromosome ends [1] or attach to them [2][3], and Marek’s disease virus encodes a telomerase template RNA [4]. Telomerase reverse transcriptase (TERT), however, is considered a cellular enzyme [5] of ancient origin [6][7]. Genomes and metagenomes now reveal TERT paired with a predicted template RNA gene on six fungal transposons, on plasmid-like DNA of amoebae, and in some mirusviruses, which infect protists [8] (Fig. 1a). Sequence comparisons indicate several horizontal transfers: one transposon’s TERT, for example, differs between two fungal genera by only 0.12 synonymous substitutions per site, compared with a median of 1.58 for exons of core genes (Fig. 1b). Moreover, the telomeres of some farmed morels and one red seaweed plant contain variant sequences that match a mobile element’s predicted RNA (Fig. 1c). The two telomerase genes may thus travel as a pair, crossing repeatedly between cells and mobile elements and letting these elements help build host telomeres.

![A cell keeps its two telomerase genes on its chromosomes, while a fungal transposon, a mirusvirus and a plasmid-like DNA each carry TERT and a predicted RNA gene, whose enzyme may add repeats to a host telomere, above bars showing that one transposon TERT diverged far less than core genes and that a carrier morel has far more telomeric T runs than a noncarrier.](figures/figure.svg)

**Fig. 1.** The two telomerase genes may travel together on mobile elements and help build host telomeres. (a) Cells encode telomerase reverse transcriptase (TERT) and its template RNA on chromosomes, and some mobile elements (six fungal transposons, some mirusvirus lineages, and plasmid-like DNA of amoebae) pair TERT (orange) with a predicted template RNA gene (light orange). Dashes mark proposed features, including gene transfer (paired arrows). (b) Between fungi of two genera, *Kretzschmaria deusta* and Xylariaceae sp., a transposon’s TERT (one gene) differs by 0.12 synonymous substitutions per site, suggesting horizontal transfer. The core-gene control (median of 172 exons) differs by 1.58, the divergence expected under vertical inheritance. (c) In the morel *Morchella importuna*, copying a transposon's predicted RNA could leave runs of three or more T (T-run variants) at junctions between telomere repeats. These matching variants occur at 108 of 359,928 junctions (30 per 100,000) in a strain carrying the transposon, compared with 5 of 637,028 (0.8 per 100,000) in a control strain without it. Other carriers gave mixed results.

## Outcome

_None._

## Evidence

### E1. Fungal genome assemblies reveal six transposons that carry both TERT and a predicted template RNA gene, and indicate that one such TERT crossed between genera.

A reanalysis of the *Kretzschmaria deusta* IL1129 genome [9] found an extra TERT gene 0.5 kb from a predicted template RNA gene, both on a 104-kb Starship (a giant fungal transposon). Such gene pairs also lie on three transposons in *Xylaria* and *Rhizophagus* (in *R. irregularis*, the predicted RNA gene lies about 15 kb from TERT and is barely transcribed), and on two Starships in the morels *Morchella importuna* and *M. tomentosa* (Fig. 2a). In one RNA-seq sample of each morel, the Starship TERT yielded more reads than the host TERT did. The six transposons trace back to four separate captures of TERT, and several show signs of movement. The sites occupied by the *K. deusta* and morel Starships are empty in related strains or species, as expected for insertions. Moreover, the *K. deusta* pair recurs on a related Starship in a fungus of another genus, Xylariaceae sp. FL1651. If the two fungi had inherited this pair vertically, it should have diverged about as much as their core genes. Instead, the Starship TERTs differ by only 0.12 synonymous substitutions per site, compared with a median of 1.58 for core-gene exons, indicating horizontal transfer (Fig. 2b). Similarly, the morels *M. importuna* and *M. kakiicolor* differ by 6–10% at the host template RNA locus but are 99.8% identical in the Starship TERT gene, suggesting a recent transfer.

![Six transposons in Kretzschmaria, Xylaria, Rhizophagus and Morchella each carry TERT and a predicted template RNA gene, and bars show that between two fungal genera the transposon TERT diverged far less (0.12 synonymous substitutions per site) than the core genes (1.58), which set the value expected if it were inherited.](figures/ev-transposons-chart.svg)

**Fig. 2.** Six fungal transposons carry genes for telomerase reverse transcriptase (TERT) and a predicted template RNA, and one TERT likely crossed between genera. (a) Each map shows one transposon, with triangles marking its ends (inferred in *X. curta*). (b) *Kretzschmaria deusta* and Xylariaceae sp. FL1651 carry both genes on related giant transposons called Starships (RNA genes not shown). The two transposon TERTs differ by only 0.12 synonymous substitutions per site, whereas the core genes of these fungi differ by 1.58 (median of 172 exons). This core-gene control sets the divergence expected under vertical inheritance (dashed bar).

**Limitations.** The gene pairs, untested for enzyme activity, could be decaying transposon cargo, because some are disrupted or untranscribed. The *K. deusta* predicted RNA lacks a key helix and is absent beside related TERTs in five genomes.

- **Data:** GenBank; JGI fungal genomes; Pfam
- **Inputs:** The search covered 15,572 GenBank and JGI assemblies of fungi and protists and used Pfam profiles PF11917 and PF12009. *K. deusta* IL1129 (JAJNNX010000013.1:918,081-1,022,300) was compared with strains DSM 104547 and CBS 826.72 and with Xylariaceae sp. FL1651. Other inputs were five chromosome-level *Rhizophagus irregularis* genomes; 20 *Morchella* assemblies with their reads; RNA-seq datasets SRR5487664, SRR10843720, and SRR10914841; and the Nanopore, Illumina, and RNA-seq reads of one *M. tomentosa* sample.
- **Method:** Extra TERT genes were identified by profile searches and spliced alignment. RNA genes were scored by the similarity of the sequence flanking the template, with other template-like sequences and shuffled sequences as controls. Transposon ends were defined by comparison with sister strains and checked in raw reads, except in *Xylaria curta*, where they were inferred. The presence of TERT on both *K. deusta* Starship copies was inferred from read depth, and combining the flanks of different copies was exploratory. The *M. importuna* Starship was scaffolded with mate pairs. TERT reads were counted over all coding exons in *M. tomentosa* (one unstranded library) and over the whole mRNA in *M. importuna* (sense reads). The five tests for a benefit examined host TERT mRNA, telomere length, new chromosome ends, inheritance in a cross, and dosage in farm soils.
- **Outputs:** The analysis gave the ends and the filled or empty sites of each transposon, and the synonymous divergence and RNA-seq read count of each gene.

### E2. Metagenome assemblies show that at least 35 lineages of mirusviruses or virus-like DNA also carry TERT, often beside a predicted template RNA gene.

An earlier survey of mirusviruses annotated two TERT genes [8]. Here, templates were sought near TERT in 17 mirusvirus lineages and in 12 lineages that had only virus-like neighboring genes. Of these 29 lineages, 21 had a predicted template. Twenty of the templates lay just upstream of TERT or around its stop codon, where fewer than 0.4 templates would be expected by chance if the lineages were unrelated. The lineages are related, however, as these 20 templates occur in only two arrangements, each largely on one branch of the TERT tree. One sewage mirusvirus, linked to an amoeba by Hi-C contacts, was examined for signs that its template is used, and RNA-seq showed that this template is transcribed. Moreover, broken viral DNA was sometimes healed with new telomeres, whose first nucleotides can reveal which kind of RNA was copied. At 22 of 55 healed breaks, the telomere began with GG directly after a C, as it would if copied from the viral template boundary. By contrast, the amoeba’s own template RNA would leave this C-GG signature at only 1–4 breaks if it were optimally base-paired with each broken end. Finally, phylogenetic trees group the viral TERTs with this amoeba’s TERT, pointing to exchanges with cells. The best trees require five or six transfers, but their direction is unresolved: viruses could have captured TERT repeatedly, or captured it once and returned it to cells.

**Limitations.** Apparent viral TERT-template pairs could be host DNA, chance matches or inactive. The C-GG signature could come from other RNAs, including the amoeba’s, and was not significantly enriched over controls in independent data.

- **Data:** JGI metagenomes; ENA/SRA sequencing reads; Pfam
- **Inputs:** The searches covered 85,875 metagenome assemblies (30.7 Tb) from JGI, ENA, and SRA, including Ga0558717_00177, ERR17627261, ERR17627255, and ERR17627354. The queries were known TERTs and 8,820 largely eukaryote-specific protein families chosen with a custom program, and Pfam (PF12009 and PF00078) and EukProt were also used. Reads came from SRA long-read, short-read, RNA-seq, and Hi-C datasets, including SRR31006961, SRR13867567 and Hi-C studies SRP589866 and SRP603006, and from 1,058 short-read and 19 HiFi datasets of sludge and sewage.
- **Method:** TERTs found by profile and DIAMOND searches were grouped into lineages at about 90% identity. A lineage was assigned to mirusviruses if it shared a contig with a core mirusvirus gene or came from a virus fraction (one sorted droplet containing several genomes). To test for a host origin, the sequencing depth of TERT was compared with that of all eukaryotic 18S rDNA in the same dataset. Genes on 542 mirusvirus contigs gave the chance rate of templates, and the second search required 11 or more template nucleotides within windows specified in advance. Reads were mapped with minimap2, and the sewage virus’s template RNA was counted in four strand-specific datasets. Each template RNA was aligned to each broken 3′ end to predict the first added nucleotides. The C-GG signature was exploratory and was retested in data not used to define it, with breaks in plasmid-like DNA as the control. Trees were built with IQ-TREE (LG and mixture models, 54–217 sequences).
- **Outputs:** The analysis gave 35 lineages (21 mirusvirus and 14 virus-like), the position and strand of each template, Hi-C contacts, the first nucleotides of each new telomere, and the support for each tree branch.

### E3. Sludge sequencing reads reveal similar gene pairs on plasmid-like DNAs of amoebae, and one such DNA has telomere repeats that match its predicted template.

Long reads from sewage sludge assembled into three DNAs (60, 77, and 108 kb) associated with an uncultured amoeba of the order Himatismenida. Each carries TERT beside a predicted template RNA gene (Fig. 3a) and also encodes a replication enzyme (a primase–helicase). Unlike viruses, these DNAs lack capsid and packaging genes, and like plasmids, they are dispensable: each is missing from some samples that contain the amoeba. The 108-kb DNA is nevertheless linked to this amoeba by Hi-C, making 12% of its distant contacts with the amoeba’s single-copy DNA, compared with 0 of 12,472 random control reads. A related amoeba has three more gene pairs on one linear DNA, and the phylogenetic tree of TERT implies that such pairs have moved between viruses and plasmid-like DNA at least four times. In the first amoeba, the 108-kb DNA maps as a circle in some samples but ends in a telomere in others (Fig. 3a). Its template specifies TTAGGGG, a repeat that would stand out if copied because it is rare in amoeba telomeres (10 of 2,058 repeats). Two telomeres on this DNA were indeed rich in TTAGGGG, which formed the first two complete repeats of one telomere and 3 of the first 5 repeats of the other (Fig. 3b).

![Maps of three plasmid-like DNAs (60, 77 and 108 kb) each show TERT beside a predicted template RNA gene, and bars show that TTAGGGG makes up 2 of the first 5, 3 of the first 5 and only 1 of 5 repeats in three telomeres of the 108-kb DNA, whose predicted template specifies it, against 10 of 2,058 repeats in amoeba telomeres.](figures/ev-plasmids-chart.svg)

**Fig. 3.** One plasmid-like DNA has telomere repeats that match its predicted template. (a) Three amoeba-associated DNAs each encode telomerase reverse transcriptase (TERT) and a predicted template RNA. The 108-kb DNA, whose template specifies TTAGGGG, ends in a telomere in some samples. Dashed lines mark predictions. (b) In three telomeres on this DNA, TTAGGGG forms 2 of the first 5 repeats (40%), 3 of the first 5 (60%), and 1 of 5 (20%), compared with 10 of 2,058 repeats (0.5%) in the amoeba’s own telomeres (control).

**Limitations.** Some of these DNAs could be chromosomal, because independent replication has not been shown. The template match rests on two telomeres, whereas the amoeba’s own template roughly predicted how 33 telomeres on plasmid-like DNA begin.

- **Data:** SRA sludge sequencing reads; ENA Nanopore reads; DDBJ short reads
- **Inputs:** Long reads came from ten sludge datasets from Madison and two from Los Angeles, and Nanopore reads came from Singapore (ERR14672547). Short reads came from Alabama, Sapporo (DRR438532), Miami, and Changchun. The analysis also used reactor series PRJNA953649 (SRR24111737, SRR24111731, SRR24111730) and PRJNA634463, and Hi-C libraries of studies SRP589866 and SRP603006, including SRR33827480.
- **Method:** Overlapping long reads were assembled into maps, and viral genes were sought with capsid, portal, terminase, and polymerase profiles validated on whole viruses. Fragments that ended in telomere repeats were counted against those that continued through the same position. A custom program compared the first nucleotides of each new telomere with each RNA, using random ends as controls. Two tests of whether an RNA prefers its own element were specified in advance. Amoeba telomeres were tested for signatures of the mobile elements’ RNAs (17,292 repeat junctions) and for an excess of TTAGGGG where the 108-kb DNA was abundant. Trees were built with IQ-TREE from three separate alignments.
- **Outputs:** The analysis gave circular or telomere-ended maps of the plasmid-like DNAs, their Hi-C contacts, the repeat sequence at each end, and the support for each tree branch.

### E4. DNA reads show that some farmed morels and one red seaweed plant have telomere sequences that match the predicted RNAs of their mobile elements.

Telomeres of the farmed morel *Morchella importuna* were searched for traces of its Starship transposon’s predicted RNA. This RNA specifies the same repeat as the host template RNA but has seven U instead of two at its template boundary. Copying past this boundary would therefore leave runs of three or more T (T runs) between repeats of the C-rich strand (Fig. 4a). In reanalyzed reads [10] from a strain carrying the Starship, T runs occurred at 108 of 359,928 repeat junctions, compared with 5 of 637,028 in a noncarrier. They also occurred in a related carrier and in a reanalyzed cross [11] (the carrier parent and one offspring pool), but were not found in 12 further noncarriers. In a separate count of reads, runs of four or more T between full repeats occurred in 72 reads in six carrier datasets, compared with 84,624 read pairs with a plain junction. In 375 datasets without the gene pair, no read had such a run, compared with 3,683,378 with a plain junction. In the red seaweed *Gracilaria gracilis*, a predicted RNA encoded with TERT on a 239-kb telomeric element would change the repeat itself, from TTTAGGGG to AATTAGGGGGG. In a plant with six copies of the element, this variant was the terminal repeat in 125 of 150 long-read molecules that reached a chromosome end (Fig. 4b). A separate blind recount gave 111 of 130, compared with 2 of 180 in a plant with no copies of the element. Together, these matches suggest that a mobile element’s RNA can be copied into host telomeres, as was inferred indirectly for an experimentally mutated RNA of Marek’s disease virus [12].

![Below drawings of each predicted RNA and the telomere sequence it would leave, bars show T runs at 108 of 359,928 telomere repeat junctions in a morel with the transposon against 5 of 637,028 in one without, and a variant repeat ending 125 of 150 molecules in a seaweed plant with six element copies. A separate count gave 2 of 180 in a plant with none, against 111 of 130 in the carrier.](figures/ev-telomeres-chart.svg)

**Fig. 4.** Telomeres of some farmed morels and one seaweed plant match their mobile elements’ predicted RNAs. (a) In *Morchella importuna*, copying past the Starship transposon RNA’s template boundary would leave three or more Ts (a T run) between telomere repeats. T runs occur at 0.030% of repeat junctions in a Starship carrier, compared with 0.0008% in a noncarrier control. Other carriers gave mixed results. (b) In *Gracilaria gracilis*, the element’s RNA specifies a variant repeat. This variant ends 83.3% of chromosome-end molecules in a plant with six element copies. A separate count gave 1.1% in a noncarrier control, compared with 111 of 130 in the carrier. Scales differ between panels.

**Limitations.** The matching telomere sequences could instead come from strain-specific variation or a duplicated host template RNA gene [13]. Starship-carrying morels in farm soils yielded only 7 reads with T runs where 14–39 were expected.

- **Data:** SRA sequencing reads; GenBank genome assembly
- **Inputs:** *M. importuna* data comprised carrier strain SCYDJ1-A1 (SRR4136318, SRR4136319), six datasets of noncarrier line M04, assembly GCA_003444635.2, the parents and two offspring pools of one cross (PRJNA797544), and one carrier (SRR16686494) and 12 noncarriers from PRJNA776981. Further morel reads came from farm soils (PRJNA1074413) and *M. tomentosa*. *G. gracilis* data comprised long reads of two plants and short reads of four (PRJNA936482).
- **Method:** For the main count, a custom program tallied repeat junctions on both strands of morel reads with at least seven telomere repeats, ignoring base qualities. A T run was scored when three or more T lay between C and AACCC. The cross, whose offspring pools had 1.25 and 0.48 copies of the gene pair per genome, was counted blind and without PCR duplicates. The farm-soil count covered all reads, and its expected range came from the rates of different carriers. In *G. gracilis*, long-read molecules (sequencing passes merged) that reached a chromosome end were scored for their terminal repeat, in two separate counts.
- **Outputs:** The analysis gave the number of T runs per repeat junction in each morel sample and the terminal repeat sequence of each long-read *G. gracilis* molecule.

## Validation

_None._

## Follow-ups

*If telomerase genes travel as a pair on transposons, viruses, and plasmid-like DNA…*

### Q1. Do some mirusvirus telomerases use their own messenger RNA as the template, as retrotransposons do?

A telomerase without a separate RNA would blur the line between chromosome maintenance and selfish replication. Most predicted mirusvirus templates lie just upstream of *TERT* or around its stop codon and, if on the same strand, might share its transcript. Similarly, telomeric *Penelope*-like retrotransposons, telomerase relatives in rotifers and other eukaryotes, often carry telomere repeats near their 3′ ends [3], and human LINE-1 retrotransposons mainly mobilize their own RNA [14]. An answer could reveal a telomerase that moves between hosts as a single gene.

### Q2. Can a mobile telomerase drive host proteins such as POT1 to adapt to a new repeat?

Some new telomere repeats poorly fit the proteins that protect them, so it is puzzling how such changes persist. One human variant repeat weakens binding of the telomere protein POT1 [15], whereas budding yeasts may have adapted to divergent repeats through duplicated or flexible proteins [16]. A mobile element that adds variant repeats, as proposed in the seaweed *Gracilaria*, could force such adaptation by spreading even when harmful. Changes in host proteins after the element’s arrival could show that selfish DNA helps drive telomere evolution.

## Data sources

### D1. Mirusvirus metagenome contigs

Metagenome assemblies and runs holding mirusvirus and virus-like TERT genes (Ga0558717_00177 (JGI IMG/M metagenome scaffold))

- [ERR17627261](https://www.ebi.ac.uk/ena/browser/view/ERR17627261)
- [ERR17627255](https://www.ebi.ac.uk/ena/browser/view/ERR17627255)
- [ERR17627354](https://www.ebi.ac.uk/ena/browser/view/ERR17627354)
- [SRR37381729](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37381729)
- [SRR33835406](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33835406)
- [SRR37324413](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37324413)
- [SRR31639537](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31639537)
- [SRR40570711](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40570711)
- [SRR13867567](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13867567)
- [SRR31006961](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31006961)

### D2. Sludge amoeba runs

Long-read, short-read, and Hi-C runs of sludge, wastewater, digesters, soil reactors, and a cyanobacterial culture with amoeba plasmid-type DNA carrying TERT

- [SRR33827480](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33827480)
- [SRR24111737](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24111737)
- [SRR24111731](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24111731)
- [SRR24111730](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24111730)
- [DRR438532](https://www.ncbi.nlm.nih.gov/sra/?term=DRR438532)
- [ERR14672547](https://www.ebi.ac.uk/ena/browser/view/ERR14672547)
- [SRR9658118](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9658118)
- [PRJNA953649](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA953649)
- [PRJNA634463](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA634463)
- [PRJNA1146781](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1146781)
- [PRJNA1292832](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1292832)

### D3. Fungal transposon genomes

Genome assembly and RNA runs of *Kretzschmaria deusta* and Xylariaceae strains with a TERT-carrying Starship, and a *Rhizophagus irregularis* sequence with a TERT-carrying transposon

- [GCA_023159155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_023159155.1/)
- [JAJNNX010000013.1](https://www.ncbi.nlm.nih.gov/nuccore/JAJNNX010000013.1)
- [CP080838.1](https://www.ncbi.nlm.nih.gov/nuccore/CP080838.1)
- [SRR10843720](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10843720)
- [SRR10914841](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10914841)

### D4. Farmed morel runs

DNA and RNA runs and a genome assembly of *Morchella importuna* carriers, noncarriers, a cross, and farm soils

- [SRR4136318](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136318)
- [SRR4136319](https://www.ncbi.nlm.nih.gov/sra/?term=SRR4136319)
- [SRR5487664](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5487664)
- [PRJNA797544](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA797544)
- [SRR17634835](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17634835)
- [SRR17634836](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17634836)
- [SRR17634837](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17634837)
- [PRJNA776981](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA776981)
- [SRR16686494](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16686494)
- [SRR16686492](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16686492)
- [PRJNA1074413](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1074413)
- [GCA_003444635.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003444635.2/)

### D5. Red seaweed runs

DNA reads of four field individuals of *Gracilaria gracilis*

- [PRJNA936482](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA936482)

### D6. Pfam protein families

Telomerase, reverse transcriptase, and Starship recombinase (DUF3435) domain families used as search profiles

- [PF12009](https://www.ebi.ac.uk/interpro/entry/pfam/PF12009/)
- [PF00078](https://www.ebi.ac.uk/interpro/entry/pfam/PF00078/)
- [PF11917](https://www.ebi.ac.uk/interpro/entry/pfam/PF11917/)

## References

1. Pardue & DeBaryshe 2011, Proceedings of the National Academy of Sciences. “Retrotransposons that maintain chromosome ends.” This review described how *Drosophila*, lacking telomerase, maintained chromosome ends with three telomere-specific retrotransposons forming head-to-tail arrays analogous to telomerase repeats. [Link](https://doi.org/10.1073/pnas.1100278108)
2. Arkhipova et al. 2017, Molecular Biology and Evolution. “Giant Reverse Transcriptase-Encoding Transposable Elements at Telomeres.” Described Terminons, giant retroelements with Penelope-like Athena reverse transcriptases that attach to G-rich telomeric overhangs at chromosome ends, with units exceeding 40 kb. [Link](https://doi.org/10.1093/molbev/msx159)
3. Gladyshev & Arkhipova 2007, Proceedings of the National Academy of Sciences. “Telomere-associated endonuclease-deficient Penelope-like retroelements in diverse eukaryotes.” Found Penelope-like retroelements lacking the endonuclease domain at telomeres in bdelloid rotifers, basidiomycete fungi, stramenopiles and plants, and proposed that they may descend from a link between early retroelements and telomerases. [Link](https://doi.org/10.1073/pnas.0702741104)
4. Fragnet et al. 2003, Journal of Virology. “The RNA Subunit of Telomerase Is Encoded by Marek's Disease Virus.” Identified a telomerase RNA gene (vTR) in oncogenic Marek’s disease virus genomes that appeared to reconstitute telomerase activity in mouse cells lacking telomerase RNA by interacting with the cells’ telomerase protein. [Link](https://doi.org/10.1128/jvi.77.10.5985-5996.2003)
5. Gladyshev & Arkhipova 2011, Proceedings of the National Academy of Sciences. “A widespread class of reverse transcriptase-related cellular genes.” Described *rvt*, single-copy RT-related cellular genes, noting telomerases were previously the only notable RT-like enzymes with a host function rather than retrotransposon or viral origin. [Link](https://doi.org/10.1073/pnas.1100266108)
6. Nakamura & Cech 1998, Cell. “Reversing Time: Origin of Telomerase.” Addressed the evolutionary origin of telomerase in a Cell essay titled "Reversing time." [Link](https://doi.org/10.1016/s0092-8674%2800%2981123-x)
7. Tang et al. 2025, bioRxiv. “Antiviral reverse transcriptases reveal the evolutionary origin of telomerase.” Phylogenetic, structural, and mechanistic analyses placed telomerase reverse transcriptase within a clade of bacterial antiviral reverse transcriptases including DRT10, implying telomerase arose in bacteria. [Link](https://doi.org/10.1101/2025.10.16.682844)
8. Medvedeva et al. 2025, Nature Microbiology. “Widespread and intron-rich mirusviruses are predicted to reproduce in nuclei of unicellular eukaryotes.” Characterized 1,257 mirusvirus genomes and found intron-rich *Okeanovirales* and *Styxvirales* lacking replication and transcription genes, implying reproduction in host nuclei of unicellular eukaryotes. [Link](https://doi.org/10.1038/s41564-025-02190-6)
9. Franco et al. 2022, New Phytologist. “Ecological generalism drives hyperdiversity of secondary metabolite gene clusters in xylarialean endophytes.” Sequenced 88 new Xylariales genomes among 96 analyzed and found Xylariaceae genomes carried more secondary metabolite gene clusters, duplications, and horizontal transfers than Hypoxylaceae. [Link](https://doi.org/10.1111/nph.17873)
10. Tan et al. 2019, Environmental Microbiology. “Multi‐omic analyses of exogenous nutrient bag decomposition by the black morel *Morchella importuna* reveal sustained carbon acquisition and transferring.” The genome of cultivable *Morchella importuna* strain SCYDJ1-A1 was sequenced, and its secreted CAZymes were shown to drive nutrient bag decomposition and carbon acquisition. [Link](https://doi.org/10.1111/1462-2920.14741)
11. Chai et al. 2022, Frontiers in Microbiology. “Characterization of Vegetative Incompatibility in *Morchella importuna* and Location of the Related-Genes by Bulk Segregant Analysis.” Studied vegetative incompatibility in *Morchella importuna* and sequenced the parents and pooled offspring of a cross (PRJNA797544). [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8940278/)
12. Kaufer et al. 2011, PLoS Pathogens. “Herpesvirus Telomerase RNA (vTR) with a Mutated Template Sequence Abrogates Herpesvirus-Induced Lymphomagenesis.” Mutating the template of Marek’s disease virus telomerase RNA abolished lymphomas in chickens, which the authors surmised resulted from mutant repeats being incorporated into host telomeres. [Link](https://doi.org/10.1371/journal.ppat.1002333)
13. Kumawat et al. 2025, PLoS Genetics. “Monkeyflower (*Mimulus*) uncovers the evolutionary basis of the eukaryote telomere sequence variation.” Showed that telomerase of one *Mimulus* species uses two divergent telomerase RNA paralogs, giving mixed telomere repeats, and proposed transposition-mediated duplication of the RNA gene. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12169523/)
14. Wei et al. 2001, Molecular and Cellular Biology. “Human L1 Retrotransposition: cis Preference versus trans Complementation.” In cultured human cells, proteins of the LINE-1 retrotransposon predominantly mobilized the RNA that encoded them, and they acted on other RNAs at much lower levels. [Link](https://doi.org/10.1128/mcb.21.4.1429-1439.2001)
15. Hinchie et al. 2024, Nature Communications. “A persistent variant telomere sequence in a human pedigree.” An inherited variant of the human telomerase template produced a noncanonical repeat that was readily incorporated into chromosomes but decreased binding of the telomere protein POT1. [Link](https://doi.org/10.1038/s41467-024-49072-9)
16. Steinberg-Neifach and Lue 2015, Frontiers in Genetics. “Telomere DNA recognition in Saccharomycotina yeast: potential lessons for the co-evolution of ssDNA and dsDNA-binding proteins and their target sites.” Data from budding yeasts suggested three possible ways for telomere proteins to recognize highly divergent repeats: protein duplication, combinatorial recognition, and flexible DNA-binding surfaces. [Link](https://doi.org/10.3389/fgene.2015.00162)

## Related conjectures

- [141. Some ciliate LINE retrotransposons may cleave off telomere-capped chromosome ends to prime reverse transcription](../../06-mobile-dna/141-chromosome-end-snatching/conjecture.md)
- [117. Fungal helicases encoded near chromosome ends may also contain the fold of tyrosine recombinases](../../05-genome-rearrangement/117-recombinase-like-domain-in-fungal-helicases/conjecture.md)
- [239. Some root bacteria may use T-DNAs tipped with telomere repeats to transform fungi in nature](../../06-mobile-dna/239-telomere-tipped-t-dnas-in-root-bacteria/conjecture.md)
- [247. Some cyanobacteria may harbor small hairpin-ended DNAs encoding both a DNA polymerase and a telomere resolvase](../../06-mobile-dna/247-small-linear-dnas-in-cyanobacteria/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Telomerase protein and RNA genes may travel together on mobile elements and help build host telomeres (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/321

---
id: 187
title: "A bacterial group II intron may join surface-protein exons transcribed from distant chromosomal sites"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Bacteria", "RNA processing", "Mobile elements", "Splicing and RNA processing", "Mobile genetic elements", "Trans-splicing", "Introns and inteins", "Ribozymes", "Microbiology", "RNA biology", "group II intron", "trans-splicing", "surface-protein gene", "Brevibacillus borstelensis strains (Bacillota)", "Microbes", "Genes and RNA", "RNA reads", "DNA reads", "Genomes"]
related: [260, 83, 226, 297]
version: 1
released_at: "2026-12-17T16:20:51Z"
source: "https://conjectures.claude.com/genome-gazing/187"
---

# 187. A bacterial group II intron may join surface-protein exons transcribed from distant chromosomal sites

## Teaser

Some RNA-seq reads from a predicted surface-protein gene continue into an exon that, in related strains, lies over a megabase from the gene.

## Significance if true

Group II introns are catalytic RNAs that normally join two exons of the same transcript. In plant organelles, some instead join exons from separate transcripts, a reaction called trans-splicing. If the conjecture is correct, a trans-splicing intron in *Brevibacillus borstelensis* would be a natural example in bacteria, giving a predicted surface protein an alternative C terminus. The new terminus could change how the protein is anchored or what it presents to phages. More broadly, trans-splicing would let distant parts of a bacterial chromosome encode one protein.

## Summary

In organelles, most trans-splicing group II introns assemble from two separately transcribed halves [1]. In *Lactococcus*, engineered split introns trans-splice [2], and an intact intron can join separate mRNAs [3]. Trans-splicing was proposed for a maturase-less *Clostridium tetani* intron that self-splices [4] and joins its 5′ exon to any of four nearby exons [5][6]; partial copies in other Bacillota were interpreted as inactivated remnants [5]. RNA-seq data from *Brevibacillus borstelensis* now reveal a junction between the 5′ exon of another maturase-less intron and a far exon, which lies over a megabase away in related strains. In one cold-shocked culture, 87 RNA fragments contained these exons joined exactly and in frame, compared with none at control sites shifted by two nucleotides. The junction recurred in bacterial RNA from maize-root and corn-silage samples but was not found in DNA from related strains. Moreover, the far exon follows an extra copy of the intron’s 3′ half, and read pairs almost never placed this exon on the same RNA as the 5′ half. The intron may therefore trans-splice, capturing the far exon from a separate transcript (Fig. 1a, b).

![A usual group II intron joins two exons of one RNA, whereas the Brevibacillus borstelensis intron may join its 5′ exon to a far exon from a second RNA, with charts showing 87 exact RNA junctions against none at control sites, and no fragments linking the far exon to the intron’s 5′ half in a maize-root library.](figures/figure.svg)

**Fig. 1.** A *Brevibacillus borstelensis* group II intron may join exons from separate RNAs (trans-splicing). (a) Group II introns usually join exons within one RNA (left). Here, a second RNA could dock and supply the intron’s 3′ half and the far exon, which lies over a megabase away in six of eight related genomes. The joined mRNA was seen in three studies. Dashes mark proposed or expected features, and RNA folds are generic and not to scale. (b) In one cold-shocked culture, 87 RNA fragments contained the 5′ and far exons joined exactly at the splice sites, compared with none at control sites shifted by two nucleotides. (c) In one library from maize-root bacteria, 261 fragments linked the intron’s 5′ half to the adjacent exon, which directly follows the intron and serves as the control. None linked this half to the far exon, although about 128 were expected if both lay on one RNA. The culture gave one such fragment, compared with roughly 325 expected (not plotted).

## Outcome

_None._

## Evidence

### E1. RNA-seq data from three studies contain an exact junction between the 5′ exon of the *B. borstelensis* intron and one far exon.

RNA from one cultured isolate was compared with the draft genome of a close relative, the sister isolate. In this genome, the complete intron lies between a predicted surface-protein exon (the 5′ exon) and an adjacent exon, whereas other scaffolds contain five extra copies of the intron’s 3′ half (domains V and VI). Of the sequences that follow these distant halves, only one, termed the far exon, was clearly joined to the 5′ exon in RNA. In a cold-shocked culture, 87 RNA fragments contained the two exons joined at the exact splice sites, compared with none at shifted control sites (Fig. 2b). The same junction recurred in two other studies, appearing in three nonindependent maize-root libraries and in 4 of 13 corn-silage libraries (six fragments in one library, one in each of three others; Fig. 2a). False junctions can arise when reverse transcriptase switches templates at stretches of homology, but the unspliced RNAs share only one nucleotide at this junction. Its exact recurrence therefore favors splicing over template switching. The junction is also in frame and would add 98 C-terminal codons. The evidence extends to the protein level in *Lysinibacillus*, a genus with related introns, where public proteomes of two type strains contained peptides spanning junctions between the surface-protein exon and four distant exons.

![A gene map places the 5′ exon and the far exon on different scaffolds, RNAs from a cold-shocked culture, maize roots and corn silage line up on the same junction between them, and a bar chart shows 87 fragments at the exact sites in the culture against none at shifted control sites.](figures/ev-junction-chart.svg)

**Fig. 2.** Bacterial RNA from three studies contains an exact junction between a *Brevibacillus borstelensis* intron’s 5′ exon and a far exon, which follows an extra copy of the intron's 3′ half. (a) The map places these exons on separate genomic scaffolds of the sister isolate, a close relative of the cultured strain. Rows below list each study’s RNA-seq libraries containing the junction. (b) In the cold-shocked culture, 87 RNA fragments contained the exons joined at the exact splice sites, compared with none at control sites shifted by two nucleotides.

**Limitations.** The junction could still be an artifact of RNAs joining after cell lysis. Even genuine splicing could lack a selected function, because the far exon is truncated in 6 of 28 *B. borstelensis* genomes.

- **Data:** Borstelensis RNA libraries (D1); Maize-root RNA libraries (D2); Corn-silage RNA libraries (D3); Public assembled contigs; Lysinibacillus proteomes
- **Inputs:** Four *B. borstelensis* RNA-seq libraries (PRJNA200540), from cultures cold-shocked at 20 °C for 30 minutes (SRR848044 [7]), grown at 50 °C (SRR851825), or heat-shocked at 55 °C (SRR900788, SRR900789). Three maize-root libraries (SRR8141520, SRR8141523, SRR8141517) from a set of six (PRJNA499163; labeled *Rhizobium phaseoli* or “mixed sample”). Thirteen corn-silage RNA libraries (PRJNA1011193, including SRR25888823 and SRR25888818) and 12 DNA libraries from the same experiment (PRJNA1006369). Two *Lysinibacillus fusiformis* RNA libraries (SRR37048055, SRR37048056). Public contigs, including wastewater run ERR13714806. Public whole-cell proteomes of type strains (MassIVE MSV000096603). DNA runs of 27 *Lysinibacillus* strains (29 BioSamples; DRR569843, ERR15097052, SRR13708664, SRR13708665, SRR13708666, SRR13708668, SRR13708669, SRR13708670, SRR13708671, SRR13708672, SRR13708673, SRR13908706, SRR18150430, SRR18150506, SRR18190503, SRR18691016, SRR18691021, SRR18691032, SRR19349824, SRR19787223, SRR19791143, SRR21415700, SRR21415778, SRR23886974, SRR24035120, SRR25511208, SRR25511209, SRR25627029, SRR25627030, SRR26266689, SRR27797868, SRR27797869, SRR28290002, SRR31131491, SRR31340938, SRR32726464, SRR33306138, SRR34998159, SRR35647141, SRR36010936, SRR4116117, SRR4116118, and SRR4116483). The sister isolate’s draft genome (GCA_000738785.1).
- **Method:** Read pairs were retrieved by 21-mer matching with a custom program, which searched the whole assembly for junctions without assuming splice sites. A junction required at least 15 matching nucleotides on each side, with two isolated mismatches allowed. Criteria specified in advance required five distinct fragments at one pair of sites, with off-site and unrelated junctions each below 10% and no junctions in at least 300 DNA reads. Counting was not blind, and different criteria were used for the maize-root libraries. Mass spectra were searched against six-frame translations and predicted junction peptides.
- **Outputs:** For each library, the numbers of reads and distinct fragments that join the 5′ exon to the far exon, to the adjacent exon, or to shifted control sites, and the numbers that cross unspliced splice sites.

### E2. Complete genomes place a version of the far exon over a megabase from the intron in six of eight related strains.

In the draft genome of the sister isolate, a close relative of the cultured *B. borstelensis* isolate, the intron’s 5′ half and the far exon lie on different scaffolds, so only a minimum distance between them (about 404 kb) is known. The distance was therefore measured in eight other strains with complete genomes. Two of these genomes lack the far exon, whereas the other six contain a version of it 1.07–2.07 Mb from the 5′ half (Fig. 3). In two of the six, this exon is identical to that seen in RNA. In addition, maize-root libraries contained nine variants of the 5′ exon joined to the far exon, and four of these variants occur in genomes with the megabase separation. In one library, the variants differed in which of the far exon’s two alleles they joined (*P* < 0.0001), and one variant joined only the rarer allele (20 of 20 cases), which argues against random joining between strains but also fits a nearby copy in each strain. If the strains that yielded the RNA share the megabase separation, the joined exons would come from separate transcripts.

![One map per strain on a shared megabase axis places the far exon 1.07 to 2.07 Mb from the intron’s 5′ half in six complete genomes, with none found in two and a minimum of about 0.4 Mb in the sister isolate’s draft genome.](figures/ev-layout-chart.svg)

**Fig. 3.** The far exon, a distant exon joined to the 5′ exon in RNA, has versions that lie over 1 megabase (Mb) from the intron’s 5′ half in six of eight complete *Brevibacillus borstelensis* genomes. The diagram defines the distance plotted below. From top to bottom, distances are 2.07, 2.07, 2.03, 2.03, 1.92 and 1.07 Mb, and two genomes lack the far exon. In the draft genome of the sister isolate, a close relative of the cultured isolate that yielded RNA, a scaffold break (//) leaves only a minimum distance of about 404 kb. Boxes are not to scale.

**Limitations.** A nearer far exon remains possible because the RNA and complete genomes came from different cultures. Compared with its sister’s gene layout, the cultured isolate’s RNA showed eight gaps where at most one was expected.

- **Data:** Finished borstelensis genomes (D5); Sister isolate DNA (D4)
- **Inputs:** Seven complete *B. borstelensis* genomes: CP19 (GCA_036700025.1), FSL K6-2834 (GCA_038592925.1), FSL K6-6036 (GCF_037964015.1), FSL L8-0520 (GCF_037963895.1), NEB264 (GCF_031753935.1), S8 (GCA_037997175.1) and SLAM-AEPS2 (GCF_049817545.1). The complete genome of isolate #36 (GCF_964020885.1). The sister isolate’s draft genome (GCA_000738785.1). For substitution rates, 46 distant exons from 14 species (first codons) and 100 from 22 species (whole exons).
- **Method:** Intron halves were located by BLASTN, with queries from *B. brevis* NEB573, and the far exon was sought by BLASTN in all eight genomes. In all but isolate #36, a custom program also searched for this exon by its first 20 nucleotides and measured its distance from the nearest 5′ half. For the draft genome, the distance is the shortest that any order of scaffolds allows. Substitution rates were estimated for codons upstream of the first possible start codon in exons at least 100 kb from any 5′ half, and for whole exons that lie at least 20 kb from any 5′ half and lack a start codon with a ribosome-binding site. The distance measurements were exploratory, whereas the gene-layout test and the expected maximum for amino acid change upstream of start codons (0.5 of the neutral rate) were specified in advance.
- **Outputs:** Presence of the far exon in each complete genome, with its strand and distance relative to the nearest 5′ half. Minimum distance in the draft genome.

### E3. DNA reads from related strains did not reveal a fusion or rearrangement that would explain the junction without trans-splicing.

The junction could arise without trans-splicing if the 5′ exon and the far exon were already fused in DNA. It could also arise by splicing in cis, if a rearrangement had placed the far exon and its 3′ intron half just downstream of the 5′ half. Both changes were sought in the sister isolate, a close relative of the cultured isolate. None of 763 DNA reads across the 5′ splice site contained the fusion. Likewise, none of 819 reads across the end of the 5′ half showed the rearrangement (upper 95% bound on its frequency, 0.4%). The rearrangement was detected, however, when simulated at a frequency of 1%. The search also covered nine other *B. borstelensis* strains that share 30 nucleotides of a 5′ exon end joined in RNA, although none has the end counted in the cold-shocked culture. Again, the fusion was not found in their 2,071 DNA fragments and 343 long reads across the splice site, or in 81 further *Brevibacillus* genomes. Nor was the rearrangement seen in 477 long reads from three strains, as none of these reads contained both the 5′ half and the far exon. The DNA sequences examined therefore do not account for the junction seen in RNA.

**Limitations.** A fusion or rearrangement remains possible in the strains that yielded the RNA, because their genome sequences are unknown. The intron locus itself rearranges: about 1 in 6 sister-isolate DNA reads show an inversion.

- **Data:** Sister isolate DNA (D4); Long-read carrier DNA (D6); Brevibacillus genome assemblies
- **Inputs:** MiSeq reads (SRR1045025, PRJNA229942; about 1,150-fold coverage) and draft genome (GCA_000738785.1) of the sister isolate, cifa_chp40. DNA runs of nine other *B. borstelensis* strains (SRR21351003, SRR21415798, SRR23885360, SRR28787122, SRR36921108, SRR23885511, SRR19791100, SRR21415684, SRR23885373, SRR39417049, SRR36746712) and long reads of FSL L8-0520 (SRR21415677). Long reads of six strains with related introns: *B. borstelensis* NEB264 (SRR25837315), *B. brevis* NEB573 (SRR28724252), *B. centrosporus* MPB16 (SRR31812292) and *Lysinibacillus fusiformis* LBUM116 (SRR33306138), LS1 (SRR31131491) and LFUG (SRR36010936). A further 81 *Brevibacillus* genomes.
- **Method:** Custom programs were used to analyze reads mapped with minimap2. In the sister isolate, a fusion required at least 15 nucleotides on each side of the junction, and a rearrangement required split reads with 20 nucleotides on each side and three distinct fragments at a breakpoint. For these short reads, a minimum coverage of 300 fragments and an expected upper 95% bound below 1% were specified in advance. Six random loci provided the background, without a random splice-donor control, and simulated read pairs served as the positive control. The 477 long reads came from two of the nine other strains and from FSL L8-0520.
- **Outputs:** For each strain, the number of reads that cover the 5′ half, the numbers that show a fusion or rearrangement, and the upper 95% bound on rearrangement frequency.

### E4. RNA-seq read pairs almost never place the far exon on the same molecule as the intron’s 5′ half, suggesting that the two are transcribed separately.

Splicing in cis requires a precursor carrying both the intron’s 5′ half and the downstream exon, so some RNA fragments should link the two (Fig. 4a). In one maize-root library, 261 fragments linked the 5′ half to the adjacent exon. By contrast, none linked it to the far exon, although about 128 were expected from such a precursor (Figs. 1c, 4b). The cold-shocked *B. borstelensis* culture likewise gave only one such fragment, compared with roughly 325 expected if the far and adjacent exons splice at equal rates (Fig. 4b). In this culture, the unjoined far exon lay instead on an RNA of about 400 nucleotides. This RNA could dock on the 5′ half and supply the 3′ half (domains V and VI) of a two-RNA ribozyme (Fig. 1a), much as a small RNA is proposed to assist trans-splicing in *Chlamydomonas* chloroplasts [8]. Support for this model comes from an unsequenced *B. brevis* relative that also uses an apparently distant exon. In this strain, 15 RNA fragments contained a junction between the intron halves themselves, from the end of domain VI to a site inside the 5′ half (a domain VI junction). Thirteen of these fragments involved 3′ halves that are distant in related genomes. In *Exiguobacterium* sp. AT1b, a pure culture with a complete genome and a related intron that had been interpreted as an inactivated remnant [5], RNA of the 5′ half ends at a hairpin. Only 6 distinct fragments continued past this end, whereas 1,079 joined the 5′ exon to three nearby exons, two-thirds of them to exons 2.8 and 3.6 kb downstream. Most junctions probably formed from two RNAs, although these could be pieces of one precursor cut early and could have joined after lysis. Thus, although partial introns in *Brevibacillus* were considered inactive [5], some could participate in trans-splicing, as previously speculated [6].

![Beside drawings in which a read pair links two parts of one RNA but not two separate RNAs, bars show 261 RNA fragments linking the intron’s 5′ half to the adjacent exon in maize roots, but 0 linking it to the far exon there (about 128 expected) and 1 in a cold-shocked culture (roughly 325 expected).](figures/ev-readback-chart.svg)

**Fig. 4.** RNA-seq read pairs almost never link the intron’s 5′ half to the far exon (distant in related genomes), suggesting separate transcripts. (a) Linking pairs are predicted only if both lie on one RNA. (b) In bacterial RNA from one maize-root library, 261 fragments linked the 5′ half to the adjacent exon, the control directly following the intron, whereas none linked it to the far exon (about 128 expected). A cold-shocked *Brevibacillus borstelensis* culture gave one far-exon link (roughly 325 expected if both exons splice at equal rates). Counts expected for one RNA (dashed bars) derive from the adjacent exon.

**Limitations.** A lack of linking fragments neither proves that the exon is distant nor excludes a fused DNA copy. The pairing sequence predicted for the two-RNA ribozyme is nearly absent from the far-exon RNA itself.

- **Data:** Maize-root RNA libraries (D2); Borstelensis RNA libraries (D1); Sister isolate DNA (D4)
- **Inputs:** RNA-seq libraries from maize roots (SRR8141520, SRR8141523, SRR8141517) and from the cold-shocked *B. borstelensis* culture (SRR848044). Sister-isolate DNA reads (SRR1045025), as a control for fragment start positions. Six RNA libraries of *Exiguobacterium* sp. AT1b (PRJNA375108; SRR5307605–SRR5307610, four of them nuclease-treated) and its complete genome (NC_012673.1). For domain VI junctions, 12 libraries (PRJNA1544626) deposited as *Neobacillus* and assigned to a *B. brevis* relative by their reads, and 110 further public RNA libraries.
- **Method:** For the cold-shocked culture, read pairs containing exon-end 21-mers were retrieved with a custom program and mapped with minimap2. Different criteria were used to count maize-root linking fragments and to locate the ends of the unjoined far-exon RNA. Expected counts were based on the adjacent exon. In the cold-shocked culture, that exon’s ratio of linking to spliced fragments was applied to the spliced far-exon fragments. All linking counts were exploratory, whereas the positions at which domain VI junctions were sought in the 110 further libraries were specified in advance. The Exiguobacterium junction analysis was exploratory.
- **Outputs:** Numbers of linking, spliced and unjoined fragments for each exon and library, and fragment start positions.

## Validation

_None._

## Follow-ups

*If a group II intron joins distant exons by trans-splicing in Brevibacillus borstelensis…*

### Q1. Could a prophage remodel the *Brevibacillus* surface protein by supplying an exon of its own?

Exons that work from a distance would let incoming DNA alter a host protein without touching its gene. A new C terminus could block competing phages, much as some *Pseudomonas aeruginosa* prophages exclude rivals by altering the cell surface [9]. Because halves of a yeast group II intron trans-splice in vitro using a conserved domain [10], a phage RNA carrying a compatible half and an exon might suffice. An answer could reveal exons as units of horizontal transfer in bacteria.

### Q2. Do environmental signals select the surface protein’s C terminus by switching on different distant exons?

Regulated splicing would let a whole bacterial population change its surface on cue, without rearranging DNA. Growth conditions did not greatly change alternative splicing [5] in *Clostridium tetani*, but trans-spliced exons can have independent promoters [11], as in the *Drosophila* gene *mod(mdg4)*. In one *B. borstelensis* isolate’s RNA, only one of five candidate distant exons identified in a close relative’s genome was clearly joined, so any others the isolate carries might await induction by starvation or phage attack. Finding such triggers could show that bacteria regulate alternative splicing with ordinary transcription factors.

## Data sources

### D1. Borstelensis RNA libraries

*Brevibacillus borstelensis* RNA-seq at two temperatures, plus two Ion Torrent runs

- [PRJNA200540](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA200540)
- [SRR848044](https://www.ncbi.nlm.nih.gov/sra/?term=SRR848044)
- [SRR851825](https://www.ncbi.nlm.nih.gov/sra/?term=SRR851825)
- [SRR900788](https://www.ncbi.nlm.nih.gov/sra/?term=SRR900788)
- [SRR900789](https://www.ncbi.nlm.nih.gov/sra/?term=SRR900789)

### D2. Maize-root RNA libraries

Stranded RNA-seq of root bacteria from maize seedlings

- [PRJNA499163](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA499163)
- [SRR8141520](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8141520)
- [SRR8141523](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8141523)
- [SRR8141517](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8141517)

### D3. Corn-silage RNA libraries

RNA-seq of whole-plant corn silage from a study of its aerobic stability, with DNA from the same experiment

- [PRJNA1011193](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1011193)
- [SRR25888823](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25888823)
- [SRR25888818](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25888818)
- [PRJNA1006369](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1006369)

### D4. Sister isolate DNA

Illumina DNA reads and draft assembly of *B. borstelensis* cifa_chp40

- [PRJNA229942](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA229942)
- [SRR1045025](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1045025)
- [GCA_000738785.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000738785.1/)
- [JPRB01000009.1](https://www.ncbi.nlm.nih.gov/nuccore/JPRB01000009.1)
- [JPRB01000006.1](https://www.ncbi.nlm.nih.gov/nuccore/JPRB01000006.1)

### D5. Finished borstelensis genomes

Eight finished *B. borstelensis* genome assemblies used for exon layout

- [GCA_036700025.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036700025.1/)
- [GCA_038592925.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038592925.1/)
- [GCF_037964015.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037964015.1/)
- [GCF_037963895.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037963895.1/)
- [GCF_031753935.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_031753935.1/)
- [GCA_037997175.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037997175.1/)
- [GCF_049817545.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_049817545.1/)
- [GCF_964020885.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964020885.1/)

### D6. Long-read carrier DNA

PacBio and Nanopore reads of *Brevibacillus* and *Lysinibacillus fusiformis* carriers

- [SRR25837315](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25837315)
- [SRR28724252](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28724252)
- [SRR33306138](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33306138)
- [SRR31131491](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31131491)
- [SRR36010936](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36010936)
- [SRR31812292](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31812292)

## References

1. Zimmerly & Semper 2015, Mobile DNA. “Evolution of group II introns.” This review of group II intron forms noted no bacterial trans-splicing introns, rare bacterial ORF-less introns, and organellar trans-splicing breaks mostly in domain IV. [Link](https://doi.org/10.1186/s13100-015-0037-5)
2. Belhocine et al. 2008, RNA. “Trans-splicing versatility of the *Ll.LtrB* group II intron.” A Tn5-based screen in *Lactococcus lactis* showed that Ll.LtrB fragmented at numerous sites throughout the intron accurately trans-spliced its flanking exons in vivo. [Link](https://doi.org/10.1261/rna.1083508)
3. LaRoche-Johnston et al. 2018, PLoS Genetics. “Bacterial group II introns generate genetic diversity by circularization and trans-splicing from a population of intron-invaded mRNAs.” In *Lactococcus lactis*, the intact, maturase-assisted Ll.LtrB intron invaded host mRNAs by reverse splicing and, via circularization, trans-spliced exons into E1-mRNA and intergenic mRNA-mRNA chimeras. [Link](https://doi.org/10.1371/journal.pgen.1007792)
4. McNeil & Zimmerly 2014, RNA. “Novel RNA structural features of an alternatively splicing group II intron from *Clostridium tetani*.” Mutagenesis and self-splicing assays showed the *Clostridium tetani* C.te.I1 intron uses a 5′ splice site shifted 8 nt upstream, shaped by IBS1-EBS1 and other structures. [Link](https://doi.org/10.1261/rna.042440.113)
5. McNeil et al. 2013, Nucleic Acids Research. “Alternative splicing of a group II intron in a surface layer protein gene in *Clostridium tetani*.” A *Clostridium tetani* group II intron spliced a surface-layer protein exon to four downstream exons in vivo, with cis versus trans mechanism left unresolved and trans-splicing proposed. [Link](https://doi.org/10.1093/nar/gkt1053)
6. McNeil 2013, PhD thesis, University of Calgary. “Alternative splicing of an ORF-less group II intron in *Clostridium tetani*.” An ORF-less *Clostridium tetani* intron joins a surface-layer protein exon to four nearby alternative exons; trans-splicing was inferred from promoter and terminator predictions and was experimentally unconfirmed. [Link](https://prism.ucalgary.ca/handle/11023/1168)
7. Tripathy et al. 2014, Gene. “Survey of the transcriptome of *Brevibacillus borstelensis* exposed to low temperature shock.” Profiled the transcriptome of *Brevibacillus borstelensis* cold-shocked at 20 °C by high-throughput sequencing. [Link](https://doi.org/10.1016/j.gene.2014.08.030)
8. Goldschmidt-Clermont et al. 1991, Cell. “A small chloroplast RNA may be required for trans-splicing in chlamydomonas reinhardtii.” The study proposed that a small chloroplast RNA may be required for trans-splicing in *Chlamydomonas reinhardtii* chloroplasts. [Link](https://doi.org/10.1016/0092-8674%2891%2990415-u)
9. Bondy-Denomy et al. 2016, The ISME Journal. “Prophages mediate defense against phage infection through diverse mechanisms.” *Pseudomonas aeruginosa* prophages excluded superinfecting phages through various mechanisms, some of which affected the type IV pilus and O-antigen. [Link](https://doi.org/10.1038/ismej.2016.79)
10. Jarrell et al. 1988, Molecular and Cellular Biology. “Group II Intron Domain 5 Facilitates a trans-Splicing Reaction.” Halves of a yeast mitochondrial group II intron trans-spliced in vitro without re-forming domain IV, relying instead on an interaction made by the highly conserved domain V. [Link](https://doi.org/10.1128/mcb.8.6.2361)
11. Beginyazova et al. 2025, International Journal of Molecular Sciences. “Promoter Specificity and Transcription Levels Modulate Trans-Splicing Efficiency at the mod(mdg4) Locus in Drosophila.” Over 30 *Drosophila* *mod(mdg4)* isoforms were described as products of trans-splicing between common exons and alternative 3′ exons transcribed from independent promoters. [Link](https://doi.org/10.3390/ijms262311609)

## Related conjectures

- [260. Some group II introns of Loki-type Asgard archaea may self-splice after a noncanonical 3′-terminal guanosine](../../03-splicing/260-g-ending-group-ii-introns/conjecture.md)
- [83. A prophage group I ribozyme lacking a 5′ exon may naturally circularize its downstream RNA](../../03-splicing/083-prophage-ribozyme-may-circularize-rna/conjecture.md)
- [226. Some unlinked genes in a calcareous sponge may share 3′ coding exons by trans-splicing](../../03-splicing/226-shared-exons-in-a-sponge/conjecture.md)
- [297. Spiders and horseshoe crabs may assemble BTB–zinc-finger mRNAs by trans-splicing exons from different chromosomes](../../03-splicing/297-trans-splicing-between-chromosomes/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). A bacterial group II intron may join surface-protein exons transcribed from distant chromosomal sites (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/187

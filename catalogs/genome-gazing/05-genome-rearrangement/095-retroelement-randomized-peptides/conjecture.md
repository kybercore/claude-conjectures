---
id: 95
title: "A diversity-generating retroelement in equid gut bacteria may rewrite entire peptide cores behind a conserved leader"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Bacteria", "Genome rearrangement", "Mobile elements", "Gut", "Mobile genetic elements", "Retroelements", "Microproteins", "Mutation", "Microbiology", "Molecular evolution", "diversity-generating retroelements", "double-glycine leader peptides", "phage satellites", "Uncultured gut bacteria of horses and asses", "Microbes", "Genes and RNA", "Evolution", "Proteins", "DNA reads", "Genomes", "RNA reads"]
related: [128, 9, 78, 112]
version: 3
released_at: "2026-12-17T16:19:48Z"
source: "https://conjectures.claude.com/genome-gazing/95"
---

# 95. A diversity-generating retroelement in equid gut bacteria may rewrite entire peptide cores behind a conserved leader

## Teaser

In gut metagenomes, diverse predicted peptides share a double-glycine-type export leader, and hundreds of their coding sequences carry the adenine substitutions typical of diversity-generating retroelements.

## Significance if true

Microbes use diversity-generating retroelements to make many variants of a protein, usually by mutating one patch of a folded binding domain. If the conjecture is correct, one such element in the gut bacteria of horses and asses would instead randomize an entire short peptide, in length as well as sequence, while sparing the attached export signal. Among the many resulting peptides, a few could act against phages or competing cells. Random-peptide libraries, familiar from the laboratory, would thus also exist in nature.

## Summary

Some bacterial peptides pair a conserved N-terminal leader with a highly variable core [1], but the source of this variation is unresolved [2]. Variation made by diversity-generating retroelements (DGRs) in proteins such as pilus adhesins [3] has a recognizable signature, because these elements miscopy their templates specifically at adenines [4]. Gut metagenomes, mostly from equids, now reveal this signature in a peptide gene beside a DGR. The peptide’s leader, which resembles the double-glycine export signal of bacteriocins, is conserved across samples. By contrast, the core-coding sequence takes hundreds of forms that differ from the DGR’s templates mainly at adenines and often in length (Fig. 1a, c). Even at what appears to be a single locus, reads from one wild ass contain 21 variants of this sequence’s 3′ end (Fig. 1b). These variants differ from the template at 62% of adenines but only 2% of other bases. In equid gut bacteria, this DGR may thus rewrite both the sequence and length of the whole core peptide (Fig. 1a).

![A typical DGR varies one patch of a folded protein, whereas the DGR of equid gut bacteria may rewrite a whole peptide core in sequence and length, above bars that show changes at 62% of template adenines against 2% of other bases and insertions or deletions in 42 of 47 new cores against 25 of 372 other DGRs.](figures/figure.svg)

**Fig. 1.** A diversity-generating retroelement (DGR) in equid gut bacteria may rewrite whole peptides. (a) A typical DGR miscopies template adenines to vary one fixed-length patch of a folded protein. The equid gut DGR may instead vary the sequence and length of the whole core, the segment after the conserved leader, yielding many peptides from hundreds of gene variants. A few peptides could inhibit phages or competing cells. Dark bands mark changed bases at illustrative positions, and dashes mark proposed steps and products. (b) At an apparently single locus in one wild ass sample, 21 variants of the core’s 3′ end differ from the template at 62% of adenines and 2% of other bases (control). (c) Insertions or deletions (indels) occur in 42 of 47 presumably new cores (template-fitting sequences seen once within their own run, in intact DGR cassettes) relative to the closest known template. Such changes occur in 25 of 372 previously surveyed DGRs (counted per DGR), although a separate analysis found them in one-third of other DGRs’ targets.

## Outcome

_None._

## Evidence

### E1. Public gut metagenomes show that hundreds of peptide cores carry the adenine substitutions typical of a DGR and often differ in length from the known templates.

Metagenome reads and assemblies revealed a DGR cassette in which a peptide gene is followed by the accessory gene *avd*, a template, and a reverse transcriptase gene. Across samples, the peptide’s leader was conserved, with a ratio of nonsynonymous to synonymous polymorphism (pN/pS) of 0.35, whereas its core varied widely and showed little sign of selection. To test whether this variation comes from miscopied adenines, core-coding sequences (cores), including those outside intact cassettes, were aligned to the known versions of the template. Of 2,341 complete cores, 518 fit a template when its adenines were allowed to vary, whereas none did when C, G, or T could vary instead (Fig. 2a). The score threshold was set from these controls, but freeing an equal number of random other positions also gave at most one fit. Length was then examined in 47 complete cores that were counted as newly made because they fit a template, lay in an intact cassette, and were seen only once in their run (3 of the 47 recur in another study). Of these new cores, 42 had insertions or deletions (indels) relative to the closest known template. By contrast, such length changes were rare in an earlier survey, occurring in only 25 of 372 other DGRs (Fig. 2b), mostly beside AAC repeats, where template slippage was suggested [5]. Together, the substitutions and indels are consistent with a DGR that rewrites the whole core in both sequence and length.

![Under small drawings of a template aligned with a core, bars show that 518 of 2,341 peptide cores fit a DGR template when adenines may vary, against at most one in controls, and that insertions or deletions occur in a larger share of new cores than of other DGRs or their targets.](figures/ev-adenine-chart.svg)

**Fig. 2.** Peptide core-coding sequences (cores) from gut metagenomes often differ from diversity-generating retroelement (DGR) templates at adenines and in length. (a) Of 2,341 cores, 518 fit a template when its adenines may vary. In controls, none fit when C, G, or T may vary instead, and at most one fits when equally many random other positions may vary. (b) Insertions or deletions occur in 42 of 47 presumed new cores (template-fitting, in intact DGR cassettes, and seen once within their own run), compared with 25 of 372 previously surveyed DGRs and, in a separate analysis, one-third of other DGRs’ targets.

**Limitations.** Length change by the DGR is only inferred, because unsampled or mosaic templates inflate indel counts. Rewriting should keep producing new sequences, yet template-fitting sequences were no more likely than others to appear only once.

- **Data:** Sequence Read Archive; Gut metagenome assemblies
- **Inputs:** Public gut metagenome reads and per-run assemblies supplied 2,341 complete cores and 18 versions of the template. Intact cassettes, in which a conserved end motif and two hairpins separate the core from *avd*, were inferred from 501 read pairs that joined a core to the second hairpin or *avd*. These pairs represented 398 complete or partial cores, counted as distinct within each run, from 168 DNA or RNA runs in 26 studies. Selection tests used the 47 new cores and 49 fitting cores retained outside intact cassettes. They also used variable codons (AAC or AAT in the template), with 455 from 152 complete or partial cores seen once in their run and 1,010 from 329 fitting cores, one per cluster at 85% identity.
- **Method:** After duplicate deposits were merged, cores of 30–150 nucleotides were aligned to the templates using parasail (match 2, mismatch −4, variable base 1 if unchanged and 0 if changed, gap opening 6, gap extension 1). A core was counted as fitting if it scored at least 45 (99th percentiles of the C, G, and T controls: 30, 36, and 42) and had changed at no more than 10% of the template bases that were not allowed to vary. Indels were counted per core, whereas the survey [5] counted elements. The separate analysis of template fits was run with and without an exploratory choice of two templates by gene context. The five loci were compared in assemblies from two samples. To test for selection, nonsynonymous and synonymous differences were counted between related cores, and new cores were compared with retained cores by Fisher’s exact tests and Pearson correlation. The preset criterion for this comparison was a depletion of stop codons (*P* < 0.01) or a 1.5-fold shift in an amino acid class at variable codons (*P* < 0.001).
- **Outputs:** Template fit, indels, and reading frame were recorded for each core, and amino acid and stop codon frequencies were recorded for new and retained cores.

### E2. Fecal metagenome reads from one wild ass show that the core varies even at a locus that is otherwise nearly uniform.

A sample from one Asiatic wild ass was used to test whether cores vary at a single locus and not merely among strains. Unlike most samples, which contain several bacterial strains, this one had a single allele of the DGR’s *avd* and reverse transcriptase genes. The template likewise occurred in only one version, and the leader appeared almost invariant. Yet the 42 read pairs assigned to this locus contained 21 variants of the core’s 3′ end (one variant in 20 pairs, one variant in 3 pairs, and 19 variants in a single pair each; Fig. 3a). As expected of DGR products, these variants differed from the template at 62% of adenines but only 2% of other bases. They also varied in length, with predicted peptides of 7–30 amino acids. When the locus was instead identified by its flanking DNA, it still had at least nine different cores. In a separate test for exchange between loci, none of 18 less common cores from this sample was a copy or recombinant of other sampled cores. Cores also varied on one DGR allele in each of three more animals, including a donkey. The donkey allele yielded seven variants in eight read pairs, whereas a control peptide gene without the cassette did not vary (Fig. 3b). Together, these results suggest that the DGR has diversified the locus, at least in the wild ass.

![Columns on a gene map show 21 variants of the core’s 3′ end in 42 read pairs from gut bacteria of one wild ass, against an almost invariant leader and one sequence each of avd, the template and the reverse transcriptase gene, while a donkey sample has seven core variants in eight read pairs and no variation in 14 reads of a control gene.](figures/ev-locus-chart.svg)

**Fig. 3.** The core, the peptide segment after the conserved leader, varies at an apparently single, otherwise nearly uniform bacterial locus. Bars count distinct sequences in fecal metagenome reads. (a) In one wild ass, the core’s 3′ end has 21 variants, whereas *avd*, the template, and the reverse transcriptase gene of the adjacent diversity-generating retroelement (DGR) each have one sequence. (b) In a donkey, the core linked to one DGR allele has seven variants, whereas the control gene, a peptide gene without a DGR, has one sequence.

**Limitations.** The variants could reflect mixed strains or paralogs, because the single locus is only inferred. Adenine changes reached the expected 10-fold excess over other bases in *avd*-linked reads, but only 3.2-fold across reads sharing downstream DNA.

- **Data:** Sequence Read Archive; Fecal metagenome reads
- **Inputs:** The wild ass data were the paired reads and assembly of fecal metagenome SRR19135263 (PRJNA784453), which covered 1,471 sites in *avd* and the reverse transcriptase gene at a depth of 100–120 reads. The donkey reads came from SRR22093164 (PRJNA894235), a run from another study, and included 14 reads of the control gene. Horse data came from SRR37948339 (a pooled run) and SRR25429273.
- **Method:** Read pairs were assigned to a locus by their position upstream of *avd* or by at least 40 nucleotides of unique flanking DNA. A site was counted as polymorphic if at least 10% of reads differed from the majority. Substitutions were scored against the single template, with shared 5′ segments counted once, and were scored again in the deduplicated pairs that reached *avd*. The expected 10-fold adenine bias was tested in a separate, blind count. Cores were also counted in the 31 pairs that shared the DNA just outside the cassette, where read depth was compared with that of *avd*. The test for exchange used 55 pairs linked to the cassette. Samples from other animals were split by allele, and the preset threshold for a second animal was four cores with the same flanking DNA.
- **Outputs:** Variation was recorded for each site in the leader, template, *avd*, and reverse transcriptase gene. Read support, length, and substitutions at adenines and other bases were recorded for each variant.

### E3. Gut metatranscriptomes suggest that both the peptide gene and the DGR template are transcribed.

To detect RNA from the peptide gene, public gut RNA-seq data were searched for the end motif, a conserved sequence that follows the core in the DGR cassette. The motif occurred in 11,681 fragments from 32 runs filed as RNA, 12 of which (PRJNA1460268, 4,320 of the fragments) have DNA-like gene content. In the seven runs that were strand-specific, 2,431 fragments matched the coding strand and only 120 matched the antisense strand (Fig. 4a). This strand bias supports transcription of the peptide genes that carry the motif. Rewriting of the core would also require template RNA, which the reverse transcriptase copies into DNA. In each of two runs filed as RNA, one of which (SRR38453732) resembles a DNA library, about 30 reads covered the reverse transcriptase gene, whereas the template region had 6–12 times this coverage (Fig. 4b). Because the two regions were covered equally in a DNA sequencing run, the excess points to transcription of the template. This inference rests on the one run that is clearly RNA (SRR24630995, 9–12 times). In the run that resembles a DNA library (6–9 times), the excess lies over the spacer rather than the start of the template, and extra DNA copies of that segment were not excluded.

![Bars under two small gene maps show 2,431 coding-strand against 120 antisense RNA fragments with the peptide gene’s end motif, and template coverage 9 to 12 times that of the reverse transcriptase gene in an RNA run, 6 to 9 times in a run that was filed as RNA but resembles DNA, and equal in a control DNA run.](figures/ev-rna-chart.svg)

**Fig. 4.** Gut metatranscriptomes suggest that the peptide gene and diversity-generating retroelement (DGR) template are transcribed. (a) Among RNA fragments containing the end motif, a conserved sequence following the gene’s variable core, 2,431 match the coding strand and 120 match the antisense control. (b) The template region (template and adjacent spacer) has 9–12 times the coverage of the reverse transcriptase gene in the one clear RNA run and 6–9 times in a run filed as RNA that resembles a DNA library. A control DNA sequencing run covers both regions equally. Gene maps and drawn reads are illustrative.

**Limitations.** Transcription alone does not show that the peptides are made or exported. Most peptide cores could be neutral DGR products, because cores in metagenomes lacked expected signs of selection, such as significant stop codon depletion.

- **Data:** Sequence Read Archive; Gut metatranscriptomes (D7)
- **Inputs:** The 32 public gut runs filed as RNA were SRR14039741, SRR14039742, SRR14039744, SRR24630988, SRR24630990 to SRR24630997, SRR25644099 to SRR25644102, SRR35790152, SRR35790153, SRR35790155, SRR35790157, SRR38453721 to SRR38453724, and SRR38453728 to SRR38453735.
- **Method:** Fragments that contained the end motif were counted and, in strand-specific runs, assigned to the coding or antisense strand. Coverage of the template region (the template and adjacent spacer) was compared with that of the reverse transcriptase gene in two runs filed as RNA (SRR24630995 and SRR38453732) and one DNA run (SRR19135263).
- **Outputs:** Fragment counts were recorded for each run and, in strand-specific runs, for each strand. Relative coverage was recorded for each cassette region in the two runs filed as RNA.

### E4. Long reads and contigs place the DGR cassette on two kinds of mobile DNA: a mobilizable plasmid and an element that resembles a phage satellite.

In one sample, all 31 HiFi long reads of the 2.3-kb cassette placed it on a circular 9.28-kb plasmid. In contigs from the wild ass, the cassette lay instead in a roughly 14-kb element that had capsid and packaging genes but lacked tail genes. The element thus resembles capsid-forming satellites, which borrow their tails from phages [6]. Neither the plasmid nor this satellite-like element encoded a transporter to export the peptides. In nanopore reads from one horse herd, however, another version of the cassette lay 1.0 kb downstream of an operon for a C39 transporter, the type that cleaves double-glycine leaders during export. Eight reads of this version, from four horses, contained seven different cores beside a nearly uniform template, although six of the cores rest on one error-prone read each and the test that required six reads from each of two horses was not met. A clue to the cassette’s function comes from its position in the satellite-like element. Related satellites lacked the peptide gene at this position, but 29 of 42 had methyltransferase or restriction genes there. Given that satellites can carry defense genes [7], the cassette could likewise have a role in defense.

**Limitations.** The cassette could lie outside the satellite-like element, because the element’s ends were not observed. The peptide core did not vary on the plasmid, though the sequenced copies came from few molecules.

- **Data:** Sequence Read Archive; GTDB; IMG/VR
- **Inputs:** Long reads came from HiFi run ERR11658728 and from the horse herd (PRJNA788958; 135 nanopore runs from 20 horses). Other inputs were zoo sample ERR11637140, wild ass run SRR19135263, African elephant metagenomes containing the DGR genes (PRJNA910109, PRJNA1452568) and 2,939 public runs containing the end motif. Of 1,367 such runs that were examined, 1,284 were from equid studies. Related satellites came from GTDB release 232 and IMG/VR.
- **Method:** Long reads were mapped with mappy. Satellites were counted as related if their large terminase had at least 80% identity, and those from human-associated sources were excluded. Genes in 3,500-bp flanking regions were predicted with pyrodigal and annotated with a custom program. Equid studies were identified from run labels.
- **Outputs:** Gene content was recorded for each mobile element, and cargo genes were recorded for each related satellite.

## Validation

_None._

## Follow-ups

*If a retroelement in equid gut bacteria rewrites the sequence and length of whole peptides…*

### Q1. Do rare useful peptides escape further rewriting and persist as stable new genes?

A retroelement that rewrites whole peptides could give bacteria a dedicated way to make new genes. Laboratory libraries show that some random peptides can benefit bacteria [8], but here any useful variant risks being overwritten. In a *Bordetella* phage, efficient rewriting requires hairpin-forming DNA beside the target [9], so a peptide gene that lost its own hairpins might keep its latest sequence. Even if most variants are neutral, such escapes could help explain how peptide families diversify behind a conserved leader.

### Q2. Do this retroelement and related ones change sequence length by slipping at the adenines they miscopy?

Insertions and deletions are usually accidents, but a template might program them along with substitutions. In vitro, a *Bordetella* phage reverse transcriptase adds the correct nucleotide least efficiently opposite adenine [10], and other reverse transcriptases can miscopy or skip modified RNA bases [11]. If ordinary adenine poses a similar obstacle here, the new strand might slip, dropping or repeating nucleotides. An answer could show whether frequent length change is this retroelement’s specialty or a common error that folded proteins tolerate poorly.

## Data sources

### D1. Diversified-locus metagenome

Fecal metagenome of a wild equid, labeled Asiatic wild ass, containing the diversified locus

- [SRR19135263](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19135263)
- [PRJNA784453](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA784453)

### D2. DGR-bearing metagenome runs

Gut metagenome and RNA runs with five or more read pairs joining cores to the second hairpin or *avd* (21 of the 24, plus SRR37948339; SRR19135263 is listed above)

- [SRR19135266](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19135266)
- [SRR19135261](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19135261)
- [ERR11637135](https://www.ebi.ac.uk/ena/browser/view/ERR11637135)
- [ERR11637140](https://www.ebi.ac.uk/ena/browser/view/ERR11637140)
- [SRR21576026](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21576026)
- [SRR21575998](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21575998)
- [SRR25429273](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25429273)
- [SRR37948339](https://www.ncbi.nlm.nih.gov/sra/?term=SRR37948339)
- [SRR22093164](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22093164)
- [ERR6929703](https://www.ebi.ac.uk/ena/browser/view/ERR6929703)
- [ERR6929714](https://www.ebi.ac.uk/ena/browser/view/ERR6929714)
- [ERR6929712](https://www.ebi.ac.uk/ena/browser/view/ERR6929712)
- [SRR38055392](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38055392)
- [SRR38055374](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38055374)
- [SRR38055385](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38055385)
- [SRR19882019](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19882019)
- [SRR38453732](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453732)
- [SRR38453734](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453734)
- [SRR18314292](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18314292)
- [SRR24630995](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630995)
- [SRR24630994](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630994)
- [SRR40869567](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40869567)

### D3. Plasmid long reads

HiFi reads carrying the whole cassette on a 9.28-kb circular plasmid (a run filed as the horse nematode *Coronocyclus labiatus*; the plasmid’s host is unnamed)

- [ERR11658728](https://www.ebi.ac.uk/ena/browser/view/ERR11658728)

### D4. Horse-herd and donkey projects

Nanopore runs of one horse herd, and the project of the donkey run SRR22093164

- [PRJNA788958](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA788958)
- [PRJNA894235](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA894235)

### D5. Elephant gut metagenomes

*Loxodonta africana* gut metagenomes containing the DGR genes, a template, and three cores beside the cassette

- [PRJNA910109](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA910109)
- [SRR22576120](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22576120)
- [PRJNA1452568](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1452568)
- [SRR38067767](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38067767)
- [SRR38067765](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38067765)

### D6. Related satellite genomes

Bacterial genomes with satellites sharing the large terminase; cargo at the cassette’s position compared

- [GCA_030527645.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030527645.1/)
- [GCA_002358875.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002358875.1/)
- [GCA_964439295.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964439295.1/)
- [GCF_021531715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_021531715.1/)
- [GCF_019355395.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_019355395.1/)
- [GCF_014202755.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_014202755.1/)
- [GCA_012719745.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_012719745.1/)
- [GCA_021201235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021201235.1/)
- [GCA_021203065.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_021203065.1/)
- [GCA_004563405.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004563405.1/)
- [GCA_018713365.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_018713365.1/)
- [GCA_020859985.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020859985.1/)

### D7. Gut metatranscriptomes

Public gut runs filed as RNA with reads of the cassette’s end motif

- [SRR14039741](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039741)
- [SRR14039742](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039742)
- [SRR14039744](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039744)
- [SRR24630988](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630988)
- [SRR24630990](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630990)
- [SRR24630991](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630991)
- [SRR24630992](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630992)
- [SRR24630993](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630993)
- [SRR24630994](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630994)
- [SRR24630995](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630995)
- [SRR24630996](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630996)
- [SRR24630997](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24630997)
- [SRR25644099](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25644099)
- [SRR25644100](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25644100)
- [SRR25644101](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25644101)
- [SRR25644102](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25644102)
- [SRR35790152](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35790152)
- [SRR35790153](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35790153)
- [SRR35790155](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35790155)
- [SRR35790157](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35790157)
- [SRR38453721](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453721)
- [SRR38453722](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453722)
- [SRR38453723](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453723)
- [SRR38453724](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453724)
- [SRR38453728](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453728)
- [SRR38453729](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453729)
- [SRR38453730](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453730)
- [SRR38453731](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453731)
- [SRR38453732](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453732)
- [SRR38453733](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453733)
- [SRR38453734](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453734)
- [SRR38453735](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38453735)

## References

1. Li et al. 2010, Proceedings of the National Academy of Sciences. “Catalytic promiscuity in the biosynthesis of cyclic peptide secondary metabolites in planktonic marine cyanobacteria.” In *Prochlorococcus* MIT9313, one promiscuous enzyme converted up to 29 different ribosomal precursor peptides into polycyclic lantipeptides with highly diverse ring topologies. [Link](https://doi.org/10.1073/pnas.0913677107)
2. Laurenceau et al. 2020, bioRxiv. “Association of lanthipeptide genes with TnpA REP transposases in marine picocyanobacteria.” TnpA REP transposases co-localized with prochlorosin genes in marine picocyanobacteria and were proposed to diversify them, though later phylogenies did not give strong evidence for or against a causal role. [Link](https://doi.org/10.1101/2020.03.09.984088)
3. Macadangdang et al. 2025, Science. “Targeted protein evolution in the gut microbiome by diversity-generating retroelements.” *Bacteroides* DGRs in the human gut diversified ligand-binding residues of type V pilus adhesive components, were horizontally transferred, and were actively diversifying in vaginally delivered infants. [Link](https://doi.org/10.1126/science.adv2111)
4. Laurenceau et al. 2025, bioRxiv. “Harnessing Diversity Generating Retroelements for in vivo targeted hyper-mutagenesis.” Coupling diversity-generating retroelements to recombineering (DGRec) enabled adenine-targeted diversification of chosen *E. coli* sequences, yielding λ GpJ and *lamB* variants altering infection. [Link](https://doi.org/10.1101/2025.03.24.644984)
5. Wu et al. 2017, Nucleic Acids Research. “Diversity-generating retroelements: natural variation, classification and evolution inferred from a large-scale genomic survey.” A GenBank survey identified over 350 unique putatively functional DGRs and classified their target genes, variable repeats, and cassette architectures, adding two accessory genes. [Link](https://doi.org/10.1093/nar/gkx1150)
6. Alqurainy et al. 2023, Cell Host & Microbe. “A widespread family of phage-inducible chromosomal islands only steals bacteriophage tails to spread in nature.” Identified capsid-forming PICIs that encoded their own small-capsid and packaging proteins, borrowed only phage tails, and arose independently at least three times. [Link](https://doi.org/10.1016/j.chom.2022.12.001)
7. Fillol-Salom et al. 2022, Cell. “Bacteriophages benefit from mobilizing pathogenicity islands encoding immune systems against competitors.” Phage-inducible chromosomal islands carried an extensive arsenal of defense mechanisms and were disseminated within and between genera by helper phages. [Link](https://doi.org/10.1016/j.cell.2022.07.014)
8. Knopp et al. 2019, mBio. “De Novo Emergence of Peptides That Confer Antibiotic Resistance.” Peptides selected from fully random synthetic expression libraries protected bacteria from aminoglycoside antibiotics, supporting the idea that expressed noncoding sequences could give rise to new genes. [Link](https://doi.org/10.1128/mbio.00837-19)
9. Guo et al. 2011, PLoS Genetics. “Target Site Recognition by a Diversity-Generating Retroelement.” In *Bordetella* phage BPP-1, efficient rewriting required a 24-base-pair sequence that lay just downstream of the variable region and contained inverted repeats that formed a hairpin or cruciform. [Link](https://doi.org/10.1371/journal.pgen.1002414)
10. Handa et al. 2020, Nucleic Acids Research. “Determinants of adenine-mutagenesis in diversity-generating retroelements.” In vitro, the reverse transcriptase complex of a *Bordetella* phage retroelement incorporated correct nucleotides inefficiently opposite all template bases and least efficiently opposite adenine. [Link](https://doi.org/10.1093/nar/gkaa1240)
11. Werner et al. 2020, Nucleic Acids Research. “Machine learning of reverse transcription signatures of variegated polymerases allows mapping and discrimination of methylated purines in limited transcriptomes.” Reverse transcription of RNA containing modified bases produced misincorporation, arrest, or nucleotide skipping, in patterns that differed among 13 enzymes. [Link](https://doi.org/10.1093/nar/gkaa113)

## Related conjectures

- [128. A reverse transcriptase in gut *Alistipes* bacteria may mutate surface-protein genes by recopying their 3′ ends](../../05-genome-rearrangement/128-hypervariable-bacterial-gene-ends/conjecture.md)
- [9. A mouse gut bacterium may vary a surface protein by accurately copying dozens of stored templates](../../05-genome-rearrangement/009-stored-templates-for-one-gene/conjecture.md)
- [78. Some giant phages may diversify a protein by copying stored DNA cassettes into its gene](../../05-genome-rearrangement/078-cassette-arrays-in-giant-phages/conjecture.md)
- [112. Horse gut bacteria may use distinct DNA sequences to encode near-exact fragments of host antibodies](../../07-cellular-complexity/112-antibody-fragments-in-gut-bacteria/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). A diversity-generating retroelement in equid gut bacteria may rewrite entire peptide cores behind a conserved leader (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/95

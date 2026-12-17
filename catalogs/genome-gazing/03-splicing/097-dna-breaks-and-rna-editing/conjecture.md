---
id: 97
title: "Nicks or labile bases in template-strand DNA may mark RNA editing sites in *Filamoeba* mitochondria"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Protists and algae", "RNA editing", "Chromosome biology", "Organelles and symbiosis", "RNA editing and modification", "Mitochondria", "Protists", "RNA biology", "Mitochondrial genetics", "template strand", "transcription", "Filamoeba amoebae and a sister species", "Microbes", "Genes and RNA", "Evolution", "RNA reads", "DNA reads", "Genomes"]
related: [93, 5, 2, 57]
version: 3
released_at: "2026-12-17T16:19:50Z"
source: "https://conjectures.claude.com/genome-gazing/97"
---

# 97. Nicks or labile bases in template-strand DNA may mark RNA editing sites in *Filamoeba* mitochondria

## Teaser

In extracted DNA, fragments of the template strand end precisely at many of the 427 sites where *Filamoeba* mitochondrial RNA gains or loses nucleotides.

## Significance if true

Some mitochondria edit their RNA by inserting or deleting nucleotides at specific sites. Like other transcripts, this RNA is thought to be copied from an unbroken DNA template. If the conjecture is correct, the template strand in the amoeba *Filamoeba* would be nicked or easily broken at the editing sites. Beyond marking these sites, the breaks could create edits by making RNA polymerase repeat or skip nucleotides. DNA would then carry information in its breaks as well as in its sequence.

## Summary

The amoeba *Filamoeba* edits its mitochondrial RNA at sites that may be marked by breaks or weak points in the DNA. Earlier clues came from the slime mold *Physarum*, where mitochondrial RNA editing inserts nucleotides during transcription and appears to require factors bound to native DNA [1][2]. Insertion of C needs only a short flanking sequence, and nicks in lab-made templates were speculated to aid site recognition by pausing the polymerase [3]. The native DNA has been proposed to carry a mark that directs the polymerase [4], although *Physarum* mitochondrial DNA was not appreciably nicked at editing sites [5]. Single-strand breaks can fragment *Physarum* mitochondrial DNA in vitro, in a process related to macroplasmodial senescence [6]. Public RNA and DNA reads from near-identical *Filamoeba* strains now reveal 427 mitochondrial editing sites, at which the RNA differs from the DNA by an insertion or deletion. In DNA extracted by several laboratories, fragments of the template strand end precisely at many of these sites, as expected if the strand breaks there (Fig. 1a). For example, sheared DNA from two cultures had 1,719 template 5′ ends on 159 sites that could be located exactly (Fig. 1b), compared with 183 on the preceding nucleotides and none on the following ones. A nick or a labile (easily cleaved) base in the template strand may thus mark where *Filamoeba* mitochondrial RNA is edited (Fig. 1a).

![An unbroken Physarum template is compared with a Filamoeba template that has a proposed nick or labile base where DNA fragments end and the RNA gains or loses a nucleotide, above bars showing that template ends pile up on editing sites and that a related amoeba keeps the pileups where it needs an edit.](figures/figure.svg)

**Fig. 1.** Nicks or labile bases in template-strand DNA may mark editing sites (yellow bands), where *Filamoeba* mitochondrial RNA gains (+) or loses (×) nucleotides. (a) *Physarum* DNA is not appreciably nicked at editing sites. In DNA extracted from *Filamoeba*, by contrast, template fragments (orange) end on many sites, although other template fragments cross them. Solid outlines show observations, and dashed outlines show proposals. (b) In sheared *Filamoeba* DNA from two cultures, 1,719 template 5′ ends fell on 159 exactly located editing sites, compared with 183 on the preceding nucleotides and none on the following ones (controls). (c) Bars give the percentage of sites with a pileup (at least 10 fragment ends) in a related amoeba. Pileups occurred at 240 of 272 sites (88%) where reading frames still require an edit, compared with 1 of 23 control sites (4%) where the DNA already has the edited length.

## Outcome

_None._

## Evidence

### E1. RNA and DNA reads from near-identical *Filamoeba* strains show that mitochondrial transcripts differ from the genome by an insertion or deletion at 427 sites.

The circular 55-kb mitochondrial genome of *Filamoeba* was assembled from DNA sequenced incidentally in a culture of the cyanobacterium *Tolypothrix*. RNA reads differed from this genome by 268 insertions and 159 deletions, mostly of single nucleotides (Fig. 2). Many of the insertions doubled an adjacent nucleotide, as do about 500 mitochondrial insertions in the heterolobosean amoeba BB2, for which polymerase slippage was proposed [7]. With the *Filamoeba* sites pooled, 95–99% of RNA reads had the edited sequence, compared with only about 0.1% of DNA reads (Fig. 2). RNA from the cultured strain ATCC 50430, which covered about 30 of the sites, was also edited in 188 of the 197 cases in which a read crossed a site. RNA with the edited sequence could instead arise without editing, by transcription of a minority of genomes that already have this sequence. However, there are roughly 20–40 mitochondrial genomes per nuclear genome, so one such copy among them would supply 2.5–5% of DNA reads. The far lower share observed, about 0.1%, argues against a minority of that size.

![A drawing of Filamoeba mitochondrial RNA against its DNA marks an insertion (268 sites) and a deletion (159 sites), and bars show the edited sequence in 95–99% of RNA reads and 188 of 197 site crossings in strain ATCC 50430, but in about 0.1% of DNA reads, below the 2.5–5% expected if one of 20–40 genome copies had the edits.](figures/ev-edits-chart.svg)

**Fig. 2.** *Filamoeba* mitochondrial RNA differs from the genome at 427 sites. The upper diagram illustrates these insertions and deletions, mostly of single nucleotides. Bars below show the percentage of reads with the edited sequence, and pale ends span ranges. With sites pooled, 95–99% of RNA reads were edited, as were 188 of 197 crossings (instances of a read spanning a site) in strain ATCC 50430. About 0.1% of control DNA reads from near-identical strains had the edits, below the 2.5–5% expected (dashed bar) if one of roughly 20–40 mitochondrial genomes per nuclear genome already carried them.

**Limitations.** DNA polymorphism remains a possible, though weak, explanation at some sites, because the RNA and DNA came from different strains. Two samples each had one of the apparent RNA edits already in their DNA, but these cases involve at most two of the 427 sites.

- **Data:** Culture RNA reads (D2); Sheared culture DNA (D3); Nanopore long reads (D5)
- **Inputs:** RNA runs SRR7810662 and SRR7760234, which were used to map sites, RNA run SRR7851423, and ATCC 50430 RNA run SRR1296773 (PRJNA248394, MMETSP0413). Sheared DNA runs SRR29892608 and SRR29871221, and Tn5 DNA runs SRR30949253 and SRR30949377. The mitochondrial genome assembled from nanopore run SRR29892607 (27% GC; 45,561 positions covered by at least four RNA reads).
- **Method:** A custom Smith–Waterman program aligned the short reads (12-mer index, match +2, mismatch −4, gap opening penalty 6, extension penalty 1), retaining alignments with at least 40 matches and at most 8% mismatches plus indels. Indels were left-normalized and were ignored within 10 nucleotides of a read end. An indel was counted as an editing site if it occurred in at least three RNA reads and made up at least 30% of RNA depth and at most 5% of DNA depth. Reads that crossed a site with 10-nucleotide margins were scored as edited or unedited, in separate counts for RNA and DNA.
- **Outputs:** Position, type, and length of each of the 427 edits, and numbers of edited and unedited crossings in each sequencing run.

### E2. Reads of DNA extracted in several laboratories reveal pileups of template-strand 5′ ends at many of these editing sites.

Fragment ends were counted around the editing sites, where a template break would produce a pileup of ends on one nucleotide. In sheared DNA from two cultures, 1,719 template 5′ ends fell on 159 exactly located sites (Fig. 3a), compared with 183 on the preceding nucleotides and none on the following ones. Two controls argue against an artifact of misalignment at indels or of local sequence. First, coding-strand ends did not peak on the sites, although they rose about threefold nearby. Second, ends were not enriched where a site’s seven-nucleotide sequence occurred in other genomes from the same samples. Nor did fragments with a 5′ end on a site come from edited RNA, as all 228 DNA reads that started on one site and crossed the previous one were unedited. The template pileups recurred in five other sequencing projects (200 ends, compared with 2.8 expected; Fig. 3b) and in one of the bisulfite libraries from another laboratory. If pileups mark edits, moreover, they should be conserved only where an edit is needed. Indeed, a related amoeba had pileups at 240 of 272 sites where its reading frames still require an edit (three-nucleotide edits were excluded). By contrast, it had a pileup at only 1 of 23 sites (mostly deletion sites) where its DNA already has the edited length, near the 6% background rate (Fig. 1c). Among deletions alone, it had pileups at 73 of 77 sites that still require an edit and at 1 of 21 that do not. In RNA of close strains, 55 of 56 sites with strong pileups were edited, most of them scored on few reads. A nick or labile base in the template is thus proposed to mark each editing site. In *Physarum*, nicks in lab-made templates were hypothesized to cause deletions ending at editing sites and to pause the polymerase [3].

![Columns on a template strand, above DNA fragments whose 5′ ends line up at a proposed break, show 1,719 ends on editing sites against 183 and 0 on adjacent nucleotides, and a second chart shows 200 ends against 2.8 expected in five other projects.](figures/ev-ends-chart.svg)

**Fig. 3.** Template-strand 5′ ends pile up on many *Filamoeba* mitochondrial RNA editing sites, as expected if the strand breaks there. (a) In sheared DNA from two cultures, 1,719 ends fell on 159 exactly located sites. The controls, the nucleotides preceding and following each site in the RNA’s orientation, had 183 and none, respectively. The drawing below shows DNA fragments ending at a proposed break. (b) In five other sequencing projects, 200 template 5′ ends fell on editing sites (up to 150 examined), compared with 2.8 expected from coding-strand 5′ ends (dashed outline). The panels use separate scales.

**Limitations.** Template breaks could result from editing or polymerase pausing rather than specify the edits. Many editing sites (169 of 427) lacked pileups, and some pileups (51 of 225) lay outside mapped sites.

- **Data:** Sheared culture DNA (D3); Culture RNA reads (D2); Related amoeba DNA and RNA (D6)
- **Inputs:** Sheared DNA runs SRR29892608 and SRR29871221. Another laboratory’s strand-specific bisulfite runs from rice roots (SRR20325839–SRR20325842, SRR20324962), and DNA reads from five other projects (PRJNA1404837, annotated as amplicon, PRJNA1070413, PRJNA1473014, PRJNA1081637, and PRJNA1316758). For the related amoeba, Hi-C runs SRR13364270 and SRR13364276 (one tardigrade sample, with contigs from the first run), 20 ligation runs from rush roots (PRJNA1358281), and 49 RNA runs from soils and roots (36 from PRJNA893703).
- **Method:** A custom program counted template 5′ ends at positions −4 to +4 around each site in sheared DNA (about 20-fold depth), allowing at most two clipped 5′ nucleotides. A different program analyzed the five other projects (15 runs, up to 150 unambiguous sites outside rRNA), with expected ends derived from coding-strand starts. Of the 200 ends in these projects, 118 came from PRJNA1404837. The 159 sites comprised 129 doublings of a lone nucleotide and 30 single-nucleotide deletions with one possible alignment. Controls were adjacent positions, coding-strand ends (counted under a separate rule), and matching seven-nucleotide sequences in other genomes. The count of 225 pileups excluded a region at 32–34 kb. In the related amoeba, edits were inferred from reading frames and compared with RNA of close strains, and 14 three-nucleotide edits (11 with pileups) were excluded because reading frames cannot show them. A pileup in this amoeba required 10 ends, except in the enrichment test, which used the preset cutoff of 4 ends. The 10-end cutoff, the bisulfite analysis and the exclusion of three-nucleotide edits were exploratory.
- **Outputs:** Numbers of template 5′ ends by position, edit type and run, and a classification of the pileups outside mapped sites.

### E3. Tn5 transposase libraries further suggest that, in extracted or lysed material, most template strands are broken or breakable at an average editing site.

Tn5-generated fragments that end just downstream of a template break are expected to be missing from the library, so the frequency of breakage was estimated indirectly, from a depletion of Tn5 ends rather than from a pileup. In *Filamoeba* mitochondrial DNA from duckweed cultures, Tn5 ends were strongly depleted after sites where the RNA doubles or lacks a nucleotide, but not clearly after matched unedited positions (Fig. 4a). A lesion that blocks DNA polymerase on an unbroken strand could also cause such depletion, but only over about 8 nucleotides. Instead, ends were still scarce 13–15 nucleotides after doublings (2 ends, compared with 29 expected), which argues against such a lesion. Modeling the depletion suggested that 93–96% of template molecules in these cultures were broken or breakable at an average site (Fig. 4b). In a sister species, sequenced incidentally in one ATAC-seq project on lysed tomato root nuclei, the depletion recurred at homologous sites and gave a corresponding estimate of 88%. Likewise, in a single Hi-C analysis of fixed cells from the related amoeba with conserved pileups, template strands rarely crossed sites with pileups (median, 2.4% as often as coding strands). Estimates remained high across 26 short-read DNA runs, with 84–97% of templates broken or breakable, depending on the library (Fig. 4b).

![A 15-nucleotide window follows an editing site on intact and broken templates. Columns show 10 Tn5 ends against 142 expected after doublings and 2 against 56 after deletions, and modeled shares of broken or breakable templates are 93–96% in Filamoeba, 88% in a sister species and 84–97% across 26 short-read DNA runs.](figures/ev-depletion-chart.svg)

**Fig. 4.** Depletion of Tn5 transposase fragment ends suggests that, in extracted or lysed material, most mitochondrial template strands are broken or breakable at an average RNA editing site. (a) Ends should be missing just downstream of breaks. In *Filamoeba* DNA from duckweed cultures, 10 ends lay within 15 nucleotides after doublings and 2 after deletions, compared with 142 and 56 expected from positions away from sites. (b) Modeling this depletion gives rough estimates of 93–96% broken or breakable templates in these cultures, 88% in a sister species, and 84–97% across 26 DNA sequencing runs. Lighter segments span ranges.

**Limitations.** Missing Tn5 ends need not reflect template breaks in living cells. Template fragments crossed editing sites as often as coding fragments in sheared libraries, so inferring breakage assumes that enzymes sealed those breaks during library preparation.

- **Data:** Duckweed Tn5 DNA (D4); Tomato root multiome (D7); Nanopore long reads (D5); Related amoeba DNA and RNA (D6)
- **Inputs:** Tn5 runs SRR30949253 and SRR30949377 from duckweed cultures. Sister-species reads from tomato multiome ATAC-seq runs SRR40804775 and SRR40804782 (PRJNA1533559), scored at 112 doublings and 38 deletions. Sheared DNA runs SRR29892608 and SRR29871221, nanopore run SRR29892607, and Hi-C run SRR13364270 from the related amoeba.
- **Method:** The duckweed library type was identified from adapter read-through, and sites in the sister species were assigned by homology. A custom program computed expected end counts from a model trained on positions at least 12–14 nucleotides from editing sites, and a separate calculation for the duckweed libraries used a uniform background of 0.094 right-hand fragment ends per position. A logistic curve was fitted to observed against expected ends at offsets of 3–16 nucleotides. Control positions were matched under two preset rules.
- **Outputs:** Observed and expected numbers of fragment ends after editing sites, by edit type and dataset, and modeled fractions of broken or breakable template molecules.

### E4. Reads of tRNA precursors show that editing also restores the T loop of most mitochondrial tRNAs, with template 5′ ends lying one nucleotide before the insertion.

Of the 24 tRNA genes in *Filamoeba* mitochondria, 17 encode one T where the T loop requires two. As in *Physarum* and *Didymium* mitochondria [8], an insertion supplies the missing T (U in the transcript), which appeared in RNA reads from 16 of these genes and in a single read from the seventeenth (Fig. 5a). Outside T loops, by contrast, the same two-T motif arose by insertion at only 1 of its 23 occurrences. Template 5′ ends piled up at many of the edited loops, and the exact position of these ends bears on a further proposal: that breaks also specify the edits. In one untested mechanism, RNA polymerase would skip a nucleotide at a template gap, as the T7 enzyme does in vitro [9], and would double an A, C, or G present on both sides of a break (an overlap). An overlap requires a 5′ end on the doubled nucleotide, which is where ends usually lie. T loops were an exception, with only 2 ends on the doubled T, compared with 161 on the preceding G (Fig. 5b). In a separate count, ends on the preceding nucleotide were rare where T was inserted before A or G but predominated where, as in the loops, a lone T was inserted before C (130 ends, compared with 2 on the T). The overlap mechanism therefore cannot extend to a T inserted before C and cannot be the general rule.

![A gene's GTC becomes GUUC in the T loop of a tRNA cloverleaf, bars show that insertion makes the two-T motif in the T loops of 17 of 24 tRNA genes against 1 of 23 occurrences outside T loops, and columns above an alignment of gene and RNA show 161 template 5′ ends on the preceding G against 2 on the doubled T.](figures/ev-trna-chart.svg)

**Fig. 5.** Editing restores the T loop of most *Filamoeba* mitochondrial tRNAs. (a) An inserted U completes the two-T motif (UU in tRNA precursors). Insertion made this motif in 17 of 24 T loops (one supported by a single read), compared with 1 of 23 occurrences outside T loops (control). (b) At edited loops, 2 template-strand DNA 5′ ends lie on the doubled T (the encoded T that editing duplicates), compared with 161 on the preceding G, whereas ends at other insertions usually lie on the doubled nucleotide. Six edited loops lacked a pileup of ends. Sequences follow the coding strand.

**Limitations.** Polymerase slippage or a sequence-reading factor, rather than breaks themselves, could specify the edits. At most about 0.15% of RNA reads were unedited at adjacent sites, although 4–7% of templates are modeled as unbroken per site.

- **Data:** Nanopore long reads (D5); Culture RNA reads (D2)
- **Inputs:** The 24 tRNA genes of the *Filamoeba* mitochondrial genome assembled from SRR29892607, and about 54 Gb of public reads aligned to that genome. For gaps and overlaps, the sheared, bisulfite, Tn5, and nanopore runs listed above, and single-stranded libraries ERR16093715, ERR16093716, ERR16093718, and ERR16093720 from dog bone (PRJEB90148; related strain, about 5% divergent) and ERR13950609 from lake sediment (second laboratory).
- **Method:** RNA and DNA reads were compared across the T loop of each tRNA gene, with occurrences of the same two-T motif outside T loops as the control. Template-strand ends were then counted at the positions around each inserted T. Separate analyses scored the sequence flanking editing sites and assessed gaps and overlaps from the positions at which template fragments ended or resumed.
- **Outputs:** Presence of the T-loop insertion and fraction of edited reads for each tRNA gene, and numbers of template ends on and before the inserted T.

## Validation

_None._

## Follow-ups

*If nicks or labile bases in template DNA mark RNA editing sites in Filamoeba mitochondria…*

### Q1. Does edited RNA itself guide where each new template strand is marked?

Replication copies sequence but not breaks, so inheriting hundreds of marks may require a memory outside DNA. Edited RNA could supply this memory, much as RNA programs genome rearrangement [10] in the ciliate *Oxytricha*. Transcripts can pair with a parental strand of replicating mitochondrial DNA [11] in mammals, and pairing instead with the new template strand in *Filamoeba* would expose each insertion or deletion as a bulge for an enzyme to mark. An answer could show whether edits perpetuate themselves, and why marks and edits appear to evolve together.

### Q2. Does *Filamoeba* keep unmarked master copies of its mitochondrial genome for replication?

A genome that is broken in order to be read may be hazardous to copy. In fission yeast, replication typically turns unrepaired nicks into double-strand breaks [12], a risk that *Filamoeba* could face at hundreds of sites. Unless marks are sealed first, replication might rely on untranscribed master copies, perhaps explaining the estimated 4–7% of templates left unbroken at an average site. Finding such copies could reveal, within one organelle, a counterpart to the separate germline and somatic genomes [13] of the ciliate *Paramecium*.

## Data sources

### D1. *Filamoeba nolandi* RNA

Transcriptome reads of strain ATCC 50430 (MMETSP0413)

- [SRR1296773](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1296773)
- [PRJNA248394](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA248394)

### D2. Culture RNA reads

RNA reads from cultures carrying near-identical *Filamoeba*; SRR7810662 and SRR7760234 were used for the edit map

- [SRR7810662](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7810662)
- [SRR7760234](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7760234)
- [SRR7851423](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7851423)

### D3. Sheared culture DNA

Short DNA reads from two cultures carrying near-identical *Filamoeba*

- [SRR29892608](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29892608)
- [SRR29871221](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29871221)

### D4. Duckweed Tn5 DNA

Tn5 DNA libraries from duckweed cultures carrying *Filamoeba*

- [SRR30949253](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30949253)
- [SRR30949377](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30949377)

### D5. Nanopore long reads

Long DNA reads; source of the mitochondrial ring and sister nanopore data

- [SRR29892607](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29892607)
- [SRR29871220](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29871220)
- [SRR29871651](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29871651)
- [SRR29894949](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29894949)

### D6. Related amoeba DNA and RNA

Hi-C reads of a tardigrade sample, ligation libraries of rush roots (SRR41019242, SRR41019246, SRR41019254, SRR41019276, SRR41019279–SRR41019290, SRR41019294, SRR41019301, SRR41019318, SRR41019321), and RNA reads of canola soil (SRR24105301, SRR24105312, SRR24105314, SRR24105321, SRR24105323, SRR24105335, SRR24105336, SRR24105345, SRR24105349, SRR24105355–SRR24105358, SRR24105361–SRR24105366, SRR24105368–SRR24105370, SRR24105372–SRR24105376, SRR24105379, SRR24105380, SRR24105382, SRR24105383, SRR24105387, SRR24105389, SRR24105390, SRR24105396, SRR24105398), cattail roots (SRR36184555, SRR36184575, SRR36184577, SRR36184578, SRR36184587, SRR36184588), wheat (ERR17205072, ERR17205073, ERR17205086), and four other soils

- [SRR13364270](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13364270)
- [SRR13364276](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13364276)
- [PRJNA1358281](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1358281)
- [PRJNA893703](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA893703)
- [PRJEB112563](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB112563)
- [SRR23353618](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23353618)
- [SRR5413693](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5413693)
- [DRR530173](https://www.ncbi.nlm.nih.gov/sra/?term=DRR530173)
- [ERR7598834](https://www.ebi.ac.uk/ena/browser/view/ERR7598834)

### D7. Tomato root multiome

ATAC and RNA reads of tomato root nuclei carrying a sister *Filamoeba* species

- [PRJNA1533559](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1533559)
- [SRR40804775](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40804775)
- [SRR40804778](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40804778)
- [SRR40804782](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40804782)
- [SRR40804783](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40804783)
- [SRR40804773](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40804773)
- [SRR40804776](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40804776)

## References

1. Byrne & Gott 2002, RNA. “Cotranscriptional editing of *Physarum* mitochondrial RNA requires local features of the native template.” Rearranged *Physarum* mitochondrial transcription complexes edited at natural sites, whereas exogenous deproteinized DNA did not support editing, implicating template-associated factors. [Link](https://doi.org/10.1017/s1355838202024081)
2. Gott et al. 2016, Genes. “Electroporation of DNA into *Physarum polycephalum* Mitochondria: Effects on Transcription and RNA Editing in Isolated Organelles.” DNA electroporated into *Physarum* mitochondria was transcribed but unedited, whereas endogenous transcripts stayed edited, consistent with cotranscriptional insertion requiring native-DNA-bound factors; deletion editing also occurs. [Link](https://doi.org/10.3390/genes7120128)
3. Rhee et al. 2009, RNA. “Distinct roles for sequences upstream of and downstream from *Physarum* editing sites.” Chimeric templates showed that C insertion in *Physarum* mitochondria required only about 9 bp flanking each site, with upstream and downstream sequences governing distinct editing steps. [Link](https://doi.org/10.1261/rna.1668309)
4. Chen et al. 2012, PLoS Computational Biology. “Comparison of Insertional RNA Editing in Myxomycetes.” Finding no elevated conservation near shared *Physarum*/*Didymium* editing sites, proposed that distant signals place a DNA marker near sites that directs RNA polymerase cotranscriptionally. [Link](https://doi.org/10.1371/journal.pcbi.1002400)
5. Byrne et al. 2002, The EMBO Journal. “Editing site recognition and nucleotide insertion are separable processes in *Physarum* mitochondria.” Examined *Physarum* mitochondrial editing and noted that mtDNA was not appreciably nicked at editing sites, arguing against template discontinuities defining inter-site deletions. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC137202/)
6. Abe et al. 2000, Current Genetics. “In vitro DNA fragmentation of mitochondrial DNA caused by single-stranded breakage related to macroplasmodial senescence of the true slime mold, *Physarum polycephalum*.” Single-strand breaks in *Physarum polycephalum* mitochondrial DNA caused its fragmentation in vitro and were related to the senescence of macroplasmodia. [Link](https://doi.org/10.1007/s002940050019)
7. Yang et al. 2017, Genome Biology and Evolution. “Mitochondrial Genome Evolution and a Novel RNA Editing System in Deep-Branching Heteroloboseids.” In the heterolobosean amoeba BB2, about 500 mitochondrial mononucleotide insertions, mostly G and matching an adjacent nucleotide, appeared accurate, efficient, and likely cotranscriptional. [Link](https://doi.org/10.1093/gbe/evx086)
8. Antes et al. 1998, Molecular and Cellular Biology. “Insertional Editing of Mitochondrial tRNAs of Physarum polycephalum and Didymium nigripes.” Mitochondrial tRNAs of *Physarum polycephalum* and *Didymium nigripes* carried single C or U insertions, with U inserted in T loops creating GUUC. [Link](https://pubmed.ncbi.nlm.nih.gov/9819437/)
9. Zhou et al. 1995, Cell. “T7 RNA polymerase bypass of large gaps on the template strand reveals a critical role of the nontemplate strand in elongation.” T7 RNA polymerase bypassed large gaps in the template strand, revealing a critical role for the nontemplate strand in transcriptional elongation. [Link](https://doi.org/10.1016/0092-8674%2895%2990030-6)
10. Lindblad et al. 2017, RNA. “Thousands of RNA-cached copies of whole chromosomes are present in the ciliate Oxytricha during development.” The ciliate *Oxytricha trifallax* made RNA copies of over 10,000 somatic chromosomes during development, and such copies had previously been found to program its genome rearrangement. [Link](https://doi.org/10.1261/rna.058511.116)
11. Reyes et al. 2013, Nucleic Acids Research. “Mitochondrial DNA replication proceeds via a ‘bootlace’ mechanism involving the incorporation of processed transcripts.” In mammalian mitochondria, processed transcripts were recovered from replication intermediates, supporting a model in which the transcripts hybridized to the lagging-strand template as the fork advanced. [Link](https://doi.org/10.1093/nar/gkt196)
12. Xu et al. 2024, Molecular Cell. “DNA nicks in both leading and lagging strand templates can trigger break-induced replication.” In fission yeast, enzyme-made nicks in either the leading- or the lagging-strand template were typically converted into double-strand breaks that were repaired by homologous recombination. [Link](https://doi.org/10.1016/j.molcel.2024.10.026)
13. Arnaiz et al. 2012, PLoS Genetics. “The Paramecium Germline Genome Provides a Niche for Intragenic Parasitic DNA: Evolutionary Dynamics of Internal Eliminated Sequences.” The germline genome of the ciliate *Paramecium tetraurelia* contained about 45,000 sequences that were excised during development of the separate somatic nucleus. [Link](https://doi.org/10.1371/journal.pgen.1002984)

## Related conjectures

- [93. Helical-repeat proteins of some testate amoebae may mark sites where editing adds adenosines to mitochondrial RNA](../../03-splicing/093-insertional-rna-editing-in-amoebae/conjecture.md)
- [5. Genes of the alga *Emiliania huxleyi* may carry a modified base mainly on their sense strand](../../01-genetic-codes/005-sense-strand-dna-mark/conjecture.md)
- [2. Frameshifted chloroplast genes in some *Cladophora* algae may yield in-frame mRNAs that lack the inserted nucleotides](../../03-splicing/002-frameshifted-chloroplast-genes/conjecture.md)
- [57. An uncultured kinetoplastid may insert guanosine or inosine, not just uridine, into its mitochondrial mRNAs](../../03-splicing/057-rna-editing-beyond-uridine/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Nicks or labile bases in template-strand DNA may mark RNA editing sites in *Filamoeba* mitochondria (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/97

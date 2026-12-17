---
id: 204
title: "Fruit flies may transcribe DNA from their resident *Wolbachia* bacteria and splice the resulting RNA"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Bacteria", "Invertebrates", "RNA processing", "Horizontal transfer", "Organelles and symbiosis", "Splicing and RNA processing", "Horizontal gene transfer", "Symbiosis", "Gene transfer", "Introns and inteins", "Insects", "RNA splicing", "Genome evolution", "Endosymbionts", "Wolbachia", "Fruit flies, carpenter ants, and Brugia malayi with their bacterial symbionts", "Animals", "Microbes", "Genes and RNA", "Evolution", "RNA reads", "DNA reads", "Genomes"]
related: [85, 254, 169, 37]
version: 1
released_at: "2026-12-17T16:21:00Z"
source: "https://conjectures.claude.com/genome-gazing/204"
---

# 204. Fruit flies may transcribe DNA from their resident *Wolbachia* bacteria and splice the resulting RNA

## Teaser

Although bacteria lack spliceosomes, some infected fly embryos contain *Wolbachia* RNA that has been spliced like a fly mRNA.

## Significance if true

The bacterium *Wolbachia* lives inside the cells of flies and other animals. Pieces of its DNA sometimes become inserted in host chromosomes, and the host can transcribe these inherited inserts. If the conjecture is correct, fruit flies would also transcribe DNA that comes directly from the bacteria they carry, so they would make and splice RNA that their own genome does not encode. Such transcription could be the first step of gene transfer from bacteria to animals.

## Summary

Inherited *Wolbachia* inserts can yield spliced transcripts [1], but in tobacco, where plastid DNA reaches somatic nuclei [2], a plastid-borne marker gene with a nuclear promoter can apparently be expressed without integrating [3]. Public RNA-seq data now reveal spliced RNA with *Wolbachia* sequence in some *Drosophila melanogaster* embryos. Where reads skipped part of the bacterial sequence, 270 of 277 gaps began with GT and ended with AG, as fly introns do. Embryos also contained antisense *Wolbachia* RNA, which in one stock nearly disappeared when the fly’s RNA polymerase II was inhibited with α-amanitin (5 sequenced fragments, compared with 325 in water-injected controls). Yet DNA reads from several stocks did not reveal any high-frequency insert from which the fly could make these RNAs. In comparisons between fly lines, spliced RNA was instead found only in infected flies, and its sequence matched the infecting strain. Flies may thus transcribe DNA from their living or lysed *Wolbachia* and splice the resulting RNA (Fig. 1a).

![Two fly cells compare an inherited Wolbachia insert, which is transcribed and spliced, with a dashed route from the DNA of resident Wolbachia through fly Pol II to the observed spliced RNA, above bars that show 270 of 277 RNA gaps with GT..AG ends against 3.9 by chance, and antisense fragments falling from 325 to 5 when fly Pol II is inhibited.](figures/figure.svg)

**Fig. 1.** Fruit flies may transcribe DNA from their resident *Wolbachia* bacteria and splice the RNA. (a) Inherited *Wolbachia* inserts in *Drosophila ananassae* chromosomes can yield spliced RNA. In infected *D. melanogaster*, spliced RNA was seen in some embryos and no high-frequency insert was found; fly RNA polymerase II (Pol II, yellow) may instead transcribe DNA that comes directly from living or lysed bacteria, although rare inserts remain possible. Solid outlines mark observations, and dashed outlines mark proposed steps. (b) In embryos of one stock, 270 of 277 gaps (stretches of *Wolbachia* sequence skipped by RNA reads) had the GT..AG ends of fly introns, compared with 3.9 expected by chance. (c) Bars count *Wolbachia* RNA fragments in embryos of one stock injected with water (control) or the Pol II inhibitor α-amanitin, summed over three libraries per treatment. Antisense fragments, which run opposite to bacterial genes and are an imperfect marker of fly transcription, fell from 325 to 5 with α-amanitin, whereas sense fragments, which include bacterial mRNA, fell from 409 to 126.

## Outcome

_None._

## Evidence

### E1. Bulk RNA-seq reveals host-like splice junctions in *Wolbachia* RNA from fly embryos, and also in symbiont RNA from some carpenter ant samples and a filarial worm.

Reads from *Drosophila melanogaster* embryos were aligned to the *Wolbachia* chromosome, so that any removed intron would appear as a gap. Although the alignment did not require a splice motif, 270 of 277 gaps in three libraries of one stock had the GT..AG ends of spliceosomal introns, compared with 3.9 expected by chance (Figs. 1b, 2). These libraries (PRJNA434761) are deposited as unfertilized eggs but contain zygotic and muscle mRNAs, so they include developing embryos. Such spliced reads accompanied infection, appearing in 10 of 13 infected wild-derived lines but in none of 7 uninfected lines. In the ten positive lines, the splice junctions were present in RNA but not in DNA. The GT..AG signature extended to several other host–symbiont pairs. In three fly libraries, it marked nearly all gaps in reads from a second symbiont, *Spiroplasma*. The signature also appeared in reads from the carpenter ant symbiont *Blochmannia*, mainly in one laboratory’s dissected embryonic tissue of *Camponotus floridanus* (Fig. 2) and in one egg library of *C. vicinus*. The filarial worm *Brugia malayi*, another *Wolbachia* host, required an extra precaution because its chromosomes carry inserts of the bacterium’s DNA [4]. After sequences matching worm genome assemblies were excluded, *Wolbachia*-enriched libraries still had GT..AG gaps at 926 sites, compared with 4 sites with control ends (CA..TC) that spliceosomes do not use (Fig. 2). Because bacteria lack spliceosomes, the GT..AG gaps point to splicing by the hosts.

![Below drawings of a host intron and a gap in a symbiont RNA read, both running from GT to AG, bars show that 270 of 277 distinct fly gap sites have GT..AG ends against 3.9 expected, 394 sites in one ant species against 9 expected, and 926 worm sites against 4 with CA..TC control ends.](figures/ev-splices-chart.svg)

**Fig. 2.** Bacterial symbiont RNA from some samples of three hosts has host-like splice junctions. The diagram compares a host intron with a gap, a stretch of symbiont DNA skipped by an RNA read. Bars count distinct gap sites with the GT..AG ends used by spliceosomes, which bacteria lack. These ends mark 270 of 277 sites in one fly stock and 394 sites in one ant species (one laboratory, mainly dissected tissue), compared with 3.9 and 9 expected by chance, respectively. In worms, 926 sites have GT..AG ends, compared with 4 that have CA..TC control ends, which spliceosomes do not use.

**Limitations.** Host-like junctions could reflect artifacts or bacterial transcripts that reach the spliceosome, rather than host transcription. Splicing was less widespread than predicted, passing a screen in only 10 of 115 studies of infected embryos.

- **Data:** Fly embryo RNA, Wolbachia (D1); Fly embryo RNA, Spiroplasma (D2); Carpenter ant RNA (D3); Brugia RNA and DNA (D4); Transinfected mosquito RNA (D6); Symbiont reference genomes (D7)
- **Inputs:** RNA-seq of fly embryos carrying *Spiroplasma* (PRJDB4469, PRJNA318373) or *Wolbachia* (PRJNA1028294, PRJNA989188, PRJNA1124981, PRJNA1035041), of oocytes and eggs labeled unfertilized (PRJNA434761), and of cured embryos (PRJNA474708). RNA-seq of embryos from 22 wild-derived fly lines and DNA reads for 20 of these lines (PRJNA36679). RNA of horn flies (PRJNA30967), mosquitoes and their cultured cells (three replication datasets, PRJNA413709, PRJNA1104688, and PRJNA835159), *C. floridanus* (PRJNA1370284), *C. vicinus* eggs (SRR29348377) and later stages (PRJNA1013310), ant queens (DRR632747, SRR330970, SRR330971), and *B. malayi* (PRJNA294263, 12 libraries enriched with *Wolbachia* baits, and SRR8871980). Symbiont genomes (GCA_000820525.2, AE017196.1, BX248583.1, CP125213.1, AE017321.1) and five worm assemblies (GCF_000002995.4, GCA_037903335.1, GCA_037903345.1, GCA_037903365.1, GCA_012070555.1).
- **Method:** To find gaps, a custom program placed the first and last 20 nucleotides of each read on the symbiont genome and recorded reads that skipped 20–10,000 nucleotides. The GT..AG counts for *D. melanogaster* and both ants came from other programs, independent of this one. In the worm, ambiguous junctions were assigned to GT..AG or CA..TC where possible, and sites were discarded when a 24-mer within 60 nucleotides of either end also occurred in a worm assembly. Random gaps, CA..TC ends, the opposite strand, mitochondrial RNA, and DNA reads served as controls. DNA reads from another project were used to type the wild-derived lines for infection, and one ambiguous line was counted as uninfected, as a published survey typed it (https://doi.org/10.1371/journal.pgen.1003129). The cutoffs and the ant replication test were specified in advance.
- **Outputs:** The position, terminal bases, strand, and read count of each gap, and the numbers of spliced and unspliced symbiont reads in each library.

### E2. Bulk RNA-seq of injected embryos from one fly stock shows that antisense *Wolbachia* RNA nearly disappears when the fly’s RNA polymerase II is inhibited.

Published reads from *D. melanogaster* embryos injected with water or with the polymerase II inhibitor α-amanitin [5] were reanalyzed to test whether the fly makes *Wolbachia* RNA. *Wolbachia* does make antisense RNA: two abundant transcripts overlap the capsid genes of its WO prophages in wMel-infected flies [6], and two strains in mosquito cells have antisense start sites in about 10% and 40% of their genes [7]. In these data, however, the bacterium’s own antisense RNA was a small share (after α-amanitin, about 4% of the remaining fragments on genes), so sequenced fragments antisense to *Wolbachia* genes served as an imperfect marker of host transcription. These fragments numbered 325 after water but only 5 after α-amanitin (Figs. 1c, 3), which also nearly eliminated the transcripts of four zygotic fly genes. Sense *Wolbachia* fragments, which include the bacterium’s mRNA, declined less steeply, from 409 to 126 (Figs. 1c, 3). Spliced *Wolbachia* reads fell from 21 to 0, in step with the antisense fragments, so their loss is not independent evidence. The drug had not simply removed the bacteria, because *Wolbachia* DNA was not lower in treated embryos. These results suggest that, in injected embryos of this stock, the fly’s polymerase II transcribes *Wolbachia* DNA.

![Beside a drawing of a Wolbachia gene and its antisense and sense RNA, bars show antisense fragments falling from 325 after water to 5 after α-amanitin, which inhibits fly Pol II, and sense fragments from 409 to 126.](figures/ev-amanitin-chart.svg)

**Fig. 3.** In *Drosophila melanogaster* embryos of one stock, antisense *Wolbachia* RNA nearly disappears when α-amanitin inhibits fly RNA polymerase II (Pol II). At left, Pol II may make antisense RNA (dashed arrow), which runs opposite to *Wolbachia* genes and is an imperfect marker of fly transcription, whereas sense RNA includes bacterial mRNA. At right, bars count sequenced *Wolbachia* RNA fragments from embryos injected with water (control) or α-amanitin, summed over three libraries per treatment. Antisense fragments fall from 325 after water to 5 after α-amanitin, whereas sense fragments decline less steeply, from 409 to 126.

**Limitations.** α-Amanitin could lower *Wolbachia* RNA indirectly, for example by arresting development. Depleting a fly transcription elongation factor did not mimic the drug, and other RNA tests gave contrary, though weak or inconclusive, results.

- **Data:** Fly embryo RNA, Wolbachia (D1); Symbiont reference genomes (D7)
- **Inputs:** Stranded poly(A) RNA-seq of embryos injected with water or 0.5 mg/ml α-amanitin (three libraries per treatment, each from 40 embryos) and DNA reads from the same study [5] (PRJEB80565). RNA-seq of uninjected embryos (PRJNA800800, PRJNA1159703, PRJNA870928, PRJEB15518). The chromosome of *Wolbachia* strain wMel (AE017196.1).
- **Method:** The original study injected the embryos before nuclear cycle 8 and collected them at cycle 14 [5]. *Wolbachia* reads were identified with a custom program, which required a unique 23-mer and no more than two mismatches in 60 nucleotides. Every fragment was counted once, as sense or antisense to the bacterial genes. To estimate bacterial mRNA, host-made RNA was assumed to come equally from both strands, and antisense fragments were subtracted from sense fragments at about 50 genes, those most highly expressed in oocytes and sterile eggs of another stock. Short RNAs (PRO-cap and csRNA-seq) were examined in five tests specified in advance, with one expectation set post hoc.
- **Outputs:** Counts of antisense fragments, sense fragments, spliced reads, and control reads in each RNA library, and *Wolbachia* read depth relative to fly depth in each DNA library.

### E3. RNA sequencing of uninjected flies shows signs of host capping and polyadenylation on *Wolbachia* RNA, each in one stock, and links the spliced RNA to the infecting strain.

Because injecting embryos could itself release bacterial DNA, uninjected embryos were examined for three marks of a host transcript: capping, polyadenylation, and splicing. At the 5′ end, the host adds a cap, which RAMPAGE sequencing records as an untemplated G. In the ISO1 stock, 20 of 22 spliced *Wolbachia* fragments began with this G, compared with 6–9% of fragments starting at bacterial promoters. At the 3′ end, the host adds a poly(A) tail after the signal AAUAAA. In single-embryo RNA-seq of a *w1118* stock, this signal preceded 54% of poly(A) sites on antisense *Wolbachia* RNA, compared with 3% expected by chance. Long Nanopore cDNA reads from another laboratory’s *w1118* embryos showed the third mark, splicing, in 5 of 221 *Wolbachia* molecules, one of which had eight splice junctions. An old insert shared among fly stocks could also yield RNA with these marks, but its sequence would not depend on the infecting *Wolbachia* strain. Yet at positions where strains wMelCS and wMel differ, spliced reads from other studies carried the wMelCS allele in 11 of 11 observations from flies with wMelCS but in only 1 of 29 from flies with wMel. This match to the infecting strain argues against an old, shared insert.

**Limitations.** A recent *Wolbachia* DNA insert in each infected stock could still explain the strain match. Spliced RNA did not track bacterial load, was rare outside embryos, and was in nuclei less often than predicted.

- **Data:** Fly embryo RNA, Wolbachia (D1)
- **Inputs:** Two RAMPAGE series of ISO1 embryos from one laboratory (PRJNA351827, PRJNA155825). RNA-seq of single *w1118* eggs and embryos (PRJNA527284). Nanopore cDNA of *w1118* embryos (PRJNA841496) and a second Nanopore dataset (PRJNA771049). RNA-seq of flies carrying wMelCS (PRJNA1028294, PRJNA434761) or wMel (PRJEB15518), of oocytes (SRR6760226) and of unfertilized eggs (PRJNA1077255). CAGE of *Drosophila* Genetic Reference Panel lines (PRJEB14165) and embryo RNA-seq of wild-derived lines (PRJEB13953). Single-nucleus RNA-seq of embryos and adults.
- **Method:** The 5′ end of each cap-selected RAMPAGE read was checked for a single untemplated G, and starts at a genomic G were omitted. The first series was used to choose this measure, and the second (8 of the 22 fragments) was used to test it. AAUAAA was sought 10–35 nucleotides upstream of 291 antisense poly(A) sites and of control positions with matched A+T content. Strain alleles were read at the 128 single-nucleotide differences between wMelCS and wMel. Thresholds were specified in advance for the second RAMPAGE series, a cap test in a second stock, and the Nanopore count, whereas the first series and the comparison of single embryos were exploratory.
- **Outputs:** The fraction of fragments with the untemplated G in each series, poly(A) sites that follow AAUAAA, and strain alleles in each stock.

### E4. DNA reads from the tested flies and ants do not reveal any high-frequency inherited insert that could be the template for the spliced RNA.

Inherited inserts were first sought as DNA reads that join symbiont and host sequences. Such joins recurred in control fly stocks that carry a long insert, but not in ISO1, a stock with spliced RNA. Ten wild-derived lines with spliced RNA yielded some unresolved signals but only one clear insert. This short insert, perhaps already known [8], contains none of the splice sites found in its line. Inserts were also sought by read depth, because a heterozygous copy in every animal would reach half the depth of host DNA, even in bacteria-poor samples. In such samples of the fly stock used for α-amanitin injection, symbiont DNA was 4 to 10 times below this level, even after correction for base composition (Fig. 4). Symbiont DNA was also scarce in male *C. floridanus* ants and in 3 of 20 *C. vicinus* samples, reaching at most 0.6% of host depth (Fig. 4). In *Wolbachia*-depleted *B. malayi* worms, symbiont DNA at the splice sites likewise had only 2–3% of host depth (Fig. 4). A third test used *Aedes aegypti* mosquitoes that were artificially infected with *Wolbachia* strain wMel [9] and so cannot carry a wMel insert older than that infection. Their wMel RNA nevertheless showed the signature of splicing, with GT..AG ends at 7 of 10 gaps, compared with 1% expected by chance.

![Beside a chromosome pair, bars show host DNA at 100% read depth and a one-copy symbiont insert expected at 50%, whereas measured symbiont DNA is at most about 11% of host depth in four libraries of fly embryos, at most 0.6% in bacteria-poor ant samples and 2–3% at worm splice sites.](figures/ev-inserts-chart.svg)

**Fig. 4.** Bacteria-poor samples contain less symbiont DNA than expected if every animal inherited a heterozygous insert (symbiont sequence on one of two homologous chromosomes). Bars show read depth relative to host DNA (100%), and dashes mark the 50% expected for such an insert. Symbiont DNA reached at most about 11% in four libraries of *Drosophila* embryos after correction for base composition, 0.6% in *Camponotus* ants, and 3% at splice sites in *Wolbachia*-depleted *Brugia* worms. Rare inserts remain possible, and some other *C. vicinus* samples had too much symbiont DNA to exclude an insert.

**Limitations.** The template could be a rare insert, because the searches had limited sensitivity. Spliced regions did not differ between fly embryos beyond chance, fitting an inherited insert or complete bacterial chromosomes rather than released DNA fragments.

- **Data:** ISO1 fly DNA (D5); Brugia RNA and DNA (D4); Transinfected mosquito RNA (D6); Symbiont reference genomes (D7)
- **Inputs:** DNA of the injected stock (PRJEB80565), ten wild-derived lines (PRJNA36679) and carriers of a long insert on chromosome arm 3L (ERR2233587, SRR32117931). ISO1 DNA from pooled males (ERR701706–ERR701711), single males (SRR24915093, SRR24915094), two families of six flies (SRR24915091, SRR24915092), A4 × ISO1 offspring (SRR9969842, SRR10188371, SRR10238607), uninfected sets (SRR29479668, SRR29479671, SRR6702604, SRR11906525, SRR11906527), and one further infected set (SRR28000671, not searched for joins). Fly head nuclei (PRJNA904763). DNA of male *C. floridanus*, of *C. vicinus*, and of *B. malayi* depleted of *Wolbachia* with tetracycline (SRR488253, SRR488256). RNA of wMel-infected *A. aegypti* and a cured sister line (PRJNA949154) and of females reared from eggs collected at release sites (PRJNA867516). The wMel chromosome (NC_002978.6).
- **Method:** A join between *Wolbachia* and fly DNA was counted as recurrent if at least three fragments with different starts supported it. Nuclear mitochondrial inserts and the 3L insert were positive controls. Depth was measured in 5-kb windows of the *Wolbachia* chromosome, relative to the median for fly DNA. Detection limits were about 10% of chromosomes in the injected stock and 20–25% in pooled ISO1 males. Differences between 49 single embryos were scored as clustering of introns by embryo, against permuted data. Mosquito reads from two laboratories were searched for gaps without requiring a splice motif, with post hoc adapter trimming for the second laboratory. Criteria for the ISO1, wild-derived, worm DNA, clustering, and mosquito tests were specified in advance, whereas the criterion for persistence after antibiotics was post hoc.
- **Outputs:** Recurrent symbiont–host joins and recovered control joins in each dataset, symbiont depth relative to host depth in each window, and the lowest detectable insert frequency in each stock.

## Validation

_None._

## Follow-ups

*If fruit flies transcribe DNA from their resident Wolbachia bacteria and splice the RNA…*

### Q1. Do fly embryos turn *Wolbachia* transcripts into small interfering RNAs that can silence transferred bacterial genes?

The transcription that could start gene transfer from a symbiont might also guard against such transfer. In *Drosophila*, RNA polymerase II transcribes parts of a virus’s DNA into double-stranded RNA [10], and small interfering RNAs from this virus silence reporter genes carrying its sequences [11]. Sense and antisense *Wolbachia* transcripts could pair and enter this antiviral pathway, priming infected embryos to silence bacterial genes inserted in their chromosomes. An answer could show whether transferred genes are expressed more freely once the infection is lost.

### Q2. Can trans-splicing in filarial worms turn *Wolbachia* operons into mRNAs that the host translates?

An animal able to read bacterial operons could make its symbiont’s proteins without owning the genes. The filarial worm *Brugia malayi* splits its own operon transcripts [12] by trans-splicing, which in nematodes adds a capped leader that aids translation [13]. Like flies, *Brugia* appears to splice *Wolbachia* RNA, so chance splice sites ahead of bacterial genes could attract this leader, as a transplanted intron fragment did [14] in *Caenorhabditis elegans*. The answer might show which *Wolbachia* genes could work immediately if transferred to the worm.

## Data sources

### D1. Fly embryo RNA, Wolbachia

Poly(A), single-embryo, RNA 5′-end, and Nanopore cDNA reads of *D. melanogaster* embryos (in PRJNA434761, libraries labeled oocytes or unfertilized eggs) carrying *Wolbachia*

- [PRJNA434761](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA434761)
- [PRJNA527284](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA527284)
- [PRJNA351827](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA351827)
- [PRJNA155825](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA155825)
- [PRJNA1028294](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1028294)
- [PRJNA989188](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA989188)
- [PRJNA1124981](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1124981)
- [PRJNA1035041](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1035041)
- [PRJNA870928](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA870928)
- [PRJNA1159703](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1159703)
- [PRJNA800800](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA800800)
- [PRJEB15518](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB15518)
- [PRJEB80565](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB80565)
- [PRJEB14165](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB14165)
- [PRJNA841496](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA841496)
- [PRJEB13953](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB13953)

### D2. Fly embryo RNA, Spiroplasma

RNA reads of *D. melanogaster* embryos with and without *Spiroplasma poulsonii*

- [PRJDB4469](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB4469)
- [PRJNA318373](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA318373)

### D3. Carpenter ant RNA

RNA reads of *Camponotus* eggs, embryos, later stages, and adult queens carrying *Blochmannia*

- [PRJNA1370284](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1370284)
- [PRJNA1013310](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1013310)
- [SRR29348377](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29348377)
- [DRR632747](https://www.ncbi.nlm.nih.gov/sra/?term=DRR632747)
- [SRR330970](https://www.ncbi.nlm.nih.gov/sra/?term=SRR330970)
- [SRR330971](https://www.ncbi.nlm.nih.gov/sra/?term=SRR330971)

### D4. Brugia RNA and DNA

*Wolbachia*-captured RNA, SL1-primed RNA, and DNA of tetracycline-treated *Brugia malayi*

- [PRJNA294263](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA294263)
- [SRR8871980](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8871980)
- [SRR488253](https://www.ncbi.nlm.nih.gov/sra/?term=SRR488253)
- [SRR488256](https://www.ncbi.nlm.nih.gov/sra/?term=SRR488256)

### D5. ISO1 fly DNA

Short and long DNA reads of reference strain ISO1 flies, infected and uninfected

- [ERR701706](https://www.ebi.ac.uk/ena/browser/view/ERR701706)
- [ERR701707](https://www.ebi.ac.uk/ena/browser/view/ERR701707)
- [ERR701708](https://www.ebi.ac.uk/ena/browser/view/ERR701708)
- [ERR701709](https://www.ebi.ac.uk/ena/browser/view/ERR701709)
- [ERR701710](https://www.ebi.ac.uk/ena/browser/view/ERR701710)
- [ERR701711](https://www.ebi.ac.uk/ena/browser/view/ERR701711)
- [SRR9969842](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9969842)
- [SRR10188371](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10188371)
- [SRR10238607](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10238607)
- [SRR29479668](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29479668)
- [SRR24915091](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24915091)
- [SRR24915092](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24915092)
- [SRR24915093](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24915093)
- [SRR24915094](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24915094)

### D6. Transinfected mosquito RNA

RNA reads of *Aedes aegypti* carrying *Wolbachia* wMel, of a tetracycline-cured sister line, and of females reared from eggs collected at release sites

- [PRJNA949154](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA949154)
- [PRJNA867516](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA867516)
- [PRJNA413709](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA413709)
- [PRJNA1104688](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1104688)
- [PRJNA835159](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA835159)

### D7. Symbiont reference genomes

Chromosomes of *Wolbachia* wMel and wBm, *Spiroplasma poulsonii*, and two *Blochmannia* strains

- [AE017196.1](https://www.ncbi.nlm.nih.gov/nuccore/AE017196.1)
- [NC_002978.6](https://www.ncbi.nlm.nih.gov/nuccore/NC_002978.6)
- [AE017321.1](https://www.ncbi.nlm.nih.gov/nuccore/AE017321.1)
- [GCA_000820525.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000820525.2/)
- [JTLV02000001.1](https://www.ncbi.nlm.nih.gov/nuccore/JTLV02000001.1)
- [BX248583.1](https://www.ncbi.nlm.nih.gov/nuccore/BX248583.1)
- [CP125213.1](https://www.ncbi.nlm.nih.gov/nuccore/CP125213.1)

## References

1. Tvedte et al. 2022, Current Biology. “Accumulation of endosymbiont genomes in an insect autosome followed by endosymbiont replacement.” Long-read assembly of a *Wolbachia*-cured *Drosophila ananassae* line revealed 4.9 Mbp of *Wolbachia* DNA on chromosome 4, yielding spliced transcripts of unknown function. [Link](https://doi.org/10.1016/j.cub.2022.05.024)
2. Sheppard et al. 2008, Plant Physiology. “Transfer of Plastid DNA to the Nucleus Is Elevated during Male Gametogenesis in Tobacco.” Nuclear-tailored plastid reporter genes in *Nicotiana tabacum* showed stochastic somatic expression and elevated plastid-to-nucleus transfer in the male germline (13 events among 146,000 progeny). [Link](https://doi.org/10.1104/pp.108.119107)
3. Gonzalez-Duran et al. 2025, Nature Plants. “Suppression of plastid-to-nucleus gene transfer by DNA double-strand break repair.” Tobacco screens with a plastid *nptII* reporter indicated that plastid DNA entering the nucleus could transiently confer kanamycin resistance without integration, while DSB repair suppressed stable transfer. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12181080/)
4. Foster et al. 2020, Nature Communications. “Sex chromosome evolution in parasitic nematodes of humans.” The complete *Brugia malayi* assembly held 345 nuclear *Wolbachia* transfers spanning 428,883 bp, and an SL1-targeted library mapped spliced-leader sites across life stages. [Link](https://doi.org/10.1038/s41467-020-15654-6)
5. Maziak et al. 2026, Nature Genetics. “Three-dimensional genome reorganization foreshadows zygotic genome activation in *Drosophila*.” Injected *Drosophila* embryos with α-amanitin or water before NC8, profiled NC14 Pico-C and RNA-seq, finding lost zygotic transcripts, retained early loops, and weakened promoter-associated boundaries. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12987734/)
6. Gutzwiller et al. 2015, G3: Genes, Genomes, Genetics. “Dynamics of Wolbachia pipientis Gene Expression Across the Drosophila melanogaster Life Cycle.” Public RNA-seq across the *Drosophila melanogaster* life cycle showed that most wMel genes are expressed stably, and revealed two very abundant antisense transcripts over the major capsid genes of the WO-A and WO-B prophages. [Link](https://doi.org/10.1534/g3.115.021931)
7. Suliman et al. 2025, Microbial Genomics. “Cappable-Seq reveals the transcriptional landscape of stress responses in the bacterial endosymbiont *Wolbachia*.” Cappable-Seq of *Wolbachia* strains wMelPop-CLA and wAlbB in mosquito cell lines mapped transcription start sites, with antisense start sites within about 10% and 40% of coding sequences, respectively. [Link](https://doi.org/10.1099/mgen.0.001542)
8. Huang et al. 2014, Genome Research. “Natural variation in genome architecture among 205 *Drosophila melanogaster* Genetic Reference Panel lines.” Genome variation of the Drosophila Genetic Reference Panel; PCR confirmed roughly 180-bp *Wolbachia* insertions in four lines. [Link](https://doi.org/10.1101/gr.171546.113)
9. Boehm et al. 2023, PLoS Neglected Tropical Diseases. “Wolbachia-mediated resistance to Zika virus infection in Aedes aegypti is dominated by diverse transcriptional regulation and weak evolutionary pressures.” Describes the wMel-infected *Aedes aegypti* colony COL.wMel and its tetracycline-cured line COL.tet, and states that *Ae. aegypti* has no native *Wolbachia*. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10569609/)
10. Faria et al. 2022, Cell Reports. “Invading viral DNA triggers dsRNA synthesis by RNA polymerase II to activate antiviral RNA interference in Drosophila.” In *Drosophila*, host RNA polymerase II transcribed AT-rich regions of Invertebrate iridescent virus 6 DNA in both directions, and even naked viral genomes triggered double-stranded RNA production in cells. [Link](https://doi.org/10.1016/j.celrep.2022.110976)
11. Bronkhorst et al. 2012, Proceedings of the National Academy of Sciences. “The DNA virus Invertebrate iridescent virus 6 is a target of the Drosophila RNAi machinery.” In *Drosophila melanogaster*, Invertebrate iridescent virus 6 gave rise to Dicer-2-dependent small interfering RNAs, which silenced reporters carrying fragments of the viral genome. [Link](https://doi.org/10.1073/pnas.1207213109)
12. Guiliano and Blaxter 2006, PLoS Genetics. “Operon Conservation and the Evolution of trans-Splicing in the Phylum Nematoda.” Conserved operons were found in five nematode species, and in *Brugia malayi* their transcripts were resolved by trans-splicing to the spliced leader SL1. [Link](https://doi.org/10.1371/journal.pgen.0020198)
13. Douris et al. 2009, Molecular Biology and Evolution. “Evidence for Multiple Independent Origins of trans-Splicing in Metazoa.” A survey found spliced leader trans-splicing patchily distributed among animals and noted that in nematodes it gave mRNAs a leader and cap that allowed efficient translation. [Link](https://doi.org/10.1093/molbev/msp286)
14. Conrad et al. 1991, Molecular and Cellular Biology. “Insertion of part of an intron into the 5′ untranslated region of a Caenorhabditis elegans gene converts it into a trans-spliced gene.” In *Caenorhabditis elegans*, an intron fragment lacking only the 5′ splice site, inserted into a transgene’s 5′ untranslated region, caused most transcripts to receive the SL1 leader. [Link](https://doi.org/10.1128/mcb.11.4.1921)

## Related conjectures

- [85. RNA of some toti-like viruses may enter the nucleus and acquire host exons by trans-splicing](../../03-splicing/085-host-exons-on-viral-rna/conjecture.md)
- [254. *Mortierellaceae* soil fungi may inherit and transcribe the needle genes of a bacterial contractile injection system](../../06-mobile-dna/254-bacterial-needle-genes-in-fungi/conjecture.md)
- [169. A herpesvirus of bichir fish may donate one exon to hundreds of host mRNAs by trans-splicing](../../03-splicing/169-possible-virus-to-host-trans-splicing/conjecture.md)
- [37. *Wolbachia* TALE-like proteins may cause targeted, heritable mutations in insect rRNA genes](../../02-gene-editors/037-tale-like-repeat-proteins-of-wolbachia/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Fruit flies may transcribe DNA from their resident *Wolbachia* bacteria and splice the resulting RNA (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/204

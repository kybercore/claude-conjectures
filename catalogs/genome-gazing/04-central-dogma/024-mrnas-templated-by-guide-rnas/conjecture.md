---
id: 24
title: "A marine kinetoplastid may build some mitochondrial mRNAs from overlapping guide RNA templates rather than from genes"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "central-dogma"
topics: ["Protists and algae", "RNA editing", "RNA-guided systems", "Organelles and symbiosis", "Marine", "CRISPR", "RNA editing and modification", "Guide RNAs", "Mitochondria", "Protists", "RNA biology", "Protistology", "Neobodonid strain 10D’s lineage and a Saanich Inlet sister species", "Microbes", "Genes and RNA", "Evolution", "DNA reads", "RNA reads"]
related: [57, 97, 40, 10]
version: 5
released_at: "2026-12-17T16:18:57Z"
source: "https://conjectures.claude.com/genome-gazing/24"
---

# 24. A marine kinetoplastid may build some mitochondrial mRNAs from overlapping guide RNA templates rather than from genes

## Teaser

Seawater DNA from this trypanosome relative yielded no ordinary *cox1* gene, yet it encodes guide RNAs that together cover 522 of the gene’s codons.

## Significance if true

Messenger RNAs are normally copied from genes. Even in trypanosome mitochondria, where guide RNAs edit transcripts by directing the insertion and deletion of uridine (U), a gene supplies every A, C, and G. If the conjecture is correct, overlapping guide RNAs in a marine relative of trypanosomes would act as templates for all four nucleotides, providing most of the coding sequence of several mRNAs. A cell could thus inherit the sequence of a protein without inheriting a gene for it.

## Summary

Trypanosomes and other kinetoplastid protists normally encode their mitochondrial mRNAs in ordinary genes or in cryptogenes, which lack the uridines (U) that editing later inserts [1][2][3]. However, seawater DNA from the wild lineage of one cultured kinetoplastid, strain 10D, did not yield ordinary genes or U-less cryptogenes for six of these mRNAs, including *cox1* (Fig. 1b). Instead, this DNA encodes overlapping guide RNAs that match all six and cover 522 codons of *cox1*. In RNA-seq data, both 10D and a sister species express such guides, yet neither shows the partly edited, U-poor transcripts that cryptogenes should produce. The sister species does show unfinished mRNAs, whose partial coding sequences mostly terminate where a guide’s match ends, as expected if assembly proceeds one guide at a time. Similar signs appear in kinetoplastids from corals, soil, and other seas, and in two of them some unfinished mRNAs carry extra A, C, or G bases that match a guide. Thus, rather than using ordinary genes or cryptogenes, strain 10D may build at least six mitochondrial mRNAs largely from overlapping guide templates that specify all four nucleotides (Fig. 1a).

![Trypanosome guide RNAs add only U, whereas in marine kinetoplastid 10D no gene was found and guides may add all four nucleotides. In four proposed steps, a guide pairs behind the mRNA’s leader, a cut opens a gap, the gap is filled and sealed, and new bases dock the next guide, with bar charts showing no gene fragments found against 150 to 350 expected, controls included, and unfinished mRNAs stopping at guide template ends more often than by chance.](figures/figure.svg)

**Fig. 1.** Kinetoplastid strain 10D may build six mitochondrial mRNAs (*cox1* and five others) largely from guide RNA templates. Dashes mark what is proposed, expected, or not found. (a) Trypanosome guides direct only uridine (U) editing, whereas 10D guides would specify all four nucleotides. A guide pairs behind the leader (1), cutting opens a gap (2), templated filling and sealing close it (3), and new bases dock the next guide (4, second guide not shown). Cutting, gap, filling, sealing and their order are proposed, the enzymes unknown. Sequences are from 10D *cox1*, its leader’s last 12 bases and guide genes of 10D’s species. These intermediates and their pairing are illustrative. In 10D’s lineage, 210 overlapping guides cover 522 *cox1* codons. (b) Seawater DNA yielded no fragments of ordinary genes or cryptogenes (genes lacking the uridines that editing inserts) for these mRNAs in 10D’s lineage, compared with about 350 and 175 expected at rRNA gene abundance. Control genes, which encode a sister species’ guideless mRNAs, also yielded none, compared with about 150 expected, so the search could miss genes. (c) In unfinished mRNAs of the sister species, a shared 5′ leader (stub) joins a partial coding sequence. Of 164 such junctions, 112 fall at the 3′ end of a guide’s template (the region pairing exactly with the mRNA), compared with 41–55 (range, open box) expected by chance, consistent with assembly one guide at a time.

## Outcome

_None._

## Evidence

### E1. Seawater DNA encodes overlapping guide RNAs that match six mitochondrial mRNAs of strain 10D in all four nucleotides.

The mRNAs of cultured 10D, a free-living kinetoplastid of the neobodonid group [4], were compared with guide genes from its wild lineage. Each guide gene carries a variable insert between constant flanks, and these inserts matched short stretches of the *cox1*, *cob*, *nad1*, *nad4*, *nad5*, and *nad7* mRNAs. In a Black Sea metagenome, 2,112 of 4,809 distinct inserts matched an mRNA, whereas only 7 matched reversed controls (Fig. 2a). Because neighboring inserts overlap, 210 inserts from three studies could be joined into a chain that tiles 522 *cox1* codons. This chain is 97.8% identical to the culture’s mRNA in the region compared. It also runs for 1,603 nucleotides without a stop codon, whereas chains of scrambled inserts reached at most 290 nucleotides (Fig. 2b). The pattern of base pairing suggests how the guides could act. Over the first 20 insert positions, a guide pairs almost exactly with the mRNA. Over the next nine, the guide often forms G:U wobble pairs (40% of possible sites) but rarely forms the corresponding A:C mismatches (2.9%). Wobble pairs can hold a guide in place but are too ambiguous to specify a nucleotide. A guide could therefore anchor on the finished part of an mRNA by wobble pairing and specify the next nucleotides by exact pairing, the reverse of how conventional guides work.

![Under drawings of guide inserts matching six named 10D mRNAs and of 210 overlapping inserts tiling 522 cox1 codons, bars show 2,112 of 4,809 inserts matching against 7 for reversed mRNAs, and 1,603 nucleotides without a stop codon against at most 290 for scrambled inserts.](figures/ev-guides-chart.svg)

**Fig. 2.** Guide RNA genes from seawater match six mitochondrial mRNAs of kinetoplastid strain 10D. (a) Each gene carries an insert, a variable sequence between constant flanks. Of 4,809 distinct Black Sea inserts, 2,112 match the mRNAs, whereas 7 match reversed mRNAs (the same sequences written backward as a control). (b) A chain of 210 overlapping inserts, joined with knowledge of the mRNA sequence, tiles 522 *cox1* codons. This chain runs for 1,603 nucleotides without a stop codon, whereas control chains of scrambled inserts reach at most 290 nucleotides.

**Limitations.** Matching guides do not distinguish templating from conventional editing of an undetected cryptogene, because trypanosome guides also match finished mRNAs. In a 10D relative, 6 of 9 nonsynonymous guide variants did not appear in the mRNA.

- **Data:** Black Sea DNA (D3); Namibian seawater DNA (D2); Strain 10D culture RNA (D5)
- **Inputs:** Seawater DNA of 10D’s lineage from the Black Sea (ERR13319468, PRJEB76940), Namibia (ERR11547895, PRJEB63098), and a third study. Raw RNA reads and mRNA sequences of the 10D culture (SRR35609890, PRJNA1332963), including 1,377 nucleotides of *cox1*.
- **Method:** Custom programs used the constant flanks to extract inserts from raw reads. An insert counted as matching if its positions 3–18 were identical to an mRNA. Pooled inserts were chained by overlap (for *cox1*, from a first guide chosen using the RNA), and each step was checked at positions 21–29. A preset test required overlap alone to recover at least 150 nucleotides at 97% identity for three mRNAs. G:U pairs were counted where the mRNA has U or G, and A:C mismatches were counted where it has A or C.
- **Outputs:** Counts of sense, antisense, and control matches, a 522-codon *cox1* chain, regions of five other mRNAs, and the pairing type at each insert position.

### E2. The main seawater DNA datasets contain the guide genes but yield neither ordinary genes nor U-less cryptogenes for the six mRNAs.

If the guides only edited transcripts, the six mRNAs would still need genes, which were therefore sought in metagenomes that contain 10D’s lineage. Had these genes been as abundant as those for mitochondrial rRNA, the search should have found about 350 sequenced fragments of ordinary genes or about 175 of fully U-less cryptogenes. It found neither form, although it recovered many cryptogenes from a U-editing species searched at about three times that depth (Fig. 3). DNA from four relatives of 10D, including a sister species in Saanich Inlet, likewise yielded guide genes but not ordinary genes. This sister species and 10D’s lineage were sequenced so deeply that a full set of ordinary genes should have given fragments even if each gene were as rare as a single-copy nuclear gene. The genes could also take a third form, split into modules as in related protists [5][6]. DNA outside the guide genes should then contain more short exact matches to the mRNAs than to reversed controls. However, neither 10D’s lineage nor the sister species showed such an excess, except in conserved motifs attributed to other organisms. The searches thus argue against all three gene forms, but only in the DNA that the libraries capture.

![Under drawings of three gene forms, filled cells show guide genes and a U-editing control’s cryptogenes as found, and empty cells give zero fragments of ordinary genes and cryptogenes against about 350 and 175 expected in the 10D wild lineage and 156 and 67–97 in the sister species.](figures/ev-absence-chart.svg)

**Fig. 3.** Seawater DNA yields guide RNA genes but neither ordinary genes nor cryptogenes for the matching mitochondrial mRNAs. Ordinary genes encode every uridine (U), whereas cryptogenes lack the uridines that editing inserts (top). At mitochondrial rRNA gene abundance, about 350 ordinary gene fragments or 175 cryptogene fragments were expected from kinetoplastid strain 10D’s wild lineage, and 156 ordinary gene fragments or 67–97 cryptogene fragments from a sister species, but none were found (middle). The positive control, a U-editing species searched at about three times that depth, yielded many cryptogenes (bottom). Genes for mRNAs lacking guides also went undetected, so the libraries may miss genes.

**Limitations.** The genes could equally well lie on DNA the libraries miss, because mitochondrial DNA, estimated at 41–144 Mb per cell in free-living neobodonids [7], appears only partly captured. Two gene-like sequences counted against the conjecture: a short *nad7* fragment and a read pair matching ordinary *cox1*.

- **Data:** Black Sea DNA (D3); Saanich Inlet DNA, RNA (D4); Control DNA runs (D6)
- **Inputs:** The main datasets were five DNA runs of 10D’s lineage (191 Gb) from the Black Sea (ERR13319468, PRJEB76940), Namibia (ERR11547895), and the Baltic (SRR36361187, SRR36361188, SRR36361191), and 17 runs of the sister species from Saanich Inlet (PRJNA247822, 249 Gb). Queries were twelve 10D probes, checked against culture RNA (SRR35609890), and seven sister-species mRNAs. Separate searches covered 142 other runs and further relatives, including lineages from corals and sediments (PRJNA1175466), and compared Tonga DNA (ERR8527769) with RNA of a guide-bearing relative (SRR12338021). Control DNA came from a *Pylaiella* culture containing a U-editing kinetoplastid (ERR12682602) and from marine mud (SRR31055103).
- **Method:** Custom programs searched the 10D-lineage runs (about 940 million reads) with 24-mers for ordinary genes and U-less 16-mers for cryptogenes. Ordinary gene fragments had to exceed 30–40 nucleotides. The Saanich runs were searched separately, with U ignored for cryptogenes. Modules were sought as exact matches of at least 22 nucleotides. Expected counts were simulated from rRNA gene abundance, mostly assuming 2.5% divergence. Criteria for contrary evidence were preset, whereas masking three motifs, using two Saanich guide flanks, and attributing five reads to RNA were exploratory.
- **Outputs:** Fragments found and expected for each gene form, lineage, and assumed gene abundance, with lists of masked motifs and unexplained loci.

### E3. RNA-seq of cultured 10D and a sister species detects guide RNAs but not the U-poor intermediates of conventional editing.

Because the guide genes in seawater could come from another organism, their transcripts were sought in stranded RNA-seq of the 10D culture. The culture indeed expressed at least 225 guides, 128 of which were read nearly in full. Of these nearly complete guides, 113 matched the culture’s mRNAs exactly over 15–28 nucleotides, whereas only 1–4 did so in scrambled controls (Fig. 4a). Seawater RNA of the sister species also contained guides, almost entirely from the strand that can pair with the mRNAs. If the guides directed conventional editing, some mRNAs should have been caught partly edited, with finished sequence running into U-poor, pre-edited sequence. Such intermediates made up 3–6% of sequenced mRNA fragments in a known U-editing species, yet none was found among about 3,500 fragments from the sister species (Fig. 4b). Nor were any found among 463 fragments from the 10D culture or 1,339 from its wild lineage. This lack of intermediates argues, mainly in the sister species, against conventional editing of a U-poor precursor.

![Two bar charts, under drawings of a guide paired with an mRNA and of the stages of conventional editing, show that 113 of 128 guide RNAs from cultured 10D whose insert was read nearly in full match its mRNAs, against 1–4 in scrambled controls, and that editing intermediates make up 3–6% of mRNA fragments in a U-editing species but none of about 3,500 in the sister species, 463 in the 10D culture or 1,339 in its wild lineage.](figures/ev-transcripts-chart.svg)

**Fig. 4.** RNA-seq of kinetoplastid strain 10D and a sister species detects guide RNAs but no intermediates of conventional uridine (U) editing. (a) Of 128 guides from cultured 10D whose inserts were read nearly in full, 113 match the strain’s mRNAs exactly over 15–28 nucleotides, compared with 1–4 in scrambled controls for chance matches. (b) Intermediates, in which finished sequence runs into U-poor, pre-edited sequence, make up 3–6% of mRNA fragments in a known U-editing species (positive control). None was found in the sister species or in cultured or wild 10D, although the search was less conclusive in 10D.

**Limitations.** Conventional editing is not excluded, because sequencing could have missed partly edited mRNAs. In the 10D lineage, 33 mRNA fragments lacked several uridines, a possible sign of editing that was attributed to sporadic deletions.

- **Data:** Strain 10D culture RNA (D5); Saanich Inlet DNA, RNA (D4)
- **Inputs:** Stranded, poly(A)-selected RNA-seq of strain BEAP0071-10D (SRR35609890, PRJNA1332963), 61 stranded total-RNA runs from Saanich Inlet (PRJNA247822), and seawater RNA of 10D’s lineage. Long-read cDNA of related lineages (SRR17056084, SRR36217904, SRR36202719), and RNA of two U-editing relatives as controls.
- **Method:** Custom programs identified guide reads by their constant flanks, counted them by strand, and aligned nearly complete guides with the culture’s mRNAs. An mRNA fragment was counted as an intermediate if it extended into pre-edited, U-poor sequence. The control threshold for the 10D search and the criterion for contrary evidence were preset, whereas attributing 33 fragments to sporadic U deletions was exploratory.
- **Outputs:** Guide fragments per strand, guide lengths and ends, and the number of editing intermediates found and expected in each dataset.

### E4. RNA-seq of the sister species instead reveals unfinished mRNAs whose partial coding sequences mostly terminate where a guide’s proposed template ends, as stepwise assembly predicts.

The ends of the mitochondrial mRNAs suggest how assembly could begin: in 10D and its close relatives, nearly all ends sequenced so far carry a shared 5′ leader or 3′ tail sequence. A short locus beside the rRNA genes matches parts of this leader and tail but lacks coding sequence between them. In the proposed but untested route, the locus would be transcribed, and guides would fill in most of the missing coding sequence, working from the tail toward the leader. RNA-templated synthesis of a mitochondrial mRNA has been proposed before, from negative-strand *cox3* RNA in *Trypanosoma brucei* [8]. An mRNA caught partway would then have its leader joined to a partial coding sequence. This junction should fall where the last guide left off, at the 3′ end of its template (the guide region that pairs exactly with the mRNA; Fig. 5a). Indeed, stranded RNA-seq of the sister species placed 112 of 164 junctions at this position, compared with 41–55 expected by chance (Figs. 1c, 5b). RNA pooled from the 10D culture and wild samples of its species showed the same preference (13 of 15 junction sites, compared with 5.6 by chance; Fig. 5b). At least in the sister species, the junction positions thus fit a route in which the coding sequence grows one guide at a time.

![Three unfinished mRNAs, each one guide longer than the last, have their leader junction lined up with the end of the newest guide, and paired columns show 112 of 164 sister-species junctions at a template’s 3′ end against 41–55 expected by chance, and 13 of 15 pooled 10D junction sites against 5.6.](figures/ev-joints-chart.svg)

**Fig. 5.** In the sister species of strain 10D, partial coding sequences mostly stop where proposed templates (exactly pairing guide RNA regions) end. (a) Stepwise assembly would place the leader–coding sequence junction at the last template’s 3′ end. (b) RNA-seq placed 112 of 164 sister-species junctions there, compared with 41–55 expected by chance (lower value from template-end density). Pooled cultured and wild 10D gave 13 of 15 junction sites at that position, compared with 5.6 expected from sites with the same three bases. Junctions need not reflect assembly, as they were even more frequent in mRNAs lacking matching guides.

**Limitations.** Junction positions do not establish templating, because conventional editing could also cut or pause at guide borders. Junctions were even more frequent in sister-species mRNAs without matching guides than in those with them.

- **Data:** Saanich Inlet DNA, RNA (D4); Strain 10D culture RNA (D5); Black Sea DNA (D3)
- **Inputs:** Stranded RNA-seq of the sister species from Saanich Inlet (PRJNA247822), RNA-seq of the 10D culture (SRR35609890, PRJNA1332963), and 118 RNA runs from wild samples (nine runs contributed junctions to the pooled count). Guide inserts from seawater DNA, mapped onto the finished mRNAs.
- **Method:** Custom programs searched RNA reads for leaders joined to internal mRNA positions and for sequence adjoining the mRNA ends. The lower chance expectation for the sister species came from the density of template 3′ ends, and the expectation for pooled RNA came from sites with the same three bases. Preset criteria required 20 junction sites in the culture and 30 in pooled RNA, and defined which mRNA ends would count as contrary evidence. Setting aside the ten contrary ends was exploratory, as were merging overlapping sequences and including 89 of the wild runs.
- **Outputs:** The position of each junction relative to template 3′ ends, and the counts expected by chance in each dataset.

### E5. DNA and RNA reads of coral and soil kinetoplastids add independent support for guide-directed mRNA assembly, including truncated mRNAs whose extra A, C, or G bases match predicted guides.

Signs of the assembly proposed for 10D also appear in two uncultured kinetoplastids, one from corals and one from grassland soil [9]. DNA reads from corals contained the coral lineage’s guide genes but yielded no full-length genes for the six mitochondrial mRNAs examined. Instead, a candidate DNA template for *cox1* contains only 34 of about 1,600 coding nucleotides, whereas the guide genes together match most of each mRNA. Bulk RNA-seq of both lineages revealed truncated mRNAs that begin with a run of adenosines. The sequence after this run preferentially started where a predicted guide stops pairing, as expected of stepwise assembly (13 of 21 sites in the coral lineage, compared with 0.9 expected by chance, and 12 of 68 in the soil lineage, compared with 2.2). In a few truncated mRNAs, the adenosines were followed by extra bases that the finished mRNA lacks (Fig. 6a). Across both lineages, these bases matched the predicted guide at 12 of the 13 sites with at least two extra bases, compared with 0.7 expected by chance (Fig. 6b). The matching bases included A, C, and G, which conventional, U-specific editing [10] cannot insert. These two lineages thus independently suggest that guides may specify all four nucleotides, as proposed for 10D.

![One end of a predicted guide is unpaired on the mature mRNA but matches extra A, C, or G in a truncated mRNA, and two bars show that 12 of 13 sites with two or more extra bases in the coral and soil kinetoplastids match the predicted guide, against 0.7 expected by chance from other guides.](figures/ev-soilcoral-chart.svg)

**Fig. 6.** In a few 5′-truncated mitochondrial mRNAs, extra bases, which mature mRNAs lack, match the predicted guide RNA. (a) These bases follow the leading adenosines, complement otherwise unpaired guide sequence, and include A, C, and G, which uridine (U) editing cannot insert. (b) In the coral and soil kinetoplastids, 12 of 13 sites with at least two extra bases match the predicted guide, compared with 0.7 expected by chance from other guides (control). Fold-back artifacts, in which an mRNA or cDNA copies itself, could explain about half of the matches, and other library artifacts are not excluded.

**Limitations.** The truncated mRNAs and extra bases could be library artifacts, and full-length genes could have been missed. Self-copying of mRNA or cDNA could explain about half of the 12 guide matches, although the rest still exceeded chance.

- **Data:** Coral and soil kinetoplastid data (D7)
- **Inputs:** Coral DNA came from 41 whole-genome libraries of *Acropora* (PRJDB5633, PRJDB4188, PRJDB13891, PRJNA1034677). Stranded RNA-seq reads came from other coral samples (SRR31061518, SRR31061517, PRJNA1175006) and from soil in Prosser, Washington (SRR38667106) [9]. The soil lineage’s guide genes came from six DNA runs, including three of the same soil. The coral lineage’s guide genes came mostly from DNA carried over into the RNA libraries.
- **Method:** Custom programs searched coral DNA for exact 40-nucleotide mRNA matches and reconstructed the candidate *cox1* template from overlapping fragments. Chance counts came from random draws of ordinary read starts (for start sites) and from other guides (for extra bases). The soil start-site analysis and the two-base minimum were exploratory. Coral start-site cutoffs were set before sites were counted but after fragment ends had been seen. The coral threshold for extra bases, a match at two-thirds of sites, was specified in advance.
- **Outputs:** The outputs were the numbers of gene fragments found and expected, the candidate *cox1* template, and each lineage’s observed and chance counts of start sites where guides stop pairing and of sites whose extra bases match guides.

### E6. Seawater DNA and RNA from other kinetoplastids add independent support, revealing mitochondrial mRNAs that also lack detectable genes but match guide RNAs or short DNA segments.

A separate group of uncultured marine kinetoplastids expresses six mitochondrial mRNAs, yet Nanopore reads show that the DNA circle carrying the group’s mitochondrial rRNA genes lacks detectable protein-coding genes. Two seawater metagenomes likewise yielded no gene fragments for these mRNAs, although unedited genes as abundant as the circle should have given 580–1,030 fragments. A wider search for *cox2* and *atp6* found only one *cox2* fragment. Instead, seawater DNA contains two kinds of possible template: guide RNA genes and short DNA segments. Of 592 distinct guides, 234 exactly matched *cox1*, *cob*, or *rps12* mRNA, whereas only 1 matched reversed controls (Fig. 7a). The other three mRNAs (*cox2*, *cox3*, and *atp6*) lacked matching guides, but exactly matching segments covered about four-fifths of their length (Fig. 7b). In seawater metatranscriptomes, these three mRNAs also occurred in partial forms that begin at sites within the coding sequence. Of 162 segments, 62 started exactly at such a site, compared with 8 expected by chance, a pattern that fits stepwise assembly. These kinetoplastids may thus also build mitochondrial mRNAs from short templates rather than from genes, as proposed for 10D.

![Two bar charts, with an mRNA and a reversed sequence drawn beside their rows under a small DNA circle, show that 234 of 592 guide RNA genes exactly match cox1, cob or rps12 mRNA against one for reversed controls, and that DNA segments cover about four-fifths of cox2, cox3 and atp6 mRNA against no match for reversed controls.](figures/ev-marine-chart.svg)

**Fig. 7.** Two kinds of short sequence in seawater DNA match a kinetoplastid family’s mitochondrial mRNAs and may be their templates. (a) Of 592 distinct guide RNA genes on Pearl River minicircles (small DNA circles), 234 exactly match *cox1*, *cob*, or *rps12* mRNA over at least 20 nucleotides (nt). Only one matches the reversed controls, which are sequences read backward to measure chance matches. (b) Great Barrier Reef DNA segments (exact mRNA matches of 16–25 nt) lie between TTA repeats on inferred tiny circles. These segments cover about 80% of the *cox2*, *cox3*, and *atp6* mRNA length, whereas reversed controls lack matches.

**Limitations.** The genes could have been missed if they are rare, heavily edited, or split, or if the libraries lost the DNA that carries them. The transcripts expected from the tiny DNA circles inferred to carry the segments were almost never found.

- **Data:** Further marine kinetoplastid data (D8)
- **Inputs:** Nanopore and short-read DNA from the Pearl River estuary (PRJNA1243077), and Mediterranean DNA (ERR559529, ERR558489). Two main metagenomes (SRR27792691, SRR32050534) and 92 DNA runs for the wider search. For segments, DNA from the Great Barrier Reef (PRJEB82623) and further studies. Seawater RNA from Hong Kong (PRJNA1198199), the South China Sea (PRJNA1087008), and the Gulf of Mexico (including SRR35106693, SRR35106283, SRR35106460).
- **Method:** Custom programs searched the rRNA circle for genes by translation and alignment to the mRNAs, and scanned metagenomes for mRNA 24-mers. Expected counts were calculated from circle depth, mRNA length, and recovery of test fragments. Guide RNA genes were located by their conserved flanks, and their exact mRNA matches had to span at least 20 nucleotides. Segments were exact mRNA matches of at least 16 nucleotides in reads with TTA repeats. Reversed sequences and randomly placed sites served as controls. The search for segments in reef DNA and the comparison of segment starts were exploratory.
- **Outputs:** Alignment scores for the rRNA circle, gene fragments found and expected, guide matches against controls, mRNA length covered by segments, and segment starts at partial mRNA ends compared with chance.

## Validation

_None._

## Follow-ups

*If a marine kinetoplastid builds mitochondrial mRNAs largely from overlapping guide RNA templates…*

### Q1. Has the uridine-editing machinery gained a polymerase that copies guide RNAs into mRNA?

Copying RNA into mRNA is known mainly from viruses, and these mitochondria could reveal how it evolves. Their mRNAs may grow by insertion between leader and tail, as when trypanosomatid editing cuts an mRNA, adds uridines, and reseals it [11]. A polymerase could extend the cut end along each guide, much as the centipede *Lithobius* appears to rebuild mitochondrial tRNA ends on an RNA template [12]. An answer might show whether strain 10D repurposed or replaced the enzyme RET2, which inserts uridines [13] in *Trypanosoma brucei*.

### Q2. Can chains of guides branch, building new proteins from parts of old ones?

Mitochondria tend to lose genes, but assembly from guides might let mitochondria encode new proteins. With no gene to constrain the process, a guide binding the wrong mRNA could start a branch, giving one protein another’s N terminus. In *Trypanosoma brucei*, alternative editing reportedly gives part of Cox3 a new N terminus [14], and in the ciliate *Oxytricha*, reusing DNA segments helps new genes evolve [15]. Branches conserved across species could point to working proteins that evolved without genes of their own.

## Data sources

### D1. Baltic seawater DNA

Raw seawater DNA reads containing 10D’s lineage, searched for the six mRNAs

- [SRR36361187](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36361187)
- [SRR36361188](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36361188)
- [SRR36361191](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36361191)

### D2. Namibian seawater DNA

Raw seawater DNA reads off Namibia containing 10D’s lineage and its guide genes

- [ERR11547895](https://www.ebi.ac.uk/ena/browser/view/ERR11547895)
- [PRJEB63098](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB63098)

### D3. Black Sea DNA

Seawater DNA project with a deep run containing 10D’s lineage, guide genes, and 12S rRNA gene

- [ERR13319468](https://www.ebi.ac.uk/ena/browser/view/ERR13319468)
- [PRJEB76940](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB76940)

### D4. Saanich Inlet DNA, RNA

Fjord DNA and stranded RNA runs of the same waters, containing the sister species

- [PRJNA247822](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA247822)

### D5. Strain 10D culture RNA

Stranded RNA of the cultured neobodonid strain 10D

- [SRR35609890](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35609890)
- [PRJNA1332963](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1332963)

### D6. Control DNA runs

*Pylaiella* culture with a U-editing kinetoplastid, and a marine mud run

- [ERR12682602](https://www.ebi.ac.uk/ena/browser/view/ERR12682602)
- [SRR31055103](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31055103)
- [PRJNA1175466](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1175466)

### D7. Coral and soil kinetoplastid data

Coral DNA and RNA, and RNA and DNA of one grassland soil

- [PRJDB5633](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB5633)
- [PRJDB4188](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB4188)
- [PRJDB13891](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB13891)
- [PRJNA1034677](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1034677)
- [PRJNA1175006](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1175006)
- [SRR31061518](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31061518)
- [SRR31061517](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31061517)
- [SRR38667106](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38667106)
- [SRR38668283](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38668283)
- [SRR38668091](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38668091)
- [SRR38667699](https://www.ncbi.nlm.nih.gov/sra/?term=SRR38667699)

### D8. Further marine kinetoplastid data

Seawater DNA and RNA of a second group of marine kinetoplastids

- [PRJNA1243077](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1243077)
- [ERR559529](https://www.ebi.ac.uk/ena/browser/view/ERR559529)
- [ERR558489](https://www.ebi.ac.uk/ena/browser/view/ERR558489)
- [SRR27792691](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27792691)
- [SRR32050534](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32050534)
- [SRR27792692](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27792692)
- [PRJEB82623](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB82623)
- [PRJNA1198199](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1198199)
- [PRJNA1087008](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1087008)
- [SRR35106693](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35106693)
- [SRR35106283](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35106283)
- [SRR35106460](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35106460)

## References

1. Aphasizheva et al. 2020, Trends in Parasitology. “Lexis and Grammar of Mitochondrial RNA Processing in Trypanosomes.” Reviewed *Trypanosoma brucei* mitochondrial RNA processing, in which maxicircle pre-mRNAs undergo uridine insertion/deletion editing directed by minicircle-encoded guide RNAs, flanked by adenylation and A/U-tailing. [Link](https://doi.org/10.1016/j.pt.2020.01.006)
2. David et al. 2015, mBio. “Gene Loss and Error-Prone RNA Editing in the Mitochondrion of *Perkinsela*, an Endosymbiotic Kinetoplastid.” Sequencing *Perkinsela* mitochondrial DNA revealed six protein genes retained as cryptogenes undergoing U-insertion/deletion editing, plus 65 tentative guide RNA gene candidates matching all transcripts except *rps12*. [Link](https://doi.org/10.1128/mbio.01498-15)
3. Tikhonenkov et al. 2021, Scientific Reports. “First finding of free-living representatives of Prokinetoplastina and their nuclear and mitochondrial genomes.” Sequencing two free-living prokinetoplastids, *Papus ankaliazontas* and *Apiculatamorpha spiralis*, identified maxicircle contigs encoding every mitochondrial mRNA, with 14 and 12 mtDNA-encoded proteins, respectively. [Link](https://doi.org/10.1038/s41598-021-82369-z)
4. Zavadska et al. 2026, bioRxiv (version 3; first posted October 2025). “Phylogenomics of free-living neobodonids reveals they are a paraphyletic group from which all other metakinetoplastids are descended.” Transcriptomes from eleven cultivated free-living neobodonids underpinned a 444-ortholog phylogenomic tree showing neobodonids paraphyletic, with all other metakinetoplastids descended from them. [Link](https://doi.org/10.1101/2025.10.03.680260)
5. Wideman et al. 2019, Philosophical Transactions of the Royal Society B. “A single-cell genome reveals diplonemid-like ancestry of kinetoplastid mitochondrial gene structure.” A single-cell genome of a marine lineage sister to kinetoplastids showed fragmented, scrambled mitochondrial gene modules implying *trans*-splicing, with no detected need for insertion/deletion editing. [Link](https://doi.org/10.1098/rstb.2019.0100)
6. Kaur et al. 2020, Nucleic Acids Research. “Gene fragmentation and RNA editing without borders: eccentric mitochondrial genomes of diplonemids.” Comparing mitochondrial genomes of six diplonemids, the study found *Namystynia karyoxenos* genes split into over twice as many modules as other diplonemids, some only four nucleotides long. [Link](https://doi.org/10.1093/nar/gkz1215)
7. Zavadska et al. 2026, bioRxiv. “Inverse relationship between mitochondrial and non-coding nuclear DNA content in free-living kinetoplastids.” Fluorescence microscopy of ten free-living neobodonid isolates estimated 41–144 Mb of kinetoplast DNA per cell. [Link](https://doi.org/10.64898/2026.09.29.755400)
8. Volloch et al. 1991, Proceedings of the National Academy of Sciences. “Identification of negative-strand complements to cytochrome oxidase subunit III RNA in *Trypanosoma brucei*.” Reported negative-strand *cox3* RNA and RNA-dependent RNA polymerase activity, consistent with RNA-templated mRNA synthesis. [Link](https://doi.org/10.1073/pnas.88.23.10671)
9. Rodríguez-Ramos et al. 2026, Nature Communications. “Preparation method shapes the recovery and ecological interpretation of DNA and RNA soil viral communities.” Soil from Prosser, Washington irrigated tall wheatgrass plots was processed by seven DNA and RNA preparation methods, yielding 46 metagenomes and 39 metatranscriptomes publicly deposited. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13415888/)
10. Igo et al. 2000, Molecular and Cellular Biology. “Uridylate Addition and RNA Ligation Contribute to the Specificity of Kinetoplastid Insertion RNA Editing.” Nucleotide addition in *Trypanosoma brucei* extract was highly U-specific. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC102151/)
11. Kable et al. 1996, Science. “RNA Editing: A Mechanism for gRNA-Specified Uridylate Insertion into Precursor mRNA.” In a trypanosomatid in vitro system, uridine insertion proceeded by guide-directed mRNA cleavage, addition of uridines to the 5′ fragment, and ligation. [Link](https://doi.org/10.1126/science.273.5279.1189)
12. Lavrov et al. 2000, Proceedings of the National Academy of Sciences. “A novel type of RNA editing occurs in the mitochondrial tRNAs of the centipede Lithobius forficatus.” Mitochondrial tRNAs of the centipede *Lithobius forficatus* had up to five 3′ nucleotides edited, apparently by new synthesis using the acceptor stem’s 5′ end as a template. [Link](https://doi.org/10.1073/pnas.250402997)
13. Cheng et al. 2017, Genes. “A Comparative Study of the Structural Dynamics of Four Terminal Uridylyl Transferases.” A simulation study of four terminal uridylyl transferases described *Trypanosoma brucei* RET2 as the enzyme responsible for inserting uridines at editing sites. [Link](https://doi.org/10.3390/genes8060166)
14. Ochsenreiter et al. 2008, PLoS ONE. “Alternative mRNA Editing in Trypanosomes Is Extensive and May Contribute to Mitochondrial Protein Diversity.” Alternative editing of five *Trypanosoma brucei* mitochondrial mRNAs could produce novel reading frames, a result that extended an earlier report of a unique N-terminal sequence joined to part of Cox3. [Link](https://doi.org/10.1371/journal.pone.0001566)
15. Chen et al. 2015, Genome Biology and Evolution. “Combinatorial DNA rearrangement facilitates the origin of new genes in ciliates.” In *Oxytricha trifallax*, some germline DNA segments contributed to several distinct somatic genes, and the emergence of this alternative assembly was associated with the origin of new genes. [Link](https://doi.org/10.1093/gbe/evv172)

## Related conjectures

- [57. An uncultured kinetoplastid may insert guanosine or inosine, not just uridine, into its mitochondrial mRNAs](../../03-splicing/057-rna-editing-beyond-uridine/conjecture.md)
- [97. Nicks or labile bases in template-strand DNA may mark RNA editing sites in *Filamoeba* mitochondria](../../03-splicing/097-dna-breaks-and-rna-editing/conjecture.md)
- [40. RNA editing of a green-algal endosymbiont’s mRNA may turn many stop-codon-rich transcripts into protein-coding mRNAs within marine plankton](../../04-central-dogma/040-proposed-rna-editing-in-relic-nuclei/conjecture.md)
- [10. Some soil protists may recode their mitochondrial RNA from U to G at hundreds of sites](../../03-splicing/010-u-to-g-recoding-in-protist-mitochondria/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). A marine kinetoplastid may build some mitochondrial mRNAs from overlapping guide RNA templates rather than from genes (Version 5). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/24

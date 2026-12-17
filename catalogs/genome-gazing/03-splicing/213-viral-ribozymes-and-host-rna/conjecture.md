---
id: 213
title: "Hammerhead ribozymes from viruses or satellite RNAs may cleave the spliced leader of *Euglena* mRNAs"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Eukaryotic viruses", "Protists and algae", "RNA processing", "RNA-guided systems", "CRISPR", "Splicing and RNA processing", "Ribozymes", "Trans-splicing", "RNA viruses", "Algae", "Virology", "RNA biology", "hammerhead ribozyme", "spliced leader", "trans-ligation", "Two RNA viruses and satellite RNAs of Euglena in mine-creek sediment", "Microbes", "Plants and algae", "Genes and RNA", "RNA reads"]
related: [316, 26, 186, 85]
version: 1
released_at: "2026-12-17T16:21:04Z"
source: "https://conjectures.claude.com/genome-gazing/213"
---

# 213. Hammerhead ribozymes from viruses or satellite RNAs may cleave the spliced leader of *Euglena* mRNAs

## Teaser

RNA-seq reads from a mine creek show *Euglena* mRNAs beginning with viral RNA, joined at the bond that a hammerhead ribozyme is predicted to cleave.

## Significance if true

Hammerhead ribozymes are small catalytic RNAs that normally cleave the RNA in which they lie. If the conjecture is correct, a hammerhead carried by a virus or one of its satellite RNAs in the alga *Euglena* would cleave an RNA of the host. The target, recognized by base pairing, would be the spliced leader, a short capped sequence that *Euglena* adds to the start of its mRNAs. An RNA genome would thus also serve as an enzyme that acts on its host.

## Summary

Only artificial hammerheads were thought to cleave other RNAs in trans [1], but some natural ones can do so in heterologous cells [2][3]. Self-cleaved hammerhead transcripts of *Schistosoma mansoni* satellite repeats were also proposed to cleave other cellular RNAs in trans, and in vitro they cleaved RNA of the fluke’s synaptobrevin-like gene at a repeat-derived site in an intron [4]. Because cells can ligate ribozyme-cleaved RNAs [5], chimeric transcripts can be a sign of cleavage, as suggested for an intronic hammerhead of the *RECK* gene [6][7]. RNA-seq reads from a mine creek now reveal chimeric *Euglena* mRNAs in which the RNA of a virus replaces the 5′ part of the spliced leader. This virus and two satellite RNAs carry hammerheads complementary to the leader, all predicted to cleave it at the same phosphodiester bond (Fig. 1a). In one sequencing run, 2,589 reads placed the virus–leader junction at this bond (Fig. 1b), compared with 3 at a bond five nucleotides downstream. The junction recurred in Spain’s Río Tinto, and similar junctions with related viruses were found in other environments. A viral or satellite hammerhead may therefore cleave the leader at the predicted bond, producing the 3′ fragment to which viral RNA is joined (Fig. 1a).

![A typical hammerhead ribozyme cuts its own RNA, whereas a viral or satellite hammerhead is proposed to pair with and cut the spliced leader of a Euglena mRNA at the bond where viral RNA is seen joined, and bars show that virus 1 favors its predicted bond, that virus 2 favors a bond five nucleotides downstream of that bond, and that one search found more leader-matching hammerheads than expected by chance.](figures/figure.svg)

**Fig. 1.** Viral or satellite hammerhead ribozymes may cleave the spliced leader, a capped sequence that *Euglena* adds to its mRNAs. (a) Typical hammerheads cleave themselves (triangle), whereas these hammerheads would cleave the leader at a bond predicted from base pairing. This untested cleavage, followed by joining of the leader’s 3′ part to viral RNA at the same bond (dashed), could explain the chimeric mRNAs observed in RNA-seq (solid). (b) Bars count virus–leader junction reads for two hammerhead-carrying viruses, in one mine-creek RNA-seq run each. Virus 1 favors its predicted bond over a bond five nucleotides (5 nt) downstream (2,589 reads vs. 3), whereas virus 2 favors the downstream bond (638 vs. 31), which is at or next to its own predicted bond. (c) One search of 19,532 RNA datasets found 206 leader-complementary hammerheads, many of them related, compared with about 38 (at most 68) expected by chance from shuffles corrected for the cleavage triplet (uncorrected shuffled leaders gave 26). However, a separate, blind census of hammerheads gave results mostly near chance.

## Outcome

_None._

## Evidence

### E1. RNA-seq reads from a mine creek and Río Tinto show a viral RNA joined to the *Euglena* spliced leader at the bond predicted for hammerhead cleavage.

Total RNA-seq of Carnoulès mine-creek sediment yielded two hammerhead-containing viral genomes, termed viruses 1 and 2. The reads also revealed chimeras in which viral RNA replaced the 5′ part of the leader on *Euglena* mRNAs. If the virus 1 hammerhead cleaved the leader, the remaining 3′ fragment should begin at the bond predicted from base pairing between the leader and the ribozyme’s two arms (Fig. 2a). In one sequencing run, 2,589 reads indeed joined virus 1 to the leader at this bond (Fig. 2b), compared with 3 at a bond five nucleotides downstream. This preference recurred in two replicate creek runs and three poly(A)-selected runs from Río Tinto. Virus 2, by contrast, favored the downstream bond (638 reads compared with 31 in one run; Fig. 2b). In the virus 1 chimeras, the viral RNA also appeared to have been cleaved, because it nearly always ended at a single GUC triplet, a typical hammerhead target. Junctions were common at this site, with about 6 per 100 reads of uncleaved RNA in one run. At other GUC sites, junctions were almost absent (5 junctions in 93.8 million reads). These sites are an imperfect control: virus and leader share the GUC before the junction, and only the cleavage site also shares an upstream CUGA with the leader. However, no contig showed a template switch within this CUGA. The specificity of junctions for the cleavage site argues against template switching by reverse transcriptase as the source of the virus 1 chimeras, although 2–3% of virus 1–leader junctions in the creek, and 4–9% in Río Tinto, lay at other positions of the virus. No DNA copy of the junction was found in public contig indexes or in 25 DNA runs from other sites (none was available from the creek).

![A drawing aligns two virus–leader junctions under a hammerhead paired with the Euglena spliced leader, and columns show that virus 1 has 2,589 reads at the bond predicted for virus 1, which it also favors in three Río Tinto runs, and 3 at the bond five nucleotides downstream, whereas virus 2 has 31 and 638.](figures/ev-bond-chart.svg)

**Fig. 2.** RNA-seq reads show virus 1 RNA joined to the *Euglena* spliced leader at the bond predicted for hammerhead ribozyme cleavage. (a) Proposed base pairing between ribozyme and leader defines this bond, although leader cleavage is untested. A bond five nucleotides (nt) downstream serves as the control for virus 1. (b) Bars count reads spanning virus–leader junctions in one mine-creek sequencing run per virus. Virus 1 had 2,589 reads at the predicted bond compared with 3 at the control bond, a preference that recurred in three Río Tinto runs. Virus 2, whose hammerhead arms predict a different bond, had 31 reads at the bond predicted for virus 1 and 638 at the downstream bond.

**Limitations.** The viral RNA may cleave only itself and then be ligated to a leader cut by something else. Reads starting at or beside the predicted bond also occurred in 9 of 10 virus-free euglenid cultures.

- **Data:** Carnoulès creek RNA-seq (D1); Río Tinto RNA-seq (D2); *E. mutabilis* culture RNA (D4)
- **Inputs:** Three runs of stranded total RNA-seq from one Carnoulès sediment (PRJEB31731: ERR3224615, ERR3224616, ERR3224617), three poly(A)-selected runs from Río Tinto (PRJNA280800: SRR2001629, SRR1981072, SRR2000255), and a third dataset (PRJNA540505). The virus 1 genome (at least 6.4 kb, with polymerase and coat protein genes), assembled from public runs. RNA from cultured *Euglena mutabilis* (ERR351285–ERR351290) and public runs from ten virus-free euglenid cultures, including SRR35919547. As virus-free soils, 12 metatranscriptomes from Yellowstone hot-spring runoff (including SRR29605728, PRJNA1128214, and SRR29605735, PRJNA1128216) that contain *Euglena* reads but lack reads of the creek viruses and satellites.
- **Method:** A custom program counted the raw reads that matched each junction exactly. For virus 1, the predicted bond was compared with the downstream bond in run ERR3224616 (2,589 versus 3 counting read 2 only; 4,340 versus 7 counting read pairs), and the viral cleavage site was compared separately with 310 other GUC sites that lack a hammerhead. A 27-nucleotide query identified public runs with the junction. The 25 best-covered joined mRNAs were all matched to *E. mutabilis* culture RNA. Chimeras with non-viral RNA were counted once per molecule, at the predicted bond and four neighboring bonds. Expected junction counts were derived from reads of uncleaved RNA, and only counts of host partner RNAs were tested statistically (Fisher’s exact test).
- **Outputs:** Read counts of joined and uncleaved RNA for each virus, bond, and run.

### E2. Sequence comparisons predict that both viral and satellite hammerheads pair with the leader, and RNA-seq from other environments shows similar junctions in a related virus family.

When hammerhead sequences from the creek were compared with the spliced leader, the two arms of the virus 1 hammerhead were complementary to 11 and 6 nucleotides flanking the predicted bond. The hammerheads of two satellite RNAs fit this bond just as well. Such satellite hammerheads were 15–31 times as abundant as that of virus 1 in the creek and Río Tinto, so the leader could be cleaved by a satellite. Satellite-like RNAs were also joined to the leader at this bond, less often than virus 1 in the creek but six times as often in Río Tinto. More broadly, 19,532 RNA datasets yielded 206 distinct hammerheads complementary to the leader, compared with about 38 expected by chance (Fig. 1c). In a related family of tombus-like viruses, the hammerhead is complementary not only to the leader but also to a site upstream of the coat protein gene. One member was joined at this site to the leader’s 3′ fragment in three libraries from triplicate samples of one microbial mat (34–79 molecules each, compared with 0–1 at a neighboring bond), as were two other members in sediments. Such junctions were also found for six more tombus-like viruses and a satellite, in data from at least four further laboratories.

**Limitations.** Predicted pairing does not establish that the hammerheads select the bond or cleave it efficiently. A separate, blind hammerhead census found leader complementarity mostly near chance, with 46 first-arm matches compared with 45 expected.

- **Data:** Microbial mat RNA-seq (D5); Sediment RNA-seq (D6); Public RNA datasets
- **Inputs:** Hammerheads of the creek viruses and satellites, and the *E. mutabilis* leader derived from raw reads. Hammerheads from 19,532 RNA datasets and a *Euglena* leader sequence. Eighteen tombus-like viruses, three French microbial-mat libraries (PRJNA295127: SRR7428107, SRR7428108, SRR7428109), and sediment runs SRR14039879 (PRJNA716119), SRR22269857, SRR22269858, and SRR22269859 (PRJNA901146), and SRR14039584. For a wider junction search, 1,725 RNA runs that contain the leader, including ERR2654253–ERR2654258.
- **Method:** Consecutive base pairs between each arm and the leader were counted outward from the catalytic core. In the 19,532 datasets, a hammerhead counted as complementary if it had a strong stem II and a pairing score of 34 or more. Hammerheads were merged if they shared 6 arm I, 12 core, and 10 arm III nucleotides. Shuffled leaders, with a correction for their lack of a GUC site, gave the number expected by chance (about 38, and at most 68). In the mat libraries, a junction needed at least nine viral nucleotides upstream, and read pairs with distinct mate starts counted as separate molecules. Junction counts were compared without statistical tests. Allowing a bulged nucleotide in the virus 2 pairing was exploratory.
- **Outputs:** Pairing scores of each hammerhead with real and shuffled leaders, the nucleotide before the bond at each viral site, and joined molecules per bond and library.

### E3. Creek RNA-seq reads show that joining favors cleaved ends, as expected for ligation, and rarely links virus 1 or satellites to bacterial or chloroplast RNA.

In the creek reads, five viral and satellite RNAs were also joined to one another, so cleaved ends could be compared with natural, uncleaved ones. Hammerhead-cleaved ends carry 2′,3′-cyclic phosphate and 5′-hydroxyl groups, which the RtcB ligase of bacteria can join [8], and two host mRNAs in the creek encode RtcB. As expected for such a ligase, cleaved 3′ ends formed about 630 junctions with cleaved 5′ ends. With natural 5′ ends, they did not form any, although indiscriminate joining predicted about 460 (Fig. 3a). In a separate count, 1,571 of 1,598 other junctions at cleaved ends were exact. Such frequent, precise joining argues against template switching by the viral replicase. The junctions could still have formed after cell lysis or during library preparation, but they would then involve the sediment’s bacterial and chloroplast RNAs in proportion to their abundance. Library artifacts, measured as chimeras at internal positions of uncleaved RNAs, roughly met this expectation. By contrast, cleaved 3′ ends of virus 1 and the satellites formed only 8 junctions with bacterial RNA (80 expected) and did not form any with chloroplast RNA (58 expected; Fig. 3b); their cleaved 5′ ends formed 15 (60 expected) and 3 (45 expected), respectively. Unlike the artifacts, junctions at these ends therefore did not draw their partners at random from the sample.

![A drawing of a hammerhead-cut RNA marks its natural and cleaved ends, and two column charts show cleaved 3′ ends of viral and satellite RNAs forming about 630 junctions with cleaved 5′ ends and none with natural 5′ ends (about 460 expected), and cleaved 3′ ends of virus 1 and the satellites forming 8 with bacterial RNA (80 expected) and none with chloroplast RNA (58 expected).](figures/ev-ends-chart.svg)

**Fig. 3.** Junction counts from creek RNA-seq show that joining favors hammerhead-cleaved ends, consistent with ligation. (a) Among five viral and satellite RNAs, cleaved 3′ ends formed about 630 junctions with cleaved 5′ ends but none with natural, uncleaved 5′ ends (control), for which indiscriminate joining predicted about 460 (dashed bar). (b) Cleaved 3′ ends of virus 1 and the satellites, counted together, formed 8 junctions with bacterial RNA and none with chloroplast RNA. Dashed bars show the counts expected from RNA abundance if joining followed cell lysis (80 and 58, respectively). The shortage of junctions with bacterial RNA is not decisive.

**Limitations.** The leader could still have been ligated after cell lysis, because the hammerhead arms could hold it in place. About 1,000 junctions in one run linked viral or satellite RNAs inferred to occupy different cells.

- **Data:** Carnoulès creek RNA-seq (D1); Ribozyme reaction sequencing reads
- **Inputs:** Three sequencing runs from the creek (PRJEB31731: ERR3224615, ERR3224616, ERR3224617). Assemblies, from public reads, of viruses 1 and 2, a 735-nucleotide linear RNA, and satellites 1, 2, and 4 (1,506, 1,544, and 1,451 nucleotides). Sequencing reads of four ribozymes and their inactive mutants, transcribed in a T7 reaction (PRJNA1112432).
- **Method:** The types of end at each junction were recorded in 20 million read pairs, and a custom program counted extra nucleotides in 132 million pairs (ERR3224616, ERR3224617). Expected partner counts were calculated from RNA abundance by mass (length multiplied by read depth), both for cleaved ends and for internal positions of uncleaved RNAs. Which viral and satellite RNAs share cells was inferred from how often the end of one was joined to a broken molecule of another, and the control for ligation in cells was post hoc. Observed and expected counts were compared without statistical tests.
- **Outputs:** Observed and expected junctions for each end type and partner RNA, and extra nucleotides per junction.

### E4. Creek RNA-seq reads also show short leader-matching pieces on a viral mRNA but do not support transfer of the leader’s capped 5′ fragment.

The creek reads were also searched for the spliced leader’s capped 5′ fragment, whose transfer to a viral mRNA would resemble cap snatching by influenza polymerase [9]. Short pieces matching this fragment were found joined to the start of the virus 2 coat protein mRNA (6–7% of the reads at this start, in three runs from one sediment). Cleavage at the leader bond that virus 2 favors would split a tract of eight uridines after the third uridine, and most pieces indeed ended in three uridines. Stretches of six to eight uridines were not found, arguing against template switching into an uncleaved leader. Nor was an AG splice acceptor or a complete leader found at the mRNA start, which argues against ordinary trans-splicing, a proposed source [10] of dinoflagellate leaders on viral RNA [11][12]. However, the pieces may not derive from whole, capped fragments, because they were 2–4 nucleotides shorter at the 5′ end than reads of host leaders, which were themselves rarely complete (Fig. 4a). Moreover, ligation could have followed lysis, because RNAs inferred to occupy other cells were joined to the coat mRNA about as often as chance predicts (38% of its junctions with viral and satellite RNAs in one run and 47–49% in two others, against a predicted 39–43%; Fig. 4b). For both reasons, the reads do not support cap snatching.

![Three aligned RNAs show that leader-matching pieces on the virus 2 coat mRNA are 2–4 nucleotides shorter at the 5′ end than host leader reads and fall short of the expected capped fragment, and a chart shows RNAs inferred to occupy other cells joined to this mRNA about as often as chance predicts (38% and 47–49% against 39–43%).](figures/ev-heads-chart.svg)

**Fig. 4.** Pieces matching the *Euglena* spliced leader on virus 2 coat mRNA do not support transfer of the leader’s capped 5′ fragment. (a) The pieces are 2–4 nucleotides (nt) shorter at the 5′ end than leaders in host reads (control), themselves rarely complete. Caps were not measured. (b) RNAs inferred to occupy other cells form 38% (one sequencing run) and 47–49% (two others) of this mRNA’s junctions with viral and satellite RNAs, compared with 39–43% expected by chance, so ligation may follow lysis. Whiskers span ranges.

**Limitations.** Short sequence matches alone cannot show whether the pieces are capped leader fragments. Pieces were rare or undetected on other RNAs expected to carry them, including virus 1, whose hammerhead pairs better with the leader.

- **Data:** Carnoulès creek RNA-seq (D1); Third-lab sample (D3)
- **Inputs:** Three sequencing runs from the creek, without poly(A) selection (PRJEB31731: ERR3224615, ERR3224616, ERR3224617), and a third laboratory’s dataset (PRJNA540505), which contains a relative of virus 2. The virus 2 genome (at least 5,464 nucleotides, with polymerase and coat protein genes), assembled from public reads.
- **Method:** The coat protein mRNA was taken to start at the inferred cleavage site of virus 2 (position 3,951, 23 nucleotides before the start codon). A custom program counted reads whose sequence upstream of this site exactly matched either the leader or the virus. Start positions of the leader pieces were compared with those of leaders on host mRNAs, and pieces of 15–20 nucleotides counted as whole 5′ fragments. Complete leaders were sought in 60 million read pairs. Pieces were also sought on virus 1, the virus 2 relative and a circular RNA whose hammerhead can pair with the leader.
- **Outputs:** Reads with leader or viral sequence upstream of the site in each run, the length and start position of each piece, and the number of uridines at each junction.

## Validation

_None._

## Follow-ups

*If hammerhead ribozymes of Euglena viruses or their satellites cleave the host’s spliced leader…*

### Q1. Does one hammerhead both shut off host translation and switch on viral coat protein production?

Viruses commonly silence host genes with proteins, but when mRNAs share a leader, one ribozyme might suffice. Vaccinia virus’s cap-removing enzymes favor translation of its later mRNAs [13], and some plant viruses use 3′ RNA structures instead of caps [14]. In one tombus-like family, hammerheads match both the *Euglena* leader and a site before the coat gene, so they might uncap host mRNAs while releasing a cap-independent coat mRNA. An answer could show whether RNA catalysis couples host shutoff to virus assembly.

### Q2. Do other viruses and viroid-like RNAs carry leader-cutting ribozymes that reveal their hosts?

Many viruses are known only as sequences, and a ribozyme’s target could reveal which organisms they infect. Matches to CRISPR spacers already suggest prokaryotic hosts for some viroid-like RNAs [15], and spliced leaders could offer a similar clue in eukaryotes. Leaders from 148 eukaryotic species appeared phylum-specific [16], so a ribozyme with a conserved match to the leader shared by diverse dinoflagellates [17] would suggest a dinoflagellate or closely related host. An answer might show whether ribozymes have repeatedly exploited leaders as a weak point.

## Data sources

### D1. Carnoulès creek RNA-seq

Stranded total RNA reads from Carnoulès mine-creek sediment, three runs

- [PRJEB31731](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB31731)
- [ERR3224615](https://www.ebi.ac.uk/ena/browser/view/ERR3224615)
- [ERR3224616](https://www.ebi.ac.uk/ena/browser/view/ERR3224616)
- [ERR3224617](https://www.ebi.ac.uk/ena/browser/view/ERR3224617)

### D2. Río Tinto RNA-seq

Poly(A) RNA reads from Río Tinto, Spain, a second lab

- [PRJNA280800](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA280800)
- [SRR2001629](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2001629)
- [SRR1981072](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1981072)
- [SRR2000255](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2000255)

### D3. Third-lab sample

RNA reads from a third lab’s sample

- [PRJNA540505](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA540505)

### D4. *E. mutabilis* culture RNA

RNA reads from cultured *Euglena mutabilis*

- [ERR351285](https://www.ebi.ac.uk/ena/browser/view/ERR351285)
- [ERR351286](https://www.ebi.ac.uk/ena/browser/view/ERR351286)
- [ERR351287](https://www.ebi.ac.uk/ena/browser/view/ERR351287)
- [ERR351288](https://www.ebi.ac.uk/ena/browser/view/ERR351288)
- [ERR351289](https://www.ebi.ac.uk/ena/browser/view/ERR351289)
- [ERR351290](https://www.ebi.ac.uk/ena/browser/view/ERR351290)

### D5. Microbial mat RNA-seq

Three microbial-mat RNA libraries containing a related virus family

- [PRJNA295127](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA295127)
- [SRR7428107](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7428107)
- [SRR7428108](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7428108)
- [SRR7428109](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7428109)

### D6. Sediment RNA-seq

Sediment metatranscriptome runs containing related tombus-like viruses

- [PRJNA716119](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA716119)
- [SRR14039879](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039879)
- [PRJNA901146](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA901146)
- [SRR22269857](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22269857)
- [SRR22269858](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22269858)
- [SRR14039584](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14039584)

## References

1. De la Peña et al. 2017, Molecules. “The Hammerhead Ribozyme: A Long History for a Short RNA.” This review of hammerhead ribozyme history stated that natural hammerheads act exclusively in cis, self-cleaving their own RNA, whereas trans-acting forms were artificial constructs. [Link](https://doi.org/10.3390/molecules22010078)
2. Zhang & Zhang 2026, Frontiers in Microbiology. “Systematic discovery of novel ribozymes with gene silencing properties from global deep-sea RNA viromes.” Natural deep-sea viral hammerheads cleaved HIV-1 *pol* and HSV-1 *ICP4* mRNAs in human cells, and the authors speculated they might modulate host defense transcripts. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC13481778/)
3. Vazquez-Tello et al. 2002, Nucleic Acids Research. “Efficient trans-cleavage by the Schistosoma mansoni SMalpha1 hammerhead ribozyme in the extreme thermophile Thermus thermophilus.” The *Schistosoma mansoni* SMalpha1 hammerhead ribozyme trans-cleaved a target RNA in vitro, optimally at 70 °C, and in *Thermus thermophilus*; no natural animal hammerhead of this kind had yet been shown to trans-cleave host mRNA in vivo. [Link](https://pubmed.ncbi.nlm.nih.gov/11917021/)
4. Ferbeyre et al. 1998, Molecular and Cellular Biology. “Schistosome Satellite DNA Encodes Active Hammerhead Ribozymes.” Hammerhead transcripts of *Schistosoma mansoni* Smα satellite repeats self-cleaved in vitro and in vivo, were proposed to cleave other cellular RNAs in trans, and in vitro cleaved RNA of a synaptobrevin-like gene; cleavage of a non-repeat RNA in the animal was not shown. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC108972/)
5. Lindley et al. 2024, Science. “Ribozyme-activated mRNA trans-ligation enables large gene delivery to treat muscular dystrophies.” Ribozyme cleavage of two separate mRNAs, leaving repair-pathway-like 2′,3′-phosphate and 5′-hydroxyl ends, triggered scarless trans-ligation and full-length protein expression in eukaryotic cells and muscle. [Link](https://doi.org/10.1126/science.adp8179)
6. Perreault et al. 2011, PLoS Computational Biology. “Identification of Hammerhead Ribozymes in All Domains of Life Reveals Novel Structural Variations.” Two cow ESTs matched the *RECK* intronic hammerhead’s 3′ cleavage product fused to U5 or U6 snRNA sequences, suggesting the ribozyme may act in vivo. [Link](https://doi.org/10.1371/journal.pcbi.1002031)
7. De la Peña & García-Robles 2010, EMBO Reports. “Intronic hammerhead ribozymes are ultraconserved in the human genome.” Intronic hammerhead ribozymes, reported as ultraconserved in the human genome, showed high self-cleavage activity in vitro, and *RECK* expressed sequence tags joined the self-cleaved intron to U5 or U6 snRNA fragments. [Link](https://doi.org/10.1038/embor.2010.100)
8. Tanaka & Shuman 2011, Journal of Biological Chemistry. “RtcB Is the RNA Ligase Component of an *Escherichia coli* RNA Repair Operon.” Purified *Escherichia coli* RtcB alone joined broken tRNA-like stem-loops bearing 2′,3′-cyclic phosphate and 5′-OH ends, forming a 2′-OH, 3′,5′-phosphodiester splice junction. [Link](https://doi.org/10.1074/jbc.c111.219022)
9. Koppstein et al. 2015, Nucleic Acids Research. “Sequencing the cap-snatching repertoire of H1N1 influenza provides insight into the mechanism of viral transcription initiation.” High-throughput sequencing of H1N1 mRNA 5′ ends showed the viral polymerase cleaving capped host transcripts, including snRNAs and snoRNAs, after purines and priming transcription through single base pairs. [Link](https://doi.org/10.1093/nar/gkv333)
10. Benites et al. 2022, Virus Evolution. “Multiple waves of viral invasions in Symbiodiniaceae algal genomes.” Mistaken host splicing was proposed to add dinoflagellate spliced leaders to viral mRNAs. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9651163/)
11. Levin et al. 2017, The ISME Journal. “Evidence for a role of viruses in the thermal sensitivity of coral photosymbionts.” Transcriptomes of heat-stressed *Symbiodinium* yielded a novel positive-sense single-stranded RNA virus genome and NCLDV transcripts whose expression shifted with temperature, implicating viruses in thermal sensitivity. [Link](https://doi.org/10.1038/ismej.2016.154)
12. Veglia et al. 2023, Communications Biology. “Endogenous viral elements reveal associations between a non-retroviral RNA virus and symbiotic dinoflagellate genomes.” Endogenous viral elements revealed associations between a non-retroviral RNA virus and symbiotic dinoflagellate genomes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10235124/)
13. Cantu et al. 2020, PLoS Pathogens. “Poxvirus-encoded decapping enzymes promote selective translation of viral mRNAs.” Vaccinia virus decapping enzymes, known to induce decay of both host and viral mRNAs, were required for selective translation of viral mRNAs made after DNA replication. [Link](https://doi.org/10.1371/journal.ppat.1008926)
14. Simon and Miller 2013, Annual Review of Microbiology. “3′ Cap-Independent Translation Enhancers of Plant Viruses.” This review described 3′ untranslated elements that attract initiation factors or ribosomes to uncapped RNAs of plant positive-strand RNA viruses. [Link](https://doi.org/10.1146/annurev-micro-092412-155609)
15. Lee et al. 2023, Cell. “Mining metatranscriptomes reveals a vast world of viroid-like circular RNAs.” Metatranscriptomes and plant transcriptomes yielded 11,378 viroid-like circular RNAs, including ones with unusual ribozymes, and CRISPR spacer matches suggested that some replicate in prokaryotes. [Link](https://doi.org/10.1016/j.cell.2022.12.039)
16. Bitar et al. 2013, Frontiers in Genetics. “The spliced leader trans-splicing mechanism in different organisms: molecular details and possible biological roles.” Spliced leaders from 148 species in seven phyla were highly conserved within a phylum but seemed to share little similarity between phyla. [Link](https://doi.org/10.3389/fgene.2013.00199)
17. Zhang et al. 2007, Proceedings of the National Academy of Sciences. “Spliced leader RNA trans-splicing in dinoflagellates.” Nuclear-encoded mRNAs of 15 species representing all major dinoflagellate orders received a conserved 22-nucleotide spliced leader. [Link](https://doi.org/10.1073/pnas.0700258104)

## Related conjectures

- [316. A circularly permuted group II ribozyme may trans-splice itself onto RNAs of its *Thermus* host](../../03-splicing/316-permuted-thermus-ribozyme/conjecture.md)
- [26. Human cells may religate and translate mRNAs cleaved by the antiviral enzyme RNase L](../../04-central-dogma/026-possible-religation-of-cleaved-mrnas/conjecture.md)
- [186. Some molds may cleave mRNAs at a seven-nucleotide motif and circularize the upstream fragments](../../03-splicing/186-circular-rnas-in-molds/conjecture.md)
- [85. RNA of some toti-like viruses may enter the nucleus and acquire host exons by trans-splicing](../../03-splicing/085-host-exons-on-viral-rna/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Hammerhead ribozymes from viruses or satellite RNAs may cleave the spliced leader of *Euglena* mRNAs (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/213

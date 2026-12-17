---
id: 164
title: "Oncaeid copepods may excise transposon-filled intron segments and even exons from within genes in somatic cells"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Invertebrates", "Genome rearrangement", "Mobile elements", "Marine", "Mobile genetic elements", "DNA elimination", "Transposons", "Germline", "Genome evolution", "Mobile DNA", "Transposon excision", "Programmed DNA elimination", "Copepods", "An Oncaea-like marine copepod and related oncaeids", "Animals", "Genes and RNA", "Evolution", "DNA reads"]
related: [73, 60, 123, 52]
version: 1
released_at: "2026-12-17T16:20:36Z"
source: "https://conjectures.claude.com/genome-gazing/164"
---

# 164. Oncaeid copepods may excise transposon-filled intron segments and even exons from within genes in somatic cells

## Teaser

In plankton DNA, the same copepod genes occur with and without transposon-like inserts, and the insert-free copies vary as if produced by separate excisions.

## Significance if true

Most animals carry the same genome in nearly every cell. In a few animals, however, somatic cells eliminate DNA, mostly repeats, chromosome segments, or whole genes. Single-celled ciliates go further and are the only eukaryotes known to eliminate DNA from within genes throughout the genome. If the conjecture is correct, marine copepods called oncaeids would be among the first animals found to do likewise. The same genes would then be long in the germline but short in the rest of the body.

## Summary

Some animals rearrange immune genes in somatic cells [1], chromosome breakage cuts some nematode genes [2], and the transposase-derived gene *Pgbd5* is reported to promote somatic DNA rearrangements in mouse brain [3]. Certain copepods eliminate somatic DNA [4][5], mainly repeats [6][7], but reports differ on whether they also lose coding sequence [8][9]. Long DNA reads from plankton now show that genes of an *Oncaea*-like copepod occur in two versions. The rare version carries transposon-like inserts, as germline genes do in *Paramecium* [10][11], whereas in the common version, each insert is missing and its flanks meet at a junction (Fig. 1a). If inherited, this junction should be identical in any two molecules of the same haplotype. However, within each of ten putatively single oncaeids of related species, junctions in introns differ in 19–51% of such pairs, compared with less than 6% in most controls (Fig. 1b). Moreover, many oncaeid germ-cell genes and some expressed exons are nearly absent from bulk DNA, which should be mostly somatic. Oncaeids may thus retain certain exons and transposon-filled parts of introns in the germline but excise them independently in different somatic cells (Fig. 1a).

![Most animals keep the same gene in germline and somatic cells, whereas an oncaeid copepod may cut a transposon-like insert and an exon out of a long germline gene, leaving short genes with different junctions in different somatic cells, and bar charts show different junctions in 19–51% of oncaeid DNA pairs against 6% or less in most controls and 90 expressed exons at 4% of full copy number against 98% for controls.](figures/figure.svg)

**Fig. 1.** Oncaeid copepods may excise exons and transposon-filled parts of introns (inserts) from somatic DNA. (a) Unlike most animals, an *Oncaea*-like copepod may convert long germline genes, rare in DNA reads, into common short somatic versions. Solid outlines mark observations, and dashed outlines mark proposals or expectations. (b) Junctions (ticks in a), where a missing segment’s flanks meet, should be identical in same-haplotype DNA pairs if inherited. However, intron junctions differ more often in 10 related oncaeids (putatively single animals, 19–51% of pairs) than in most controls (other animals, including nine noncopepods at 0–3% and other copepods at 1–6%), as expected if each cell makes its own cuts. The highest controls, including other crustaceans (14%) and an apparently pooled sample (21%), come from a replication test. (c) In one bulk, presumably somatic, oncaeid DNA sample, 90 exons chosen for scarcity elsewhere fall below the copy number expected (4% vs. about 50% of full) if one female carried them in all her cells (clear in 1 of 3 samples), unlike matched controls (retained sequences, 98%). Somatic cells may lack these exons. Long DNA reads from three other plankton samples also nearly lacked these exons (9 molecules, 8 at one repeat gene; at least 956 expected), but a check of the female’s DNA share and tests on further females missed their thresholds.

## Outcome

_None._

## Evidence

### E1. Long reads from pooled plankton reveal rare oncaeid gene copies with transposon-like inserts, alongside common insert-free copies that often vary in length.

Three PacBio HiFi runs contained about 1,700 DNA molecules in which genes of an *Oncaea*-like copepod carried inserts in their introns or coding sequence. These insert-bearing copies were a small minority, between 1 in 450 and about 1 in 5,000 gene copies, and the rest were insert-free and about 90% shorter. The inserts could themselves be new introns, which transposons can generate in copepods [12], but only 9 of 233 inserts with precise boundaries had the GT-AG ends typical of introns. If the inserts are cut out of DNA rather than spliced out of RNA, imprecise excisions should leave different amounts of sequence at the junction between the two flanks (Fig. 2a). Indeed, otherwise identical insert-free molecules often differed in length by at least 8 bases of nonrepetitive sequence (153 of 444 pairs; Fig. 2b). By contrast, such differences were rare in two sets of other animals (18 of 2,018 and 2 of 167 pairs). The insert-free copies thus vary as the products of separate excisions would.

![Two proposed excisions lead from a rare gene copy with a transposon-like insert to two common insert-free copies of unequal length, and bars show that 34% of otherwise identical DNA molecule pairs differ in length in an Oncaea-like copepod, against 0.9% and 1.2% in two control sets of other animals.](figures/ev-forms-chart.svg)

**Fig. 2.** Insert-free gene copies of an *Oncaea*-like copepod often vary in length. (a) Rare copies carry a transposon-like insert whose proposed separate, imprecise excisions would leave unequal amounts of sequence at the junction, where the insert’s flanks meet. (b) In the copepod, 153 of 444 pairs of otherwise identical DNA molecules (34%) differed in length by at least 8 nonrepetitive bases. By contrast, 18 of 2,018 and 2 of 167 pairs differed in the controls, two sets of other animals from the same long-read sequencing runs of pooled plankton.

**Limitations.** The length differences could partly reflect inherited variation rather than somatic excision. In two of three sequencing runs, insert-bearing and insert-free copies came mostly from different individuals, so they could belong to sister lineages.

- **Data:** Pacific plankton HiFi runs (D1); mRNA assemblies from sinking particles off Hawaii
- **Inputs:** PacBio HiFi runs ERR16662438, ERR16662439, and ERR16662440 of pooled Pacific plankton (PRJEB107967), with other animals in the same runs as controls. The gene set consisted of mRNAs assembled from sinking particles off Hawaii (SRR37098181–SRR37098183, PRJNA1416992), and the insert-rich sample (seawater filter SRR5788374) was selected from 2,161 runs.
- **Method:** Custom programs located inserts and junctions by aligning insert-bearing molecules to insert-free molecules and mRNAs. The count of gaps between substitution-free molecules was exploratory, and the copepod was itself selected by these gaps. The separate test compared junction lengths between near-identical molecules at 104 loci, and its post hoc filter required both molecules to span the site.
- **Outputs:** Copies of each gene with and without inserts, and the percentage of molecule pairs that differ in junction length in each class of locus.

### E2. The same long reads show an excess of single-base differences at junctions where hAT-type transposons are missing, as expected from repeated excision.

Some inserts of the *Oncaea*-like copepod are hAT-type transposons, flanked by two imperfect copies of an 8-bp target site. In molecules without the insert, a single copy of this site forms the junction. Near-identical molecules should share this junction if it is inherited, whereas junctions from independent hAT excisions can differ by one base, as in *Arabidopsis* [13] (Fig. 3a). Across 7,580 candidate junctions, mostly outside known genes, near-identical reads showed 45 differences at the two middle bases of the target site. Only 7.2 such differences were expected by chance, giving a 6.3-fold excess (95% interval 4.0–9.8; Fig. 3b). By contrast, differences at control sites stayed near chance (1.1-fold). The excess at junctions persisted when only pairs of reads without any other substitution were counted and when CpG transitions were excluded. If the differences were inherited, this excess should grow as the reads in a pair become more divergent, but it stayed roughly constant. The excess was concentrated in pairs that also differed at an imprecise junction (41 differences, compared with 5.7 expected) and nearly absent from pairs that shared all such junctions. Together, these patterns fit independent excisions of the same inserts.

![A drawing contrasts two reads that inherit one junction with two reads from independent transposon excisions that differ at a middle base, and bars show single-base differences at 6.3 times the chance level at junctions, 1.1 times at control sites and 1.2 to 1.4 times in less sensitive tests of other loci and samples.](figures/ev-middles-chart.svg)

**Fig. 3.** Near-identical reads (at most one substitution per kb) from an *Oncaea*-like copepod show excess single-base differences at junctions, the single target-site copies where hAT-type transposons are missing. (a) Inherited junctions should match, whereas junctions from independent excisions can differ. (b) The two middle bases of candidate junctions showed 45 differences, compared with 7.2 expected by chance from flanking positions (6.3-fold, 95% interval 4.0–9.8). Control sites, which are junction-like sequences and positions shifted from the junction, stayed near chance (1.1-fold). Less sensitive tests of other loci and samples gave only 1.2–1.4 times the chance level.

**Limitations.** Ordinary transposon excision [14][15], if unusually frequent, could explain the differences without programmed DNA elimination. In one realignment, the excess grew with divergence, doubling in slightly diverged read pairs, as expected for inherited differences.

- **Data:** Pacific plankton HiFi runs (D1); Plankton short-read runs (D4)
- **Inputs:** PacBio HiFi runs ERR16662438, ERR16662439, and ERR16662440 of pooled Pacific plankton (PRJEB107967), with 7,580 of 10,123 candidate junctions held out for the count. Further tests used 525 positions at other loci of the same runs, 38 short-read runs of other samples, and recent hAT sites of three fish and five insects.
- **Method:** Insert ends in short reads were used to locate junctions, without reference to the middle bases. A custom program counted two long reads as near-identical if they had at most one substitution per kb over at least 1.5 kb. The expected number of differences was twice the mean number at 12 flanking positions. Tests of the first of three junction sets, the other loci and the other samples were specified in advance, whereas pooling the sets and excluding CpG transitions were exploratory. The junction count was not independent of the reads in which the excess was found.
- **Outputs:** Observed and expected base differences by junction set, position around the junction, pair divergence, and control class.

### E3. Short reads from what appear to be single oncaeids show that junctions in introns differ even between DNA molecules of the same haplotype.

Within one animal, DNA molecules of the same haplotype should share every inherited junction but could differ at junctions made in separate cells (Fig. 4a). Pairs of same-haplotype molecules were therefore compared in ten oncaeids captured on seawater filters, with each oncaeid inferred to be a relative of the *Oncaea*-like copepod and the only animal of its species on its filter. Depending on the animal, 19–51% of pairs had different junctions in introns, seen as gaps in their alignment (Fig. 4b). Such gaps were much rarer in other copepods (1–6% of pairs) and in nine noncopepod animals (0–3%), and they were nearly absent between PCR duplicates (0.3%). This contrast recurred in a replication test, in which 12 of 30 pairs differed in a further oncaeid, compared with 38 of 4,118 in other copepods from the same cruises. The varied junctions could thus arise within individual oncaeids.

![Two same-haplotype DNA molecules of one animal should share an inherited junction, but bars show different junctions in 19–51% of pairs in ten oncaeids against at most 6% in three control groups, and in 40% in a further oncaeid against 0.9% in other copepods and 21% in the highest control.](figures/ev-singles-chart.svg)

**Fig. 4.** Intron junctions, where a missing insert’s flanks meet, often differ between same-haplotype DNA molecules from apparently single oncaeid copepods. (a) Molecules sharing alleles (diamonds) should match at inherited junctions but could differ at junctions made in separate cells, leaving an alignment gap. (b) Across animals, 19–51% of pairs differed in oncaeids, compared with 1–6% in other copepods and 0–3% in noncopepods. PCR duplicates are copies of one molecule. In the replication test, 12 of 30 oncaeid pairs differed, compared with 38 of 4,118 in other same-cruise copepods. Apparently pooled animals reached 21%, and other crustaceans (not shown) reached 14%.

**Limitations.** The junction differences could be inherited, because some samples could hold multiple animals. Somatic excision predicts individuals carrying both insert-bearing and insert-free copies, but a test of exons in 17 other samples showed no such individual.

- **Data:** Seawater filter runs (D3)
- **Inputs:** Short reads from 13 seawater filters (14 runs from PRJNA385854, PRJNA385855, and PRJNA1196485, including SRR5788071 and SRR5720259), retrieved with about 7,000 genes as baits. Controls, which differed in library kit, baits, or depth, were other copepods (single *Eurytemora* and *Tigriopus* pools), single non-copepod animals, and PCR duplicates.
- **Method:** A custom program tested for single animals by comparing the rate of third alleles in read trios with the sequencing error rate. Of 15 oncaeids, ten (from three species) had enough reads and were inferred to be single. Molecule pairs were phased by shared alleles, and their junctions counted as different when the sequences diverged and realigned three or more bases apart. The phasing rule of the main count was post hoc, whereas the replication test and the 17-sample test were specified in advance.
- **Outputs:** For each animal, the third-allele rate and the percentages of same-haplotype pairs and PCR duplicates with different junctions.

### E4. In bulk plankton DNA, many oncaeid germ-cell genes and some expressed exons are nearly absent, as expected if only the germline retains them.

Bulk DNA, which should be mostly somatic, was used to estimate the copy number of germ-cell genes from nine chosen families. Across five oncaeid species, these genes were nearly absent in 44 of 71 gene–species combinations, compared with 0 of 38 in two co-sampled copepod species (Fig. 5a). Individual exons were then examined in three samples that provided both RNA and DNA. In each, an inferred single female or her brood was estimated to supply about half of her species’ DNA. An exon present in all her cells should thus reach about 50% of full copy number even if only she carried it. However, some exons of the females’ putative oocyte mRNAs reached just 5% in the DNA of the three samples combined (Fig. 5b). A second count, of expressed exons chosen for their scarcity in other datasets, clearly agreed in only one of the samples, where 90 such exons reached 4% (about 4 of 91 expected reads; Fig. 1c). By contrast, matched control sequences reached 98% (74–134%), or 117% in a second draw. Where a scarce exon had an alternative, transcripts carrying one or the other shared most flanking alleles, suggesting that part of the gene is missing rather than a whole gene copy. Loss from somatic DNA could explain the scarce exons, whereas ordinary transposon excision or unstable introns could not.

![Germ-cell genes are nearly absent in 62% of oncaeid gene–species combinations and in none from control copepods, and some putative oocyte exons reach 5% of full copy number against about 50% expected, with each sequence drawn as a dashed gap in somatic DNA.](figures/ev-germ-chart.svg)

**Fig. 5.** Many oncaeid germ-cell genes and some expressed exons are nearly absent from bulk plankton DNA, possibly through somatic loss. (a) Genes from nine chosen families were nearly absent (below one-tenth of control-gene copy number) in 44 of 71 oncaeid gene–species combinations (62%), compared with 0 of 38 in co-sampled control copepods. Depletion was rarer in other families (13 of 71). (b) Some exons of putative oocyte mRNAs reached 5% of full copy number. About 50% is expected without loss, because one inferred female or her brood supplied an estimated half of her species’ DNA in each sample.

**Limitations.** Rather than excision, the depletion could reflect underreplication in polyploid cells, as in fly polytene DNA [16]. Among germ-cell genes, depletion was much less common outside the nine chosen families (13 of 71 gene–species combinations).

- **Data:** Tara Oceans plankton nets (D2); Plankton tow short reads
- **Inputs:** Reads from Tara Oceans (ERP003628), other tows, seawater filters, the three HiFi runs, and plankton RNA. Three samples, from two species, each provided RNA (ERP006156) and DNA from one extract, in runs ERR1712060 and ERR1726551 (*Oncaea venusta*-type, the source of the 90 exons), ERR1719356, ERR1726912, ERR1726691, ERR1726822, ERR1719284, and ERR1726549. Other runs examined were SRR35743186, ERR1700911, ERR4691754, ERR1726538, and ERR1726736.
- **Method:** Copy number was measured against control genes with a custom program. Each female’s share of the DNA was estimated from alleles private to her oocyte transcripts, and flanking alleles were compared at 150 pairs of alternative exons. Insert-bearing reads were counted at about 1,300 exonic sites, and exon skipping was compared between transcripts with oocyte-type and somatic-type spliced leaders. The tests of exon skipping and of insert enrichment in further samples were specified in advance, whereas the selection of the three samples was partly exploratory. The mitochondrial check was exploratory, and the other exon selection, which gave agreement in one of the remaining two samples of the second count, was post hoc.
- **Outputs:** Relative copy number by gene class and species, and the percentage of insert-bearing reads by sample class.

## Validation

_None._

## Follow-ups

*If oncaeid copepods excise exons and transposon-filled parts of introns from their somatic genomes…*

### Q1. Does excision switch on somatic genes that transposon-like inserts keep inactive in the germline?

DNA elimination in animals is often seen as a way to silence genes, but it could also activate them. The nematode *Ascaris suum* discards germline-expressed genes from its soma [17], whereas the bacterium *Bacillus subtilis* restores an interrupted gene by excising a prophage [18] during sporulation. Some oncaeid inserts likewise interrupt coding sequence, so the affected genes may work only after precise somatic excision. Finding conserved inserts in differentiation genes could show that transposons help stop germ cells from adopting somatic fates.

### Q2. Does a domesticated hAT transposase excise inserts by cutting at transposon ends?

Parasitic DNA may have given an animal both the enzyme and the signals for reshaping genes throughout its genome. The ciliate *Paramecium* needs a domesticated transposase to eliminate DNA [19], and in the yeast *Kluyveromyces lactis*, a domesticated hAT transposase cuts at probable remnants of transposon ends [20]. Some oncaeid inserts are hAT-type transposons, so cuts at their ends by a similar enzyme could remove them. An answer might show whether copepods and ciliates recruited different transposase families for the same task.

## Data sources

### D1. Pacific plankton HiFi runs

PacBio HiFi long reads of pooled Pacific plankton holding the *Oncaea*-like copepod

- [PRJEB107967](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB107967)
- [ERR16662438](https://www.ebi.ac.uk/ena/browser/view/ERR16662438)
- [ERR16662439](https://www.ebi.ac.uk/ena/browser/view/ERR16662439)
- [ERR16662440](https://www.ebi.ac.uk/ena/browser/view/ERR16662440)

### D2. Tara Oceans plankton nets

Short reads of plankton net tows examined for insert-bearing reads (the germ-cell gene count shown used other runs)

- [ERP003628](https://www.ncbi.nlm.nih.gov/sra/?term=ERP003628)
- [ERR1726736](https://www.ebi.ac.uk/ena/browser/view/ERR1726736)
- [ERR1726538](https://www.ebi.ac.uk/ena/browser/view/ERR1726538)
- [ERR1700911](https://www.ebi.ac.uk/ena/browser/view/ERR1700911)
- [ERR4691754](https://www.ebi.ac.uk/ena/browser/view/ERR4691754)

### D3. Seawater filter runs

Short reads of seawater filters, mostly of 100 mL, some inferred to hold single oncaeids

- [PRJNA385854](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA385854)
- [PRJNA385855](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA385855)
- [SRR5788071](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5788071)
- [SRR5788220](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5788220)
- [SRR6507280](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6507280)
- [SRR5788229](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5788229)
- [SRR5788467](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5788467)
- [SRR5720264](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5720264)
- [SRR5720244](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5720244)
- [SRR5720249](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5720249)
- [SRR5720259](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5720259)
- [SRR5788014](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5788014)
- [SRR5788168](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5788168)
- [SRR5788189](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5788189)
- [SRR31771739](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31771739)
- [SRR31771830](https://www.ncbi.nlm.nih.gov/sra/?term=SRR31771830)
- [SRR5788374](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5788374)
- [PRJNA1196485](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1196485)

### D4. Plankton short-read runs

37 of the 38 plankton short-read runs of other samples (32 BioSamples), used to test the join differences

- [ERR1726890](https://www.ebi.ac.uk/ena/browser/view/ERR1726890)
- [ERR1726687](https://www.ebi.ac.uk/ena/browser/view/ERR1726687)
- [ERR1726590](https://www.ebi.ac.uk/ena/browser/view/ERR1726590)
- [ERR1726902](https://www.ebi.ac.uk/ena/browser/view/ERR1726902)
- [ERR1726948](https://www.ebi.ac.uk/ena/browser/view/ERR1726948)
- [ERR1726587](https://www.ebi.ac.uk/ena/browser/view/ERR1726587)
- [ERR1726742](https://www.ebi.ac.uk/ena/browser/view/ERR1726742)
- [ERR1726788](https://www.ebi.ac.uk/ena/browser/view/ERR1726788)
- [ERR1726640](https://www.ebi.ac.uk/ena/browser/view/ERR1726640)
- [ERR1726856](https://www.ebi.ac.uk/ena/browser/view/ERR1726856)
- [ERR1726628](https://www.ebi.ac.uk/ena/browser/view/ERR1726628)
- [ERR1726726](https://www.ebi.ac.uk/ena/browser/view/ERR1726726)
- [ERR1726904](https://www.ebi.ac.uk/ena/browser/view/ERR1726904)
- [ERR1726918](https://www.ebi.ac.uk/ena/browser/view/ERR1726918)
- [ERR1726575](https://www.ebi.ac.uk/ena/browser/view/ERR1726575)
- [ERR1726924](https://www.ebi.ac.uk/ena/browser/view/ERR1726924)
- [ERR1726858](https://www.ebi.ac.uk/ena/browser/view/ERR1726858)
- [ERR1726967](https://www.ebi.ac.uk/ena/browser/view/ERR1726967)
- [ERR1726801](https://www.ebi.ac.uk/ena/browser/view/ERR1726801)
- [SRR8790589](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8790589)
- [ERR4691713](https://www.ebi.ac.uk/ena/browser/view/ERR4691713)
- [SRR15713232](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15713232)
- [SRR26502673](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26502673)
- [SRR24790323](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24790323)
- [SRR30000399](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30000399)
- [SRR30000411](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30000411)
- [ERR13954275](https://www.ebi.ac.uk/ena/browser/view/ERR13954275)
- [SRR29001125](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29001125)
- [SRR29001138](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29001138)
- [SRR29001141](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29001141)
- [SRR29001151](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29001151)
- [SRR36301334](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36301334)
- [ERR14888685](https://www.ebi.ac.uk/ena/browser/view/ERR14888685)
- [SRR28397304](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28397304)
- [SRR28397324](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28397324)
- [SRR28397376](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28397376)
- [SRR36700015](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36700015)

## References

1. Oren et al. 2019, Frontiers in Immunology. “Individual Sea Urchin Coelomocytes Undergo Somatic Immune Gene Diversification.” Single-cell genome amplification showed purple sea urchin coelomocytes carried somatically altered *SpTrf* immune gene repertoires via deletions, duplications and SNPs, unlike segmental vertebrate V(D)J recombination. [Link](https://doi.org/10.3389/fimmu.2019.01298)
2. Wang et al. 2017, Genome Research. “Comparative genome analysis of programmed DNA elimination in nematodes.” Germline and somatic genomes of *Ascaris*, *Parascaris* and *Toxocara* showed that repeats and 5–10% of genes were eliminated, and suggested sequence-independent chromosome breakage followed by telomere healing. [Link](https://doi.org/10.1101/gr.225730.117)
3. Zapater et al. 2026, Science Advances. “A transposase-derived gene required for human brain development.” In mice, *Pgbd5* was required for the developmental induction of postmitotic DNA breaks and for recurrent somatic genome rearrangements in the brain. [Link](https://doi.org/10.1126/sciadv.adv7530)
4. Beermann 1977, Chromosoma. “The diminution of heterochromatic chromosomal segments in *Cyclops* (Crustacea, Copepoda).” This study addressed the diminution of heterochromatic chromosomal segments in *Cyclops* copepods (Crustacea, Copepoda). [Link](https://doi.org/10.1007/bf00292858)
5. Beermann & Meyer 1980, Chromosoma. “Chromatin rings as products of chromatin diminution in *Cyclops*.” The study concerned chromatin rings arising as products of chromatin diminution in the copepod *Cyclops*. [Link](https://doi.org/10.1007/bf00286053)
6. Grishanin 2014, Comparative Cytogenetics. “Chromatin diminution in Copepoda (Crustacea): pattern, biological role and evolutionary aspects.” Reviewed copepod chromatin diminution, in which somatic cells lose 45–94% of DNA, largely repeats, excised as chromatin rings in *Cyclops*, interpreted as removal of mostly redundant DNA. [Link](https://doi.org/10.3897/compcytogen.v8i1.5913)
7. Sun et al. 2014, BMC Genomics. “Billions of basepairs of recently expanded, repetitive sequences are eliminated from the somatic genome during copepod development.” Shotgun sequencing of *Mesocyclops edax* germline and soma showed the about 12 Gb excised was mostly transposon or likely transposon-derived repeats, with hAT, MuDR, and L1 disproportionately eliminated. [Link](https://doi.org/10.1186/1471-2164-15-186)
8. Degtyarev et al. 2004, Genome Research. “The molecular structure of the DNA fragments eliminated during chromatin diminution in *Cyclops kolensis*.” Sequencing 32 kb of DNA eliminated from *Cyclops kolensis* somatic cells showed no open reading frames, but highly ordered families of short 10–30 bp repeats separated by spacers. [Link](https://doi.org/10.1101/gr.2794604)
9. McKinnon & Drouin 2013, Genome. “Chromatin diminution in the copepod *Mesocyclops edax*: elimination of both highly repetitive and nonhighly repetitive DNA.” DNA before and after diminution in *Mesocyclops edax* and DNA eliminated from *Cyclops kolensis* had similar shares of repeats, transposons, and coding sequences. [Link](https://doi.org/10.1139/gen-2012-0097)
10. Arnaiz et al. 2012, PLoS Genetics. “The *Paramecium* Germline Genome Provides a Niche for Intragenic Parasitic DNA: Evolutionary Dynamics of Internal Eliminated Sequences.” Germline sequencing of *Paramecium tetraurelia* cataloged about 45,000 intragenic and intergenic IESs, partly Tc1/mariner-derived, all precisely excised by the domesticated *piggyBac* transposase PiggyMac. [Link](https://doi.org/10.1371/journal.pgen.1002984)
11. Stefanov & Nowacki 2025, bioRxiv. “Germline-limited transposon remnants foster somatic genome diversification.” In *Paramecium tetraurelia*, somatic transcripts incorporated ultrashort germline transposon remnants with ORF-preserving size bias, suggesting germline-limited sequence retention diversifies the transcriptome. [Link](https://doi.org/10.1101/2025.11.02.686105)
12. Gozashti et al. 2022, Proceedings of the National Academy of Sciences. “Transposable elements drive intron gain in diverse eukaryotes.” A survey of 3,325 eukaryotic genomes found intron-generating transposable elements in 5.2%, mostly aquatic lineages ranging from copepods to basal protists, largely DNA-transposon-like. [Link](https://doi.org/10.1073/pnas.2209766119)
13. Langer et al. 2007, PLoS ONE. “Transposon Excision from an Atypical Site: A Mechanism of Evolution of Novel Transposable Elements.” Sequencing 17 independent *Ds* excision sites in *Arabidopsis* showed 11 identical footprints and 3 differing from that commonest footprint by a single base, attributed to hairpin-mediated end joining. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC1978519/)
14. Gilbert et al. 2015, Mobile DNA. “Precise repair of mPing excision sites is facilitated by target site duplication derived microhomology.” Yeast assays showed *mPing* excision sites were repaired precisely by NHEJ, apparently via microhomology from matching target site duplications; mismatched duplications reduced repair and produced footprints. [Link](https://doi.org/10.1186/s13100-015-0046-4)
15. Eide & Anderson 1988, Molecular and Cellular Biology. “Insertion and excision of *Caenorhabditis elegans* transposable element Tc1.” Tc1 excision from the *C. elegans* gene *unc-54* was usually imprecise and at least 1,000-fold more frequent in somatic than in germline cells. [Link](https://doi.org/10.1128/mcb.8.2.737)
16. Yarosh & Spradling 2014, Genes & Development. “Incomplete replication generates somatic DNA alterations within *Drosophila* polytene salivary gland cells.” Incomplete replication generated somatic DNA alterations within *Drosophila* polytene salivary gland cells. [Link](https://doi.org/10.1101/gad.245811.114)
17. Wang et al. 2012, Developmental Cell. “Silencing of Germline-Expressed Genes by DNA Elimination in Somatic Cells.” *Ascaris suum* eliminated at least 685 genes from its somatic cells, and these genes were preferentially expressed in the germline and early embryo. [Link](https://doi.org/10.1016/j.devcel.2012.09.020)
18. Abe et al. 2014, PLoS Genetics. “Developmentally-Regulated Excision of the SPβ Prophage Reconstitutes a Gene Required for Spore Envelope Maturation in Bacillus subtilis.” During sporulation in *Bacillus subtilis*, precise excision of the SPβ prophage reconstituted *spsM*, a gene needed to add polysaccharides to the spore envelope. [Link](https://doi.org/10.1371/journal.pgen.1004636)
19. Baudry et al. 2009, Genes & Development. “PiggyMac, a domesticated piggyBac transposase involved in programmed genome rearrangements in the ciliate Paramecium tetraurelia.” In *Paramecium tetraurelia*, the domesticated *piggyBac* transposase PiggyMac was required for programmed genome rearrangements, and silencing its gene abolished DNA cleavage. [Link](https://doi.org/10.1101/gad.547309)
20. Rajaei et al. 2014, Proceedings of the National Academy of Sciences. “Domesticated transposase Kat1 and its fossil imprints induce sexual differentiation in yeast.” In *Kluyveromyces lactis*, the domesticated hAT transposase Kat1 induced mating-type switching by cutting at sites that were most likely remnants of a lost transposon’s terminal inverted repeats. [Link](https://doi.org/10.1073/pnas.1406027111)

## Related conjectures

- [73. Several tarsonemid mites may restore reading frames by excising short transposon-like elements from somatic DNA](../../05-genome-rearrangement/073-possible-dna-excision-in-mites/conjecture.md)
- [60. Bdelloid rotifers may precisely excise hundreds of DNA segments from the genome in most of their cells](../../05-genome-rearrangement/060-rotifer-dna-in-two-forms/conjecture.md)
- [123. Pigeon lice may excise giant Crypton transposons from somatic DNA but retain them in sperm](../../05-genome-rearrangement/123-transposon-loss-in-pigeon-lice/conjecture.md)
- [52. Sharks and their relatives may delete CD3 genes in somatic cells by excising a piggyBac transposon](../../05-genome-rearrangement/052-transposon-excision-in-sharks/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Oncaeid copepods may excise transposon-filled intron segments and even exons from within genes in somatic cells (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/164

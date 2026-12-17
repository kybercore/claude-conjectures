---
id: 220
title: "The translated ORF cXnorep39 may be an extra retroviral gene retained by monkeys and possibly apes"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "animals-and-humans"
topics: ["Vertebrates", "Humans", "Mobile elements", "Horizontal transfer", "Gene evolution", "Eukaryotic viruses", "Mobile genetic elements", "Horizontal gene transfer", "Gene gain and loss", "Domesticated genes", "Microproteins", "Retroelements", "Mammals", "Genome evolution", "Virology", "Endogenous retroviruses", "Primates", "Apes and monkeys; rodents; endogenous retroviruses", "Animals", "Genes and RNA", "Evolution", "Proteins", "DNA reads", "Genomes"]
related: [25, 189, 74, 26]
version: 3
released_at: "2026-12-17T16:21:08Z"
source: "https://conjectures.claude.com/genome-gazing/220"
---

# 220. The translated ORF cXnorep39 may be an extra retroviral gene retained by monkeys and possibly apes

## Teaser

An 89-codon reading frame in an X-linked provirus remains open in 158 of 160 monkey and ape species and is translated by human ribosomes.

## Significance if true

Mammals have co-opted several retroviral genes, including the syncytins that help build the placenta. Nearly all known examples derive from *gag*, *pro*, *pol*, or *env*, the standard viral genes. cXnorep39 occupies a separate reading frame where *pol* meets *env*. If the conjecture is correct, it would be an extra viral gene retained by monkeys and possibly apes. Its transcript, now classed as noncoding, would encode a microprotein. Ancient infections could thus have left mammals with proteins that gene catalogs still miss.

## Summary

Most retroviral open reading frames (ORFs) in the human genome are short and presumed nonfunctional [1], although monkeys and apes have conserved some [2], including an extra ORF upstream of *gag* [3]. The 89-codon ORF cXnorep39, detected sporadically by ribosome profiling [4][5][6], has likewise been reported as intact and constrained in these primates [7]. Genome sequences now place it in an X-linked provirus, in a frame separate from those of *pol* and *env* (Fig. 1a), and reveal relatives in other endogenous retroviruses. Across 160 monkey and ape species not used to identify it, cXnorep39 has acquired a single fixed frame-breaking mutation, compared with 15.8 expected without selection. It has also accumulated nonsynonymous substitutions at only about half the neutral rate, and pooled ribosome footprints show that human cells translate the ORF (Fig. 1b, c). Thus, cXnorep39 may be an extra retroviral gene encoding a microprotein that monkeys, and possibly apes, have retained for about 40 million years.

![The standard retroviral gene env, which yields syncytin, is compared with the extra ORF cXnorep39, which lies where pol meets env and may yield a microprotein retained by monkeys and possibly apes, above bar charts that show fewer frame-breaking and amino acid changes than expected but normal silent changes, and ribosome footprints in frame about as often as on known small proteins.](figures/figure.svg)

**Fig. 1.** The open reading frame (ORF) cXnorep39 may be an extra retroviral gene retained for about 40 million years by monkeys and possibly apes. Dashes mark proposals or expectations. (a) Whereas placental syncytins derive from *env* of typical co-opted proviruses, cXnorep39 (89 codons, intact in 158 of 160 species) occupies a separate frame at the *pol*–*env* junction of an X-linked provirus (partial map). The ORF is translated, but its microprotein remains undetected. (b) In monkey and ape lineages not used to identify it, cXnorep39 has acquired 1 fixed frame-breaking mutation, compared with 15.8 expected without selection, and 45 amino acid-changing mutations, compared with 94.2. Silent mutations (control), which leave the protein unchanged, number 46, compared with 47.9. (c) In human cells, 64% of ribosome footprints on codons 3–40, which overlap no other cataloged ORF, are in frame (1,351 of 2,125). This share compares with a median of 62% for known small proteins, 51% for ORFs on long noncoding RNAs (control), and one-third expected by chance.

## Outcome

_None._

## Evidence

### E1. Whole-genome sequences show that cXnorep39 has remained open in nearly all monkeys and apes tested, acquiring far fewer frame-breaking mutations than chance predicts.

Comparison with annotated human proviruses [8] placed cXnorep39, previously classed as young and transposon-derived [9], in the X-linked provirus LTR46_Xq11.1. There, the 89-codon ORF lies at the *pol*–*env* junction (Fig. 1a), within an exon of the long noncoding RNA *LINC01278*. Without selection, the ORF should have accumulated premature stops, frameshifts, and other frame-breaking mutations at the rate predicted from neighboring DNA. Because the conservation of cXnorep39 was originally identified in 17 species, these mutations were counted only in other monkey and ape lineages, using contigs assembled from public sequencing reads. The ORF was open in 158 of the 160 species scored, and the two exceptions, *Colobus guereza* and *C. angolensis*, carry the same LINE-1 insertion (Fig. 2a). Thus, only one frame-breaking mutation had become fixed where 15.8 were expected (*P* = 2 × 10⁻⁶, or 0.008 allowing for overdispersion; Fig. 2b). By contrast, flanking windows of equal length had each acquired 5–29 such mutations (Fig. 2b). Selection may therefore have kept the frame open, at least in monkeys.

![A macaque and a gorilla stand over an unbroken cXnorep39 (158 species) and a Colobus monkey over a copy split by LINE-1 (2 species), beside three bars in which the ORF's single fixed frame break falls far short of the expected 15.8 and below every flanking window (5–29).](figures/ev-openness-chart.svg)

**Fig. 2.** The cXnorep39 reading frame has rarely broken, so selection may have kept it open, at least in monkeys. (a) The frame is open in 158 of 160 monkey and ape species not used to identify it. Two *Colobus* species share one LINE-1 insertion. (b) Bars count fixed frame-breaking mutations, such as premature stops and frameshifts, across the 160 species. Ten control windows of flanking DNA, each as long as cXnorep39, acquired a mean of 13.6 (range 5–29). Flanking mutation rates predict 15.8 fixed frame-breaking mutations in cXnorep39 without selection, whereas only one, the LINE-1 insertion, was seen.

**Limitations.** An open frame does not establish function, particularly in apes, where low divergence alone could explain it. Control ORFs open in the original 17 species averaged about 9 breaks, not the predicted 15.8, making cXnorep39’s single break only modestly significant.

- **Data:** Human reference genome (D2); Logan contigs (D1); NCBI primate assemblies (D3)
- **Inputs:** The human ORF was taken from the minus strand of GRCh38 (GCA_000001405.15, chrX:63,428,651-63,428,920), and gene annotations came from GENCODE v44. Logan v1.2 contigs covered a main set of 191 monkey and ape species and a second set of 150. The largest contributing study was PRJEB59576, and the *Colobus* runs included SRR17596212, SRR1687489, and SRR1687498. NCBI assemblies covered 187 species, among them *C. angolensis* (GCF_000951035.1), *Brachyteles arachnoides* (GCA_047496055.1, GCA_047496115.1, GCA_047496095.1, GCA_047496155.1) and *Ateles fusciceps* (GCA_036589455.2).
- **Method:** In the main contig set, the ORF was recovered from 181 species, of which 160 remained after removing the 17 used to identify it and four others examined previously. An IQ-TREE phylogeny was built from 2.98 kb of flanking DNA, and mutations were assigned to its branches by ancestral reconstruction. Expected counts came from flanking indel and substitution rates, and negative binomial overdispersion was estimated from the flanking windows. The preset cutoff allowed at most one loss. The ORF was also scored as open or broken in the second contig set and in the assemblies.
- **Outputs:** The analysis gave the status of the ORF in each species and the observed and expected numbers of premature stops, frameshifts, and lost start or stop codons. Frame-breaking mutations were also tallied for each flanking window.

### E2. Codon alignments of monkeys and apes show that cXnorep39 also has a deficit of amino acid changes, with dN/dS about half the neutral value.

Because cXnorep39 was originally chosen for its excess of synonymous substitutions in 17 species, it was retested in lineages that do not lead to those species. Its dN/dS in these lineages was 0.49–0.54 across three overlapping datasets (*P* = 0.002–0.039). In the set built from genome assemblies, the ORF had acquired only 45 nonsynonymous substitutions, compared with 94.2 expected without selection (Fig. 3a). By contrast, synonymous substitutions had accumulated normally (46 observed, 47.9 expected), which argues against a mutational cold spot and perhaps also against constraint at the RNA level. Flanking DNA did not share the deficit of nonsynonymous substitutions (Fig. 3b), and only 4 of 2,180 control ORFs from outside annotated exons had a deficit as strong as that of cXnorep39. In the genome assemblies, the deficit lay chiefly in codons 2–40, which do not overlap *env* (dN/dS 0.31, vs. 0.65 in the overlapping codons 41–89). In contigs from 198 species, the deficit recurred in codons 2–40 but was not detected in the last 20 codons of the ORF. When those 20 codons were excluded, the contigs showed constraint in both New World and Old World monkeys. The assemblies also showed constraint in New World monkeys (dN/dS 0.40, *P* = 0.0023). Selection in monkeys may thus preserve part of the amino acid sequence, a constraint that young human small ORFs generally lack [9].

![In bars for 187 species of monkeys and apes, silent changes in cXnorep39 nearly reach their expected number while amino acid changes reach about half of theirs, and its dN/dS stops halfway to the neutral line that flanking DNA almost touches.](figures/ev-codons-chart.svg)

**Fig. 3.** The open reading frame cXnorep39 has a deficit of amino acid changes in lineages not used to identify it. (a) In genome assemblies of 187 monkey and ape species, it acquired 45 nonsynonymous substitutions, against 94.2 expected from mutation rates without selection. Synonymous substitutions, the control, accumulated normally (46 seen, 47.9 expected). (b) The ratio of nonsynonymous to synonymous substitution rates (dN/dS) is 0.50 in cXnorep39, compared with 0.98 in the flanking DNA control (2 kb on each side) and a neutral value of 1. Apes had diverged too little to test separately.

**Limitations.** The deficit of amino acid changes could instead reflect constraint on the surrounding DNA or noncoding RNA. Correcting for how the ORF was selected, the whole-ORF deficit was not significant (*P* = 0.056).

- **Data:** Logan contigs (D1); 239-primate alignment (D4); NCBI primate assemblies (D3); GENCODE annotation; gnomAD human variants
- **Inputs:** The three overlapping datasets were NCBI assemblies of 187 monkey and ape species and two sets of Logan contigs (191 and 150 species). A further contig set covered 198 species and excluded *Colobus*. The published alignment of 239 primates [10] supplied 144 sequences (PRJEB67744). Control ORFs were 80–100 codons long and lay outside GENCODE exons, in unique DNA on the X chromosome.
- **Method:** In the assemblies, substitutions were counted by parsimony on a neutral tree and compared with the counts expected from context-dependent mutation rates. Estimates for each clade were exploratory, with one-sided *P* values. Codon models (two-ratio GY94, F3x4, with ancestral CpG sites masked) were fitted in PAML codeml and in a custom program. Values for the 150-species set are those obtained with free branch lengths. Preset dN/dS cutoffs for that set were 0.6 for the whole ORF and 0.5 for codons 2–40, each at *P* < 0.01, with *P* > 0.05 in these codons counting against protein-level constraint. The preset test against RNA or regional constraint used 163 species (human included) for the ORF and 90–189 for control windows, a dN/dS cutoff of 0.50 and, as its positive control, 100 single-exon genes. Exclusion of the last 20 codons and of a multi-copy control frame was exploratory.
- **Outputs:** Each ORF segment, clade, flank, and control ORF yielded observed and expected substitution counts, a dN/dS estimate, and a test statistic.

### E3. Ribosome profiling shows that cXnorep39 is also translated, with human ribosomes reading it in frame as far as its stop codon.

Footprints from 3,364 public human ribosome-profiling runs were counted on codons 3–40, where cXnorep39 does not overlap any other cataloged ORF. One-third of footprints would fall in frame by chance, but 64% did so (1,351 of 2,125; Fig. 1c). This share was similar to the median for known small proteins (62%) and higher than that for ORFs on other long noncoding RNAs (51%). It was still 61% in cells lysed without translation inhibitors, and it exceeded one-third in 60 of the 63 studies scored individually. Farther downstream, cXnorep39 overlaps a remnant of *env* that is read in a different frame. Footprints in the cXnorep39 frame persisted through this overlap at about 80 per codon but fell to 2 per codon after the ORF’s stop codon, whereas footprints in the *env* frame continued to that frame’s stop. The overlap may explain the low in-frame share reported for the whole ORF (46–50%), one reason that a catalog of translated ORFs omitted cXnorep39 from its primary set [5]. In the rhesus macaque, as in humans, most footprints on codons 3–40 were in frame (30 of 41, mainly from one study), so at least part of the ORF is also translated in a monkey.

**Limitations.** Translation alone does not establish function, because the unconstrained *env* remnant is translated about as much. In a smaller, overlapping dataset, the in-frame share was lower than predicted, just below 50% without the three most-covered positions.

- **Data:** Public ribosome-profiling runs (SRA); Human and rhesus reference genomes; IEDB; PeptideAtlas
- **Inputs:** Footprints came from 3,364 human runs (released through 2025, excluding those labeled HeLa) and from 21 rhesus macaque runs (ERP111066, ERP150947, SRP062129). The smaller set comprised 152 human libraries, 102 of them among the 3,364 runs, and stem-cell data included series SRP233222. The human reference was GRCh38 with GENCODE v46, and controls included known small proteins and ATG-initiated ORFs on other long noncoding RNAs. HLA-ligand and proteome data came from IEDB and PeptideAtlas.
- **Method:** Reads had to match exactly over at least 24 nucleotides, a length at which codons 3–40 are unique in GRCh38. Housekeeping coding regions were used to set P-site offsets for each run and read length and to select the lengths with clear periodicity. Footprints with the same start position and length were counted once per run. Studies were scored individually if they had at least ten footprints (63 of 429 studies). Footprints per codon on either side of the stop codon were corrected for the phase of each library.
- **Outputs:** Footprints were tallied by reading frame for each ORF segment, study and control.

### E4. Mammalian genomes reveal relatives of cXnorep39 in other endogenous retroviruses, some conserved by their hosts and some with signs of selection during viral replication.

A 25-amino-acid core of cXnorep39 is shared with a known ORF near the *pol*–*env* junction of HERV-H [11], one of several primate retroviruses with extra ORFs [3][12]. Searches with this core found related ORFs in endogenous retroviruses from at least eight orders of placental mammals. Hosts have conserved some of these relatives, including one in gophers and kangaroo rats, a possible homolog (*Gm33576*) in mouse-like rodents, and a second X-linked ORF in monkeys and apes. If such ORFs were coding in the viruses themselves, they should have been intact and under selection. Of the 20 retroviral families recovered, 15 had an intact consensus ORF (an ATG and at least 60 codons), compared with 2.3 expected by chance. Selection was assessed from the mutations that proviruses share, because these arose during viral replication. A screen found a deficit of nonsynonymous mutations in 9 of 33 viral lineages (about 0.3 expected). After these lineages were grouped and checked, four remained, in which such mutations had accumulated at about half the neutral rate or less. For cXnorep39 itself, dN/dS was estimated on the two branches of a viral phylogeny that separate it from copies lacking its start codon. There, the ratio was as low in the ORF (0.16) as in integrase (0.17). Thus, cXnorep39 may already have been coding in its virus.

**Limitations.** cXnorep39 may once have been the start of *env*, because some related viral copies join the two. It also narrowly failed to qualify as retained in a human LTR census that recovered 13 known host genes.

- **Data:** Mammal RefSeq assemblies (D5); Mouse gene Gm33576 (D6); NCBI primate assemblies (D3)
- **Inputs:** Mammalian assemblies came from NCBI RefSeq and included those of the marmoset (GCF_049354715.1), the Arctic ground squirrel (GCF_045843805.1), and the Sunda pangolin (GCF_040802235.1). Beavers, marmosets, Old World monkeys, and other mammals supplied the proviruses. The locus of mouse *Gm33576* (66 codons; ENSMUSG00000120192 in GRCm39) was examined in 19 mouse-like rodents, and the second X-linked ORF (also 66 codons) was examined in 178 monkey and ape species.
- **Method:** The core shared with HERV-H ORF2 [11] served as the query, and HERV-H itself was not counted as support. Lineages that passed the screen were grouped and checked, leaving two from beavers, one from marmosets, and one from Old World monkeys. Their distinct shared mutations were counted once, without a tree, and compared with neutral simulations. Branch dN/dS was estimated without CpG sites on phylogenies of 17 related loci and two outgroup families, based on *pol* and the sequence preceding the start codon. Rodent orthologs were located by their flanking DNA and aligned with MAFFT L-INS-i. The census applied a preset criterion for retained genes to 149,442 ORFs. The branch dN/dS estimate for cXnorep39 was exploratory.
- **Outputs:** Each related ORF was assigned a host order and a position in its provirus. Nonsynonymous and synonymous mutations were tallied for each viral lineage, and the status of each host copy was recorded by species.

## Validation

_None._

## Follow-ups

*If cXnorep39 is an extra retroviral gene retained by monkeys and possibly apes…*

### Q1. Does the cXnorep39 microprotein, like HIV-1 Vpu, remove a cell-surface protein such as a viral receptor?

Viruses often use extra genes to manipulate cells, so hosts that keep these genes may gain ready-made regulators. cXnorep39 starts before *env* and overlaps it in another frame, like HIV-1 *vpu*, whose product downregulates CD4 [13], that virus’s receptor. Removing a receptor may also serve hosts: a retroviral envelope protein preserved in hominids can deplete its receptor [14], a metabolite transporter, blocking that entry route. A similar target could explain why monkeys kept cXnorep39, whether for antiviral defense or metabolic control.

### Q2. Do the mRNAs of syncytins or other captured envelope genes also encode a viral microprotein?

Infections that gave mammals their placental syncytins may have supplied other useful genes on the same mRNAs. cXnorep39, with retroviral relatives in at least eight mammalian orders, starts just before *env*, and the similarly placed HIV-1 gene *vpu* shares the envelope mRNA [15]. Hosts could thus capture two genes whose products might interact, much as some human microproteins bind the main protein encoded on their mRNA [16]. A conserved reading frame upstream of a syncytin could reveal a regulator of placental cell fusion.

## Data sources

### D1. Logan contigs

Assembled contigs of public whole-genome sequencing runs of ape and monkey species

- [ERP144627](https://www.ncbi.nlm.nih.gov/sra/?term=ERP144627)
- [PRJEB59576](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB59576)
- [SRR17596212](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17596212)
- [SRR1687489](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1687489)
- [SRR1687498](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1687498)

### D2. Human reference genome

GRCh38 and GENCODE v44; ORF at chrX:63,428,651-63,428,920, minus strand, in *LINC01278*

- [GCA_000001405.15](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000001405.15/)

### D3. NCBI primate assemblies

Genome assemblies of ape and monkey species, including the broken *Colobus* and *Brachyteles* copies

- [GCF_000951035.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000951035.1/)
- [CM058096.1](https://www.ncbi.nlm.nih.gov/nuccore/CM058096.1)
- [GCA_047496055.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047496055.1/)
- [GCA_047496115.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047496115.1/)
- [GCA_047496095.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_047496095.1/)
- [GCA_036589455.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_036589455.2/)

### D4. 239-primate alignment

Alignment of 239 primate genomes, source of further primate sequences of the ORF

- [PRJEB67744](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB67744)

### D5. Mammal RefSeq assemblies

Genomes with retroviruses carrying family members: marmoset, Arctic ground squirrel, Sunda pangolin

- [GCF_049354715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_049354715.1/)
- [GCF_045843805.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_045843805.1/)
- [GCF_040802235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040802235.1/)

### D6. Mouse gene Gm33576

Rodent family member on mouse chromosome 6, GRCm39, Ensembl

- [ENSMUSG00000120192](https://www.ensembl.org/id/ENSMUSG00000120192)

### D7. Genomes and sequencing runs behind the counts

| Data | Species | Accessions |
|---|---|---|
| Human reference genome location of the ORF, in LINC01278 |  | GRCh38 GCF_000001405.40 chrX:63,428,651-63,428,920, minus, LINC01278 (ENSG00000235437), exon of ENST00000609143 and six others, GENCODE v44 |
| Public primate sequencing runs, one per species, 150 species | Allenopithecus nigroviridis | SRR12437617 |
| Public primate sequencing runs, one per species, 150 species | Allochrocebus lhoesti | ERR10941641 |
| Public primate sequencing runs, one per species, 150 species | Allochrocebus solatus | ERR10941655 |
| Public primate sequencing runs, one per species, 150 species | Alouatta belzebul | ERR10943666 (sequence did not match the listed species) |
| Public primate sequencing runs, one per species, 150 species | Alouatta caraya | ERR10941973 |
| Public primate sequencing runs, one per species, 150 species | Alouatta juara | ERR10973114 |
| Public primate sequencing runs, one per species, 150 species | Alouatta macconnelli | ERR10973069 |
| Public primate sequencing runs, one per species, 150 species | Alouatta palliata | SRR9987985 |
| Public primate sequencing runs, one per species, 150 species | Alouatta seniculus | ERR10973186 |
| Public primate sequencing runs, one per species, 150 species | Aotus azarai | ERR11476739 |
| Public primate sequencing runs, one per species, 150 species | Aotus griseimembra | ERR11476862 |
| Public primate sequencing runs, one per species, 150 species | Aotus nancymaae | SRR21642072 |
| Public primate sequencing runs, one per species, 150 species | Aotus vociferans | ERR11476854 |
| Public primate sequencing runs, one per species, 150 species | Ateles belzebuth | SRR30488872 |
| Public primate sequencing runs, one per species, 150 species | Ateles chamek | ERR10973194 |
| Public primate sequencing runs, one per species, 150 species | Ateles geoffroyi | ERR10942703 |
| Public primate sequencing runs, one per species, 150 species | Ateles marginatus | ERR10942001 |
| Public primate sequencing runs, one per species, 150 species | Ateles paniscus | ERR10941988 |
| Public primate sequencing runs, one per species, 150 species | Brachyteles hypoxanthus | SRR32914361 |
| Public primate sequencing runs, one per species, 150 species | Cacajao ayresi | ERR10941586 |
| Public primate sequencing runs, one per species, 150 species | Cacajao calvus | ERR13908647 |
| Public primate sequencing runs, one per species, 150 species | Cacajao hosomi | ERR13908643 |
| Public primate sequencing runs, one per species, 150 species | Cacajao melanocephalus | ERR13908690 |
| Public primate sequencing runs, one per species, 150 species | Cacajao rubicundus | ERR13908655 |
| Public primate sequencing runs, one per species, 150 species | Callimico goeldii | SRR16086831 |
| Public primate sequencing runs, one per species, 150 species | Callithrix geoffroyi | SRR1746972 |
| Public primate sequencing runs, one per species, 150 species | Callithrix jacchus | SRR28083356 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Callithrix kuhlii | SRR1746975 |
| Public primate sequencing runs, one per species, 150 species | Cebuella pygmaea | SRR11097168 |
| Public primate sequencing runs, one per species, 150 species | Cebus albifrons | SRR11428433 |
| Public primate sequencing runs, one per species, 150 species | Cebus imitator | SRR13516706 |
| Public primate sequencing runs, one per species, 150 species | Cebus olivaceus | ERR10941472 |
| Public primate sequencing runs, one per species, 150 species | Cebus unicolor | ERR10943694 |
| Public primate sequencing runs, one per species, 150 species | Cercocebus atys | SRR1525091 |
| Public primate sequencing runs, one per species, 150 species | Cercocebus chrysogaster | ERR10941937 |
| Public primate sequencing runs, one per species, 150 species | Cercocebus torquatus | ERR10943395 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus ascanius | ERR10972990 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus campbelli | ERR15183665 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus cephus | ERR10942153 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus denti | ERR12747807 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus diana | ERR10941869 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus hamlyni | ERR12747806 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus lomamiensis | ERR15467305 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus mitis | SRR11411767 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus mona | SRR11411771 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus neglectus | SRR11428539 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus nictitans | SRR26062144 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus petaurista | ERR15168079 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus pogonias | ERR10942127 |
| Public primate sequencing runs, one per species, 150 species | Cercopithecus wolfi | ERR12747808 |
| Public primate sequencing runs, one per species, 150 species | Cheracebus lucifer | ERR10972327 |
| Public primate sequencing runs, one per species, 150 species | Cheracebus lugens | ERR10972371 |
| Public primate sequencing runs, one per species, 150 species | Cheracebus regulus | ERR10972375 |
| Public primate sequencing runs, one per species, 150 species | Cheracebus torquatus | ERR10943602 |
| Public primate sequencing runs, one per species, 150 species | Chiropotes albinasus | ERR10942479 |
| Public primate sequencing runs, one per species, 150 species | Chiropotes chiropotes | ERR10972415 |
| Public primate sequencing runs, one per species, 150 species | Chiropotes sagulatus | ERR10972425 |
| Public primate sequencing runs, one per species, 150 species | Chlorocebus aethiops | SRR556172 |
| Public primate sequencing runs, one per species, 150 species | Chlorocebus djamdjamensis | SRR31137919 |
| Public primate sequencing runs, one per species, 150 species | Chlorocebus dryas | ERR3274951 |
| Public primate sequencing runs, one per species, 150 species | Chlorocebus pygerythrus | SRR26062195 |
| Public primate sequencing runs, one per species, 150 species | Chlorocebus sabaeus | ERR15158623 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Chlorocebus tantalus | SRR6154555 |
| Public primate sequencing runs, one per species, 150 species | Colobus angolensis | SRR1687489 |
| Public primate sequencing runs, one per species, 150 species | Colobus guereza | ERR3865620 |
| Public primate sequencing runs, one per species, 150 species | Colobus polykomos | ERR10941841 |
| Public primate sequencing runs, one per species, 150 species | Erythrocebus patas | SRR17596211 |
| Public primate sequencing runs, one per species, 150 species | Gorilla beringei | ERR668428 |
| Public primate sequencing runs, one per species, 150 species | Gorilla gorilla | ERR11028282 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Hoolock hoolock | ERR11494043 |
| Public primate sequencing runs, one per species, 150 species | Hoolock leuconedys | SRR30454108 |
| Public primate sequencing runs, one per species, 150 species | Hylobates agilis | SRR16086818 |
| Public primate sequencing runs, one per species, 150 species | Hylobates lar | SRR17072467 |
| Public primate sequencing runs, one per species, 150 species | Hylobates muelleri | ERR10941792 |
| Public primate sequencing runs, one per species, 150 species | Hylobates pileatus | SRR17596210 |
| Public primate sequencing runs, one per species, 150 species | Leontocebus fuscicollis | ERR10972536 |
| Public primate sequencing runs, one per species, 150 species | Leontopithecus chrysomelas | SRR22515597 |
| Public primate sequencing runs, one per species, 150 species | Leontopithecus rosalia | SRR16086808 |
| Public primate sequencing runs, one per species, 150 species | Lophocebus aterrimus | SRR17126379 |
| Public primate sequencing runs, one per species, 150 species | Macaca cyclopis | DRR219373 |
| Public primate sequencing runs, one per species, 150 species | Macaca fascicularis | DRR413219 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Macaca fuscata | DRR461568 |
| Public primate sequencing runs, one per species, 150 species | Macaca mulatta | DRR788563 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Mandrillus leucophaeus | SRR17072883 |
| Public primate sequencing runs, one per species, 150 species | Mandrillus sphinx | SRR6812656 |
| Public primate sequencing runs, one per species, 150 species | Mico argentatus | ERR10942298 |
| Public primate sequencing runs, one per species, 150 species | Mico humeralifer | ERR10943579 |
| Public primate sequencing runs, one per species, 150 species | Nasalis larvatus | SRR17783110 |
| Public primate sequencing runs, one per species, 150 species | Nomascus annamensis | ERR10942641 |
| Public primate sequencing runs, one per species, 150 species | Nomascus concolor | ERR10941701 |
| Public primate sequencing runs, one per species, 150 species | Nomascus gabriellae | SRR27601657 |
| Public primate sequencing runs, one per species, 150 species | Nomascus leucogenys | SRR27601649 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Nomascus siki | SRR35635790 |
| Public primate sequencing runs, one per species, 150 species | Pan paniscus | SRR13998205 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Pan troglodytes | ERR4008057 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Papio anubis | SRR11999473 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Papio cynocephalus | SRR2565914 |
| Public primate sequencing runs, one per species, 150 species | Papio hamadryas | ERR11476843 |
| Public primate sequencing runs, one per species, 150 species | Papio kindae | ERR11476818 |
| Public primate sequencing runs, one per species, 150 species | Papio papio | ERR14376439 |
| Public primate sequencing runs, one per species, 150 species | Papio ursinus | ERR9560674 |
| Public primate sequencing runs, one per species, 150 species | Piliocolobus kirkii | ERR10941769 (stands in for the discovery species *Piliocolobus tephrosceles*) |
| Public primate sequencing runs, one per species, 150 species | Pithecia hirsuta | ERR10942491 |
| Public primate sequencing runs, one per species, 150 species | Pithecia mittermeieri | ERR10942077 |
| Public primate sequencing runs, one per species, 150 species | Pithecia pissinatti | ERR10942499 |
| Public primate sequencing runs, one per species, 150 species | Pithecia pithecia | SRR17072423 |
| Public primate sequencing runs, one per species, 150 species | Plecturocebus brunneus | ERR10943523 |
| Public primate sequencing runs, one per species, 150 species | Plecturocebus caligatus | ERR10943532 |
| Public primate sequencing runs, one per species, 150 species | Plecturocebus cupreus | SRR27712576 |
| Public primate sequencing runs, one per species, 150 species | Plecturocebus donacophilus | SRR11428426 |
| Public primate sequencing runs, one per species, 150 species | Plecturocebus hoffmannsi | ERR10943559 |
| Public primate sequencing runs, one per species, 150 species | Plecturocebus moloch | ERR10972512 |
| Public primate sequencing runs, one per species, 150 species | Pongo abelii | SRR21642082 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Pongo pygmaeus | ERR1407286 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Presbytis comata | ERR10941817 |
| Public primate sequencing runs, one per species, 150 species | Pygathrix cinerea | ERR10942241 |
| Public primate sequencing runs, one per species, 150 species | Pygathrix nemaeus | SRR13169624 |
| Public primate sequencing runs, one per species, 150 species | Pygathrix nigripes | SRR17881963 |
| Public primate sequencing runs, one per species, 150 species | Rhinopithecus bieti | SRR15112262 |
| Public primate sequencing runs, one per species, 150 species | Rhinopithecus roxellana | SRR2017666 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Rhinopithecus strykeri | SRR13169622 |
| Public primate sequencing runs, one per species, 150 species | Saguinus bicolor | ERR10942033 |
| Public primate sequencing runs, one per species, 150 species | Saguinus geoffroyi | ERR10942693 |
| Public primate sequencing runs, one per species, 150 species | Saguinus inustus | ERR10941489 |
| Public primate sequencing runs, one per species, 150 species | Saguinus labiatus | ERR10972540 |
| Public primate sequencing runs, one per species, 150 species | Saguinus midas | SRR17126601 |
| Public primate sequencing runs, one per species, 150 species | Saguinus oedipus | ERR11004647 |
| Public primate sequencing runs, one per species, 150 species | Saimiri boliviensis | SRR32766829 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Saimiri cassiquiarensis | ERR10972593 |
| Public primate sequencing runs, one per species, 150 species | Saimiri oerstedii | ERR10942701 |
| Public primate sequencing runs, one per species, 150 species | Saimiri sciureus | ERR10972675 |
| Public primate sequencing runs, one per species, 150 species | Sapajus apella | ERR10972788 |
| Public primate sequencing runs, one per species, 150 species | Semnopithecus entellus | SRR11434614 |
| Public primate sequencing runs, one per species, 150 species | Semnopithecus hypoleucos | ERR11493938 |
| Public primate sequencing runs, one per species, 150 species | Semnopithecus priam | ERR10942193 |
| Public primate sequencing runs, one per species, 150 species | Semnopithecus schistaceus | ERR11493987 |
| Public primate sequencing runs, one per species, 150 species | Semnopithecus vetulus | ERR12175383 |
| Public primate sequencing runs, one per species, 150 species | Symphalangus syndactylus | SRR20245435 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Theropithecus gelada | ERR12892802 (discovery species) |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus auratus | SRR10028097 |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus francoisi | SRR7778911 |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus geei | ERR11493999 |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus germaini | SRR7778913 |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus hatinhensis | SRR7778900 |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus johnii | ERR10941912 |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus laotum | SRR10028098 |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus obscurus | SRR10028096 |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus phayrei | SRR7820385 |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus pileatus | ERR11494029 |
| Public primate sequencing runs, one per species, 150 species | Trachypithecus poliocephalus | SRR7778914 |
| Genome assemblies for human and 17 discovery species |  | GCF_000001405.40, GCF_049354715.1, GCF_047675955.1, GCF_029281585.2, GCF_037993035.2, GCF_049350105.2, GCF_024542745.1, GCF_006542625.1, GCF_008728515.1, GCF_002776525.5, GCF_028885655.2, GCF_028885625.2, GCF_007565055.1, GCF_048565385.1, GCF_028878055.3, GCF_003255815.1, GCF_029289425.2, GCF_028858775.2 |
| Whole-genome alignment and sequencing data for 144 more primate genomes |  | Kuderna alignment, UCSC hg38 447-way, as songlab/hg38_cactus447way, 10.1038/s41586-023-06798-8, PRJEB67744 |
| Published human studies: ribosome-associated and evolutionarily constrained |  | Mudge 2022 (GENCODE Ribo-seq ORF catalog, cXnorep39), from Martinez 2020 10.1038/s41589-019-0425-0, Deutsch 2026 10.1038/s41586-026-10459-x, Yang 2024 10.1038/s41467-024-46240-9, Li 2026 10.1016/j.mcpro.2026.101584 (liver reads), Chothani 2026 10.1093/nar/gkag234 (later catalog) |
| Published exceptions: pre-gagV1 and mouse mammary tumor virus sag |  | Boso 2021 10.1093/molbev/msab245, Lam 2025 10.1128/jvi.00079-25 |
| Second human member and 177 of 178 monkey and ape genomes |  | GRCh38 chrX:47,287,565-47,287,762, minus |
| Second human member and 177 of 178 monkey and ape genomes | Homo sapiens | GCF_000001405.40 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca mulatta | GCF_049350105.2 |
| Second human member and 177 of 178 monkey and ape genomes | Callithrix jacchus | GCF_049354715.1 |
| Second human member and 177 of 178 monkey and ape genomes | Pan troglodytes | GCF_028858775.2 |
| Second human member and 177 of 178 monkey and ape genomes | Colobus angolensis | GCF_000951035.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saimiri boliviensis | GCF_048565385.1 |
| Second human member and 177 of 178 monkey and ape genomes | Chlorocebus sabaeus | GCF_047675955.1 |
| Second human member and 177 of 178 monkey and ape genomes | Pan paniscus | GCF_029289425.2 |
| Second human member and 177 of 178 monkey and ape genomes | Pongo abelii | GCF_028885655.2 |
| Second human member and 177 of 178 monkey and ape genomes | Symphalangus syndactylus | GCF_028878055.3 |
| Second human member and 177 of 178 monkey and ape genomes | Papio anubis | GCF_008728515.1 |
| Second human member and 177 of 178 monkey and ape genomes | Rhinopithecus roxellana | GCF_007565055.1 |
| Second human member and 177 of 178 monkey and ape genomes | Nomascus leucogenys | GCF_006542625.1 |
| Second human member and 177 of 178 monkey and ape genomes | Theropithecus gelada | GCF_003255815.1 |
| Second human member and 177 of 178 monkey and ape genomes | Piliocolobus tephrosceles | GCF_002776525.5 |
| Second human member and 177 of 178 monkey and ape genomes | Nasalis larvatus | GCA_047834645.1 |
| Second human member and 177 of 178 monkey and ape genomes | Hoolock leuconedys | GCA_047372625.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus cupreus | GCA_040437455.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saguinus oedipus | GCA_031835075.1 |
| Second human member, left out of the 178 genomes | Colobus guereza | GCA_030247045.1 |
| Second human member and 177 of 178 monkey and ape genomes | Gorilla gorilla | GCA_028885495.2 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus mitis | GCA_028627265.1 |
| Second human member and 177 of 178 monkey and ape genomes | Pithecia pithecia | GCA_028551515.1 |
| Second human member and 177 of 178 monkey and ape genomes | Miopithecus talapoin | GCA_028551445.1 |
| Second human member, left out of the 178 genomes | Hylobates pileatus | GCA_021498465.1 |
| Second human member and 177 of 178 monkey and ape genomes | Leontocebus fuscicollis | GCA_963575285.1 |
| Second human member and 177 of 178 monkey and ape genomes | Allochrocebus solatus | GCA_963575195.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cebuella pygmaea | GCA_963575105.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus vetulus | GCA_963574985.1 |
| Second human member and 177 of 178 monkey and ape genomes | Sapajus apella | GCA_963574755.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cheracebus torquatus | GCA_963574645.1 |
| Second human member and 177 of 178 monkey and ape genomes | Mico humeralifer | GCA_963574605.1 |
| Second human member and 177 of 178 monkey and ape genomes | Allenopithecus nigroviridis | GCA_963574245.1 |
| Second human member and 177 of 178 monkey and ape genomes | Lagothrix lagotricha | GCA_963574225.1 |
| Second human member and 177 of 178 monkey and ape genomes | Chiropotes sagulatus | GCA_963574175.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercocebus torquatus | GCA_963574135.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cacajao calvus | GCA_963573955.1 |
| Second human member and 177 of 178 monkey and ape genomes | Callimico goeldii | GCA_963573925.1 |
| Second human member and 177 of 178 monkey and ape genomes | Lophocebus aterrimus | GCA_023783235.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca nemestrina | GCF_043159975.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca fascicularis | GCF_037993035.2 |
| Second human member and 177 of 178 monkey and ape genomes | Pongo pygmaeus | GCF_028885625.2 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca thibetana | GCF_024542745.1 |
| Second human member and 177 of 178 monkey and ape genomes | Callithrix penicillata | GCA_046862485.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca cyclopis | GCA_026956025.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saguinus midas | GCA_021498475.1 |
| Second human member and 177 of 178 monkey and ape genomes | Mandrillus leucophaeus | GCF_000951045.1 |
| Second human member and 177 of 178 monkey and ape genomes | Rhinopithecus bieti | GCF_001698545.2 |
| Second human member and 177 of 178 monkey and ape genomes | Papio papio | GCA_965153135.1 |
| Second human member and 177 of 178 monkey and ape genomes | Pithecia pissinatti | GCA_963575305.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus miltoni | GCA_963575275.1 |
| Second human member and 177 of 178 monkey and ape genomes | Leontocebus nigricollis | GCA_963575265.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus caligatus | GCA_963575255.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus cephus | GCA_963575225.1 |
| Second human member and 177 of 178 monkey and ape genomes | Alouatta discolor | GCA_963575205.1 |
| Second human member and 177 of 178 monkey and ape genomes | Gorilla beringei | GCA_963575185.1 |
| Second human member and 177 of 178 monkey and ape genomes | Chlorocebus pygerythrus | GCA_963575115.1 |
| Second human member and 177 of 178 monkey and ape genomes | Alouatta belzebul | GCA_963575095.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus petaurista | GCA_963575065.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus pogonias | GCA_963575055.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus nictitans | GCA_963575045.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cebuella niveiventris | GCA_963575025.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saguinus labiatus | GCA_963575005.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saguinus imperator | GCA_963574955.1 |
| Second human member and 177 of 178 monkey and ape genomes | Allochrocebus preussi | GCA_963574925.1 |
| Second human member and 177 of 178 monkey and ape genomes | Pithecia chrysocephala | GCA_963574905.1 |
| Second human member and 177 of 178 monkey and ape genomes | Nomascus concolor | GCA_963574845.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus hamlyni | GCA_963574815.1 |
| Second human member and 177 of 178 monkey and ape genomes | Piliocolobus kirkii | GCA_963574805.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus francoisi | GCA_963574775.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus diana | GCA_963574765.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saguinus inustus | GCA_963574735.1 |
| Second human member and 177 of 178 monkey and ape genomes | Colobus polykomos | GCA_963574725.1 |
| Second human member and 177 of 178 monkey and ape genomes | Papio cynocephalus | GCA_963574715.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus neglectus | GCA_963574685.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cheracebus regulus | GCA_963574635.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus campbelli | GCA_963574615.1 |
| Second human member and 177 of 178 monkey and ape genomes | Nomascus gabriellae | GCA_963574555.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cheracebus lugens | GCA_963574535.1 |
| Second human member and 177 of 178 monkey and ape genomes | Nomascus annamensis | GCA_963574525.1 |
| Second human member and 177 of 178 monkey and ape genomes | Papio ursinus | GCA_963574515.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saguinus bicolor | GCA_963574455.1 |
| Second human member and 177 of 178 monkey and ape genomes | Leontopithecus chrysomelas | GCA_963574395.1 |
| Second human member and 177 of 178 monkey and ape genomes | Alouatta juara | GCA_963574365.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saguinus mystax | GCA_963574345.1 |
| Second human member and 177 of 178 monkey and ape genomes | Hylobates klossii | GCA_963574335.1 |
| Second human member and 177 of 178 monkey and ape genomes | Allochrocebus lhoesti | GCA_963574325.1 |
| Second human member and 177 of 178 monkey and ape genomes | Semnopithecus priam | GCA_963574295.1 |
| Second human member and 177 of 178 monkey and ape genomes | Piliocolobus badius | GCA_963574265.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cebus unicolor | GCA_963574255.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saguinus geoffroyi | GCA_963574215.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saimiri oerstedii | GCA_963574195.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus johnii | GCA_963574185.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus auratus | GCA_963574155.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus phayrei | GCA_963574125.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus ascanius | GCA_963574115.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus moloch | GCA_963574105.1 |
| Second human member and 177 of 178 monkey and ape genomes | Hylobates agilis | GCA_963574095.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus obscurus | GCA_963574075.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus cristatus | GCA_963574045.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saimiri ustus | GCA_963574015.1 |
| Second human member and 177 of 178 monkey and ape genomes | Alouatta palliata | GCA_963573975.1 |
| Second human member and 177 of 178 monkey and ape genomes | Alouatta macconnelli | GCA_963573945.1 |
| Second human member and 177 of 178 monkey and ape genomes | Semnopithecus entellus | GCA_963573915.1 |
| Second human member and 177 of 178 monkey and ape genomes | Presbytis comata | GCA_963573905.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus brunneus | GCA_963573885.1 |
| Second human member and 177 of 178 monkey and ape genomes | Mico argentatus | GCA_963573845.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca leonina | GCA_963573825.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus pileatus | GCA_963573805.1 |
| Second human member and 177 of 178 monkey and ape genomes | Aotus vociferans | GCA_963573775.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cheracebus lucifer | GCA_963573755.1 |
| Second human member and 177 of 178 monkey and ape genomes | Hylobates muelleri | GCA_963573745.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca radiata | GCA_963573735.1 |
| Second human member and 177 of 178 monkey and ape genomes | Nomascus siki | GCA_963573715.1 |
| Second human member and 177 of 178 monkey and ape genomes | Semnopithecus hypoleucos | GCA_963573665.1 |
| Second human member and 177 of 178 monkey and ape genomes | Pithecia hirsuta | GCA_963573645.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca fuscata | GCA_963573635.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca tonkeana | GCA_963573625.1 |
| Second human member and 177 of 178 monkey and ape genomes | Ateles belzebuth | GCA_963573605.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus roloway | GCA_963573595.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus laotum | GCA_963573585.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca arctoides | GCA_963573575.1 |
| Second human member and 177 of 178 monkey and ape genomes | Ateles marginatus | GCA_963573555.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus geei | GCA_963573545.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saimiri macrodon | GCA_963573505.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus poliocephalus | GCA_963573475.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus germaini | GCA_963573455.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cacajao ayresi | GCA_963573425.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus cinerascens | GCA_963573415.1 |
| Second human member and 177 of 178 monkey and ape genomes | Papio kindae | GCA_963573405.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saimiri cassiquiarensis | GCA_963573395.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercocebus lunulatus | GCA_963573365.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus hatinhensis | GCA_963573355.1 |
| Second human member and 177 of 178 monkey and ape genomes | Saimiri sciureus | GCA_963573345.1 |
| Second human member and 177 of 178 monkey and ape genomes | Trachypithecus shortridgei | GCA_054345695.1 |
| Second human member and 177 of 178 monkey and ape genomes | Presbytis potenziani | GCA_047496705.1 |
| Second human member and 177 of 178 monkey and ape genomes | Brachyteles arachnoides | GCA_047496155.1 |
| Second human member and 177 of 178 monkey and ape genomes | Ateles fusciceps | GCA_036589455.2 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus albogularis | GCA_023783535.1 |
| Second human member and 177 of 178 monkey and ape genomes | Mandrillus sphinx | GCA_023783085.1 |
| Second human member and 177 of 178 monkey and ape genomes | Papio hamadryas | GCA_023781915.1 |
| Second human member and 177 of 178 monkey and ape genomes | Rhinopithecus strykeri | GCA_023764705.1 |
| Second human member and 177 of 178 monkey and ape genomes | Hylobates moloch | GCA_009828535.3 |
| Second human member and 177 of 178 monkey and ape genomes | Pygathrix nemaeus | GCA_004024825.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cebus imitator | GCA_001604975.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercocebus atys | GCA_000955945.1 |
| Second human member and 177 of 178 monkey and ape genomes | Aotus nancymaae | GCA_000952055.2 |
| Second human member and 177 of 178 monkey and ape genomes | Presbytis melalophos | GCA_963575215.1 |
| Second human member and 177 of 178 monkey and ape genomes | Ateles chamek | GCA_963574935.1 |
| Second human member and 177 of 178 monkey and ape genomes | Aotus trivirgatus | GCA_963574785.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cebus olivaceus | GCA_963574745.1 |
| Second human member and 177 of 178 monkey and ape genomes | Semnopithecus schistaceus | GCA_963574385.1 |
| Second human member and 177 of 178 monkey and ape genomes | Brachyteles hypoxanthus | GCA_049997475.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus hoffmannsi | GCA_963575245.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus dubius | GCA_963575235.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca maura | GCA_963574855.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus bernhardi | GCA_963574705.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus grovesi | GCA_963574625.1 |
| Second human member and 177 of 178 monkey and ape genomes | Mico humilis | GCA_963574545.1 |
| Second human member and 177 of 178 monkey and ape genomes | Aotus griseimembra | GCA_963574505.1 |
| Second human member and 177 of 178 monkey and ape genomes | Piliocolobus gordonorum | GCA_963574285.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca siberu | GCA_963574275.1 |
| Second human member and 177 of 178 monkey and ape genomes | Pygathrix cinerea | GCA_963574085.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercocebus chrysogaster | GCA_963574065.1 |
| Second human member and 177 of 178 monkey and ape genomes | Pithecia vanzolinii | GCA_963574005.1 |
| Second human member and 177 of 178 monkey and ape genomes | Chiropotes israelita | GCA_963573965.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cacajao hosomi | GCA_963573795.1 |
| Second human member and 177 of 178 monkey and ape genomes | Pithecia albicans | GCA_963573695.1 |
| Second human member and 177 of 178 monkey and ape genomes | Aotus azarai | GCA_963573465.1 |
| Second human member and 177 of 178 monkey and ape genomes | Miopithecus ogouensis | GCA_963573445.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cacajao melanocephalus | GCA_963573385.1 |
| Second human member and 177 of 178 monkey and ape genomes | Macaca nigra | GCA_928851695.1 |
| Second human member and 177 of 178 monkey and ape genomes | Ateles hybridus | GCA_916098195.1 |
| Second human member and 177 of 178 monkey and ape genomes | Cercopithecus mona | GCA_014849445.1 |
| Second human member and 177 of 178 monkey and ape genomes | Plecturocebus donacophilus | GCA_004027715.1 |
| Second human member and 177 of 178 monkey and ape genomes | Callithrix geoffroyi | CAUYPX010170749.1 |
| Second human member and 177 of 178 monkey and ape genomes | Callithrix kuhlii | CAUYPT010153075.1 |
| Second human member and 177 of 178 monkey and ape genomes | Alouatta caraya | CAUYUD010072290.1 |
| Second human member and 177 of 178 monkey and ape genomes | Alouatta seniculus | CAUYPB010142138.1 |
| Second human member and 177 of 178 monkey and ape genomes | Ateles paniscus | CAUYLY010029062.1 |
| Mouse reference genome location of the rodent member |  | GRCm39 chr6:3,807,182-3,807,382, plus |
| Human reference genome: census of 149,442 ORFs on 28,923 LTR elements |  | GRCh38 GCF_000001405.40 |

## References

1. Villesen et al. 2004, Retrovirology. “Identification of endogenous retroviral reading frames in the human genome.” A genome-wide survey annotated about 38000 retroviral ORFs in 7836 human HERV regions; most were short and presumed nonfunctional, with only 42 regions retaining near-full-length ORFs. [Link](https://doi.org/10.1186/1742-4690-1-32)
2. Matsuzawa et al. 2021, International Journal of Molecular Sciences. “HERV-Derived Ervpb1 Is Conserved in Simiiformes, Exhibiting Expression in Hematopoietic Cell Lineages Including Macrophages.” Env-derived *ERVPb1* retained an intact ORF across Simiiformes but not tarsier or lemur, was translated in iPSC-derived hematopoietic cells including macrophages, and rose with LPS. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8123466/)
3. Boso et al. 2021, Molecular Biology and Evolution. “The Oldest Co-opted gag Gene of a Human Endogenous Retrovirus Shows Placenta-Specific Expression and Is Upregulated in Diffuse Large B-Cell Lymphomas.” Identified pre-gagV1, an open reading frame in an HERV gag leader encoding a novel protein, conserved across simian primates and expressed only in placenta. [Link](https://doi.org/10.1093/molbev/msab245)
4. Mudge et al. 2022, Nature Biotechnology. “Standardized annotation of translated open reading frames.” Outlined the initial stages of a community-led effort with GENCODE/Ensembl, HGNC, and UniProt to build a consolidated catalog of human Ribo-seq translated ORFs. [Link](https://doi.org/10.1038/s41587-022-01369-0)
5. Chothani et al. 2026, Nucleic Acids Research. “An expanded reference catalog of translated open reading frames for biomedical research.” Presented an expanded reference catalog of translated ORFs from ribosome profiling (28,359 in its comprehensive set). [Link](https://doi.org/10.1093/nar/gkag234)
6. Li et al. 2026, Molecular & Cellular Proteomics. “A Proteogenomic Approach to Discover Novel lncRNA-Derived Microproteins and Their Potential Clinical Utility in Hepatocellular Carcinoma.” Used public ribosome profiling of liver in a proteogenomic search for lncRNA-derived microproteins in hepatocellular carcinoma. [Link](https://doi.org/10.1016/j.mcpro.2026.101584)
7. Deutsch et al. 2026, Nature. “Expanding the human proteome with microproteins and peptideins.” Assessed the 7,264 ORFs of the GENCODE Ribo-seq catalog for peptide evidence; 5,457 had ribosome footprints only, and a supplementary table flags cXnorep39 as constrained. [Link](https://doi.org/10.1038/s41586-026-10459-x)
8. Bendall et al. 2019, PLoS Computational Biology. “Telescope: Characterization of the retrotranscriptome by accurate estimation of transposable element expression.” Combined RepeatMasker annotations into 14,968 curated HERV proviral loci from 60 families in hg38 and quantified their expression at single-locus resolution. [Link](https://doi.org/10.1371/journal.pcbi.1006453)
9. Sandmann et al. 2023, Molecular Cell. “Evolutionary origins and interactomes of human, young microproteins and small peptides translated from short open reading frames.” Most human sORFs were young and lacked protein-level constraint (PhyloCSF like untranslated controls); 63% of young sORFs arose de novo, and only 1.3% from ERV/*Alu* insertions. A table classes cXnorep39 as young and transposon-derived, without naming the element. [Link](https://doi.org/10.1016/j.molcel.2023.01.023)
10. Kuderna et al. 2023, Nature. “Identification of constrained sequence elements across 239 primate genomes.” Assembled 187 new primate genomes and combined them with 52 references into a 239-species whole-genome alignment covering all 16 primate families. [Link](https://doi.org/10.1038/s41586-023-06798-8)
11. Lindeskog & Blomberg 1997, Journal of General Virology. “Spliced human endogenous retroviral HERV-H env transcripts in T-cell leukaemia cell lines and normal leukocytes: alternative splicing pattern of HERV-H transcripts.” Spliced HERV-H env transcripts in leukemic and normal lymphocytes used a leader splice donor and a novel acceptor within the integrase-encoding pol region. [Link](https://doi.org/10.1099/0022-1317-78-10-2575)
12. Zhang et al. 2023, Bioinformatics Advances. “An immune-suppressing protein in human endogenous retroviruses.” Some primate ERVs carried an open reading frame upstream of *gag* homologous to the NF-κB-targeting poxvirus protein MC132, intact in one human chromosome 4 copy. [Link](https://doi.org/10.1093/bioadv/vbad013)
13. Upadhyay et al. 2022, Viruses. “Dual Role of HIV-1 Envelope Signal Peptide in Immune Evasion.” In HIV-1, swapping the region where the end of *vpu* overlaps the start of *env* altered the ability of Vpu to downregulate CD4 and tetherin. [Link](https://doi.org/10.3390/v14040808)
14. Blanco-Melo et al. 2017, eLife. “Co-option of an endogenous retrovirus envelope for host defense in hominid ancestors.” An envelope protein that hominids preserved from the retrovirus HERV-T depleted the receptor, monocarboxylate transporter 1, from cell surfaces, blocking infection mediated by the reconstructed ancestral envelope. [Link](https://doi.org/10.7554/elife.22519)
15. Schwartz et al. 1990, Journal of Virology. “Env and Vpu proteins of human immunodeficiency virus type 1 are produced from multiple bicistronic mRNAs.” HIV-1 produced Vpu and Env from the same mRNAs, an arrangement proposed to reflect a need for their coordinated expression. [Link](https://doi.org/10.1128/jvi.64.11.5448-5456.1990)
16. Chen et al. 2020, Science. “Pervasive functional translation of noncanonical human open reading frames.” In human cells, multiple microproteins encoded by upstream open reading frames formed stable complexes with the main protein encoded on the same mRNA. [Link](https://doi.org/10.1126/science.aay0262)

## Related conjectures

- [25. The human noncoding RNA *LINC03112* may encode a peptide conserved across jawed vertebrates](../../08-animals-and-humans/025-candidate-peptide-from-a-noncoding-rna/conjecture.md)
- [189. CRISPR-like arrays inside phage TnpB/Cas12f-like genes may be translated as part of the protein](../../02-gene-editors/189-crispr-like-arrays-inside-phage-genes/conjecture.md)
- [74. Ribosomes of Symbiodiniaceae algae may translate some retrotransposons by stepping back one base at stop codons](../../01-genetic-codes/074-stepping-back-at-stop-codons/conjecture.md)
- [26. Human cells may religate and translate mRNAs cleaved by the antiviral enzyme RNase L](../../04-central-dogma/026-possible-religation-of-cleaved-mrnas/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). The translated ORF cXnorep39 may be an extra retroviral gene retained by monkeys and possibly apes (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/220

---
id: 234
title: "Some nucleases of gut bacteria may use two zinc-finger arrays to recognize conserved phage genes"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "Phages", "DNA/RNA binding", "Immunity and defense", "Gut", "Phages and archaeal viruses", "DNA-binding and RNA-binding proteins", "Nucleases", "DNA-binding proteins", "Antiviral defense", "Microbiology", "Protein–DNA recognition", "zinc-finger nucleases", "homing nucleases", "phage–bacteria conflict", "Bacteria, mostly gut (Clostridia chief); tailed phages, microviruses", "Microbes", "Proteins", "Evolution", "Genomes", "Protein databases"]
related: [56, 44, 21, 51]
version: 3
released_at: "2026-12-17T16:21:17Z"
source: "https://conjectures.claude.com/genome-gazing/234"
---

# 234. Some nucleases of gut bacteria may use two zinc-finger arrays to recognize conserved phage genes

## Teaser

Two arms of zinc fingers flank the nuclease domain and, in a minority of these proteins, would bind capsid, terminase, or other viral genes.

## Significance if true

Bacteria are known to recognize phage DNA sequences in two main ways: restriction enzymes bind short sites directly, whereas CRISPR–Cas systems find long sites with a guide RNA. If the conjecture is correct, some bacterial nucleases would differ from both by binding long sites in conserved phage genes without a guide. Instead, amino acids in each nuclease’s zinc fingers would specify its target. By varying these fingers, a single protein family could recognize many different viral genes.

## Summary

Some phages encode putative homing endonucleases with zinc fingers [1][2], sometimes in a single array, or arm [1]. Genomes and metagenomes now reveal a protein family, found mostly in gut bacteria, in which two such arms flank a nuclease domain (Fig. 1a). To identify possible targets, the DNA sequence that each arm would bind was predicted from its finger residues, and phage genes were then searched for the two sequences at six different spacings. Matches were rare but peaked at one spacing, where 29 of 2,946 nucleases had a predicted site, compared with at most 5 at any other spacing (Fig. 1b). This peak recurred in a separate set of nucleases, which argues against chance. The predicted targets included terminase and other conserved genes of tailed phages and, in separate searches, the capsid gene of the unrelated microviruses. A minority of the two-armed nucleases may thus use their finger residues to target conserved phage genes.

![A one-armed phage nuclease is compared with a two-armed zinc-finger nuclease, found mostly in gut bacteria, that may bind two half-sites in a conserved phage gene, above bar charts in which predicted sites peak at a 12-bp arm spacing and occur in phage genes but not in matched bacterial genes.](figures/figure.svg)

**Fig. 1.** A minority of two-armed zinc-finger nucleases may target conserved phage genes. (a) Some putative phage homing endonucleases have one zinc-finger array, or arm. In two-armed nucleases, found mostly in gut bacteria, each arm may bind (dashed arrows) a half-site, the DNA sequence predicted from its finger residues. Spacing (double arrow) is the step along the DNA from one arm’s last finger to the other’s first. Solid outlines mark observed features, and dashed outlines mark proposed ones. Fingers and site positions are illustrative. (b) Of 2,946 nonredundant nucleases, 29 have a predicted phage-gene site at 12-bp spacing, compared with at most 5 at each of five other spacings (highest count shown) and 3 when finger order is shuffled to estimate chance matches. (c) Of 2,280 variants (groups of nucleases with similar DNA-reading residues), 37 have a predicted site in gut-phage genes, whereas none has one in the matched control, a set of bacterial chromosomal genes of similar conservation, GC content, and size.

## Outcome

_None._

## Evidence

### E1. Sequences of conserved phage genes contain predicted binding sites for a small minority of the two-armed nucleases, mostly at one spacing between the arms.

In each protein, two arms of DUF4379 zinc fingers flank a Vsr-type nuclease domain, and each arm is proposed to bind half of a target site. These half-sites were predicted from the finger residues with a recognition code trained on genomic-island zinc-finger proteins with known targets. Phage genes in the IMG/VR database were then searched for both half-sites at six spacings (9–24 bp), with more weight on conserved positions. Chance matches would be spread across these spacings, but the observed matches peaked at 12 bp, where 29 of 2,946 nonredundant nucleases had a high-scoring site (Fig. 2). Other spacings gave only 2–5 such nucleases, close to the 3 found when finger order was shuffled. The targets predicted at 12 bp included conserved terminase, portal, capsid, tape-measure, recombinase, and integrase genes. The 12-bp peak recurred when gut-phage genes were searched for sites of 625 held-out variants (groups of nucleases with similar DNA-reading residues). Eleven variants had a site at 12 bp, compared with 0–2 at other spacings. Finally, because the fingers might match any conserved coding sequence, gut-phage genes were compared with bacterial chromosomal genes of similar conservation, GC content, and size. Of 2,280 variants, including those held out, 37 had a site in the phage genes but none had one in the bacterial genes (Fig. 1c), which argues against such nonspecific matching.

![Column chart in which 29 of 2,946 nucleases have a predicted phage-gene site at a 12-bp arm spacing, against 2 to 5 at five other spacings and 3 with shuffled fingers, with a drawing of the two zinc-finger arms over their predicted half-sites in a conserved phage gene.](figures/ev-unrefitted-chart.svg)

**Fig. 2.** Predicted binding sites for two-armed nucleases in conserved phage genes are rare and peak at 12-bp arm spacing. Of 2,946 nonredundant nucleases, 5, 29, 5, 2, 3, and 3 have a high-scoring site at 9, 12, 15, 18, 21, and 24 bp, respectively, compared with 3 when finger order is shuffled to estimate chance matches. The diagram shows two zinc-finger arms, with illustrative finger numbers, flanking the nuclease domain. Each arm may bind a half-site, the sequence predicted from its finger residues. Arm spacing is the distance along the DNA from one arm’s last finger to the other’s first.

**Limitations.** Predicted sites may be false, because the method recovered known targets for only 1 of 164 proteins. The 12-bp spacing and score cutoff were chosen from part of the data, so the peak could be chance.

- **Data:** GTDB genomes (D1); IMG/VR viral contigs (D3); INPHARED phage genomes (D4); UHGV gut virus genomes (D5)
- **Inputs:** A set of 2,946 nonredundant nucleases, drawn from DUF4379–Vsr–DUF4379 proteins in GTDB genomes, Logan assemblies, and a metagenome protein collection (DUF4379 is Pfam PF14311). The 625 held-out variants and the full set of 2,280 variants. Protein-family profiles built from 79,756 IMG/VR contigs, cultured tailed phages (INPHARED), and bacterial genes. UHGV gut-phage genes and matched chromosomal genes of gut bacteria.
- **Method:** Proteins alike at 60% of their finger-helix residue pairs were counted as one nonredundant nuclease. A custom program applied the code, as trained on integrating genomic islands, to codon-level gene profiles weighted by conservation and abundance, and scored arm spacings of 9–24 bp in 3-bp steps. The same procedure was applied to shuffled fingers and to genomic-island proteins with known targets. The GTDB test was specified in advance. Before the held-out variants were scored, the spacing was chosen from the GTDB nucleases, and the score cutoff was chosen from the GTDB and Logan nucleases.
- **Outputs:** Counts of nucleases or variants with a site for each spacing, control, and dataset, and the phage gene in which each site lies.

### E2. With gut-phage genes as training data, a refitted recognition code raises the share of nuclease variants with a predicted site to about 1 in 10.

The recognition code, originally trained on genomic-island proteins, was refitted on the sites that it had predicted in gut-phage genes. Each of 1,654 nuclease variants was then scored against a broader collection of genes, using a version of the code that had been fitted without that variant. Matches again peaked at the 12-bp arm spacing, where 225 variants had a site (mostly in tailed phages), compared with 12–46 at other spacings. However, refitting can create matches even without real targets, so the result was checked in two ways. First, the refitted code was tested on the 625 held-out variants, whose fingers do not resemble those used in training. It predicted gut-phage sites for 47 of them at 12 bp, up from 11 before refitting, but for only 3–8 at other spacings (Fig. 3a). Second, the background of chance matches was estimated from eight control refits, in which the fingers were rearranged or the code was trained at other spacings. In gut-phage genes alone, these control refits predicted sites for only 21–51 variants, compared with 163 for the actual refit. If the background is similar in the broader collection, subtracting it would leave about 170–200 of the 225 variants, or roughly a tenth of the 1,654 scored (Fig. 3b).

![Two column charts show held-out nuclease variants with a predicted site numbering 11 of 626 before refitting and 47 of 625 after, at different score cutoffs, and 225 of 1,654 variants with a site at the 12-bp arm spacing against at most 46 at other spacings, with about 170–200, roughly a tenth of those scored, estimated to remain after chance matches are subtracted.](figures/ev-refit-chart.svg)

**Fig. 3.** A recognition code, which predicts DNA targets from zinc-finger residues, yields sites for about 1 in 10 nuclease variants after partly circular refitting on gut-phage genes. (a) Among held-out variants, whose fingers differ from training fingers, 47 of 625 have gut-phage sites after refitting at 12-bp spacing between sequences matching their two finger arrays (arms). Before refitting, 11 of 626 have sites under a different score cutoff and profile set, so the counts are not directly comparable. (b) Across broader gene sets, 225 of 1,654 variants have sites at 12 bp, versus at most 46 at other spacings. Subtracting chance matches, estimated from eight control refits with rearranged fingers or altered training spacings in gut-phage genes and assumed similar in the broader collection, would leave about 170–200 variants.

**Limitations.** Some predicted sites could be training artifacts because refitting is partly circular. The 12-bp peak persisted with whole gene families withheld, but the refit failed to outperform four of eight controls at a fixed cutoff.

- **Data:** INPHARED phage genomes (D4); IMG/VR viral contigs (D3); GTDB genomes (D1); UHGV gut virus genomes (D5); PLSDB and IMG/PR plasmids (D6)
- **Inputs:** A set of 1,654 variants (5,150 proteins), the 625 held-out variants, and, for the control refits, 1,299 variants from the gut training set. Eleven gene sets (nine from viruses, one from plasmids, and one from clostridial chromosomes). UHGV tailed phages without IMG/VR members.
- **Method:** A custom program self-trained the code on gut-phage gene profiles, with five-fold cross-validation by kin group. Fingers with long linkers (58–64 residues) were taken to step mostly 12 bp instead of 9. Control refits preserved relatedness among proteins but reversed the finger order, swapped the arms, applied one of three fixed scrambles, or trained the code at spacings of 18, 21, or 24 bp. The refit was also repeated with target gene families withheld, and on chromosomal and phage gene sets of similar size. In the main comparison with control refits, the cutoff was the 99th percentile of scores at wide spacings. The held-out test, which was specified in advance, used a cutoff of 4.7 nats. The cutoff for the 11 gene sets and the expectation for families absent from IMG/VR were exploratory.
- **Outputs:** Counts of variants with a site for each spacing and control refit, and the class of target in which each highest-scoring site lies.

### E3. Sequences of microviruses, a group unrelated to tailed phages, also contain predicted sites, mainly in the major capsid gene.

Microviruses are small single-stranded DNA phages, and none of their sites had been used to refit the recognition code. Even so, of the 225 nuclease variants for which the refitted code predicted a site, 36 had their highest-scoring site in a microvirus. Thirty of these sites fell in the major capsid (VP1) gene (Fig. 4b), spread over nine separate regions. The original code, applied to variants from all habitats, also predicted microvirus sites. In contigs of animal-gut microviruses, 24 variants had a site at the 12-bp arm spacing, compared with 0–4 at other spacings. Likewise, in microvirus genomes from the IMG/VR database, 17 variants had a site, compared with a mean of 3.4 when finger order was shuffled (Fig. 4a). Fifteen of these 17 sites lay in the capsid gene (Fig. 4b), so each code places most of its microvirus sites in this gene.

![Bars show 17 nuclease variants with a predicted microvirus site against a mean of 3.4 with shuffled fingers, and that the major capsid gene holds 15 of 17 sites under the original code and 30 of 36 under the refitted code.](figures/ev-microviruses-chart.svg)

**Fig. 4.** Microviruses contain predicted binding sites for zinc-finger nucleases, mainly in the major capsid gene. (a) Under the original recognition code, which predicts bound DNA from finger residues, 17 nuclease variants have a site in IMG/VR microvirus genomes, compared with a mean of 3.4 across 100 controls with shuffled finger order. (b) The major capsid gene contains 15 of these 17 sites (88%) and 30 of the 36 sites (83%) predicted by a code refitted without microvirus sites. The search favors conserved positions, which partly explains this clustering.

**Limitations.** Predicted sites cluster in the capsid gene partly because the search favors conserved positions. The original recognition code predicted no excess sites for gut nucleases in IMG/VR microviruses, so these targets rest on the refitted code.

- **Data:** IMG/VR viral contigs (D3); INPHARED phage genomes (D4); Logan assemblies (D2); UHGV gut virus genomes (D5)
- **Inputs:** The 1,654 nuclease variants (1,672 after regrouping, for the original-code counts of 17 and 24), one of which includes the protein of *Lawsonibacter aceti* (the GTDB name for *Muriventricola aceti*; GCF_025567565.1). Microvirus genomes from IMG/VR and INPHARED, 2,296 Logan contigs (mostly of 2–4 kb) from 319 animal-gut sequencing runs, and 7,138 additional gut microviruses.
- **Method:** A custom program scored microvirus gene profiles, weighted by conservation, with both codes. Controls used other spacings, 30 (animal-gut contigs) or 100 (IMG/VR) shuffles of finger order, and exchanged arms. A separate custom program applied the original code to the raw, unweighted DNA of the animal-gut contigs, at cutoffs of 3 and 5 nats. The additional gut microviruses were searched with target gene families withheld from the refit, and the counts were compared with those of control refits. The threefold threshold for nucleases of gut origin and the test of the original code on IMG/VR were specified in advance.
- **Outputs:** Counts of variants with a microvirus site for each dataset, code, spacing, and habitat, and the positions of the sites in the capsid gene.

### E4. In bacterial genomes, the nuclease genes are enriched in gut species, and about a third of those examined lie near mobility genes.

A census of the GTDB genome database found 952 genes for two-armed nucleases, distributed across 26 phyla but concentrated in Clostridia (491 genes). When only the 491 genomes that supply a nonredundant nuclease were counted, carriers were several times as common among gut, manure, and digester genomes (216 of 26,534) as among genomes from other stated sources (80 of 68,451). A nuclease that targets phage DNA could, like other nucleases, defend the host [3], serve a mobile element against competitors [4][5][6], or simply spread its own gene by homing [7]. The genomic context of the nuclease genes was therefore examined for clues to their role. Homing would leave the gene beside its target, but none of 149 nuclease genes with a predicted target shared a contig with a homolog of that target (1.1 such cases expected by chance). However, the nuclease genes often lay near mobility genes, such as those for recombinases and transposases. Of 667 nuclease loci examined, 32.7% were within ten genes of a mobility gene, compared with 11.6% of random positions. This proximity fits use by mobile elements but leaves open whether the nucleases serve such an element, the host, or neither.

**Limitations.** Proximity to mobility genes does not establish use by mobile elements, because host-defending restriction genes lay near mobility genes equally often. Neither DNA binding nor cleavage has been assayed, and a preliminary read search found no cuts.

- **Data:** GTDB genomes (D1); IMG/VR viral contigs (D3); Logan assemblies (D2); UHGV gut virus genomes (D5)
- **Inputs:** GTDB species representatives and their stated sources. For gene neighborhoods, 644 of 776 GTDB genomes that hold a member of the 1,654 variants (667 loci). Viral sequences from IMG/VR and UHGV, and nuclease genes from Logan assemblies.
- **Method:** Custom programs compared ten-gene windows around the 667 loci with windows around 1,334 random positions on similar contigs. Recombinase, transposase, and mobilization genes, annotated with Pfam, were counted as mobility genes. Homologs of each predicted target were sought across the whole contig. The tests of host defense examined the inferred host phylum of each target phage, the frequency of the site in genomes of the host’s taxonomic family, and recent amino acid changes in targeted codons. Chance expectations for the homolog search and the phylum test came from exchanging targets within habitats. The thresholds for the phylum and family tests (*P* = 0.001) were specified in advance.
- **Outputs:** Gene counts by taxon and habitat, the share of loci with a mobility gene nearby, the number of target homologs per contig, and the result of each test of host defense.

## Validation

_None._

## Follow-ups

*If some zinc-finger nucleases found mostly in gut bacteria target conserved phage genes…*

### Q1. Does each zinc finger skip third codon positions, in effect reading protein sequence from DNA?

Recognizing what a gene encodes, however it is spelled, could let one nuclease attack even distantly related phages. Homing nucleases tolerate variation in their long target sites [8], and one such nuclease from phage T4 binds DNA encoding another enzyme’s active-site residues [9]. The fingers, presumed to bind three or four codons apart, would stay in frame, so each could tolerate variation at third positions, where most silent changes fall. An answer might reveal a modular code linking finger residues to viral protein motifs.

### Q2. Do introns and inteins shield phages by splitting the sites that these bacterial nucleases bind?

Elements long regarded as genetic parasites may benefit a phage by disguising its essential genes. A short insertion in phage T4 protects against a phage-encoded nuclease [10], and self-splicing introns and inteins can similarly interrupt a gene while sparing its protein. By splitting a binding site, they might protect predicted targets such as terminase genes, a frequent location for inteins in mycobacteriophages [11]. Such shielding could mean that bacterial nucleases select for these elements where silent mutations offer little escape.

## Data sources

### D1. GTDB genomes

Bacterial and archaeal species representatives searched for the nuclease; release R232 for carrier protein files

- [GCF_025567565.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_025567565.1/)
- [GCF_018118585.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018118585.1/)
- [GCA_947627675](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_947627675/)

### D2. Logan assemblies

Assembled contigs of public sequencing runs, including animal-gut microvirus contigs

### D3. IMG/VR viral contigs

Uncultured viral contigs from which target gene-family profiles were built

### D4. INPHARED phage genomes

Cultured tailed-phage genomes (Caudoviricetes) and GenBank microvirus genomes used as fresh target sets

### D5. UHGV gut virus genomes

Gut virus genomes used as target and control sets

### D6. PLSDB and IMG/PR plasmids

Plasmid sequences used as a control target set

### D7. Pfam DUF4379

Zinc-finger arm domain flanking the Vsr-type nuclease

- [PF14311](https://www.ebi.ac.uk/interpro/entry/pfam/PF14311/)

## References

1. Merk et al. 2025, Nucleic Acids Research. “Presence of group II introns in phage genomes.” Surveying phage genomes for group II introns, it found four intron-encoded homing endonucleases with multiple CapR/DUF4379/DUF723-like domains plus a C-terminal EDxHD/Vsr-like nuclease domain. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12350094/)
2. Barth et al. 2023, NAR Genomics and Bioinformatics. “Nuclease genes occupy boundaries of genetic exchange between bacteriophages.” Surveyed phage homing endonucleases, finding putative T5orf172 (GIY-YIG subfamily) HEGs enriched in ICP1, T5-like, and other lineages, most carrying Zn-finger DNA-binding domains, often repeated. [Link](https://doi.org/10.1093/nargab/lqad076)
3. Hong & Bondy-Denomy 2026, PLoS Pathogens. “It’s not me, it’s you: Anti-phage nuclease specificity inside a bacterium.” This review grouped anti-phage DNA-targeting systems by specificity cue, describing Shedu and Ppl sensing DNA ends, Wadjet and Lamassu sensing topology, and Zorya sensing membrane perturbation. [Link](https://doi.org/10.1371/journal.ppat.1013959)
4. Barth et al. 2021, eLife. “A chimeric nuclease substitutes a phage CRISPR-Cas system to provide sequence-specific immunity against subviral parasites.” *Vibrio cholerae* phage ICP1 isolates lacking CRISPR–Cas used a chimeric nuclease, Odn, that cleaved replication origins of satellite PLEs 1, 4, and 5, restoring phage reproduction. [Link](https://doi.org/10.7554/elife.68339)
5. LeGault et al. 2022, Nucleic Acids Research. “A phage parasite deploys a nicking nuclease effector to inhibit viral host replication.” The PLE satellite nuclease NixI cleaved *Vibrio cholerae* phage ICP1 DNA at specific motif-containing sites, limiting phage replication and eliminating progeny, likely by nicking. [Link](https://doi.org/10.1093/nar/gkac002)
6. Birkholz et al. 2024, Science. “An intron endonuclease facilitates interference competition between coinfecting viruses.” In *Pseudomonas* jumbo phages, the intron-encoded homing endonuclease gp210 of ΦPA3 nicked rival ΦKZ’s RNA polymerase gene, blocking virion assembly and cutting ΦKZ progeny 3.7-fold during co-infection. [Link](https://doi.org/10.1126/science.adl1356)
7. Stoddard 2014, Mobile DNA. “Homing endonucleases from mobile group I introns: discovery to genome engineering.” This review described homing endonucleases as selfish elements driving their own mobility without obvious host benefit, noting secondary maturase and autorepressor functions but no antiviral role. [Link](https://doi.org/10.1186/1759-8753-5-7)
8. Stoddard 2005, Quarterly Reviews of Biophysics. “Homing endonuclease structure and function.” A review reported that homing endonucleases owed their high specificity to long target sites (14–40 bp) yet tolerated a variety of sequence variations within them. [Link](https://doi.org/10.1017/s0033583505004063)
9. Edgell and Shub 2001, Proceedings of the National Academy of Sciences. “Related homing endonucleases I-BmoI and I-TevI use different strategies to cleave homologous recognition sites.” Homing endonucleases from phage T4 and *Bacillus mojavensis* bound homologous sequences centered on DNA encoding active-site residues of thymidylate synthase. [Link](https://doi.org/10.1073/pnas.141222498)
10. Bonocora et al. 2011, Proceedings of the National Academy of Sciences. “A homing endonuclease and the 50-nt ribosomal bypass sequence of phage T4 constitute a mobile DNA cassette.” A 50-nucleotide ribosome-bypass sequence inserted in a phage T4 topoisomerase gene protected against self-cleavage by an associated homing endonuclease, a role frequently played by group I introns. [Link](https://doi.org/10.1073/pnas.1107633108)
11. Kelley et al. 2016, mBio. “Mycobacteriophages as Incubators for Intein Dissemination and Evolution.” Inteins occurred across multiple mycobacteriophage clusters and were pervasive in certain genes, including that of the large terminase subunit. [Link](https://doi.org/10.1128/mbio.01537-16)

## Related conjectures

- [56. Some bacterial proteins may recognize phage genes using tandem repeats that each match three codons](../../02-gene-editors/056-protein-repeats-that-match-phage-genes/conjecture.md)
- [44. Long zinc-finger arrays in some giant viruses may direct fused nucleases to specific DNA sequences](../../02-gene-editors/044-possible-zinc-finger-nucleases-in-giant-viruses/conjecture.md)
- [21. Treble-clef zinc fingers of some bacterial genomic islands may read insertion sites segment by segment](../../02-gene-editors/021-zinc-fingers-of-genomic-islands/conjecture.md)
- [51. Some phage GIY-YIG nucleases may recognize DNA through a code of two bases per protein repeat](../../02-gene-editors/051-phage-nuclease-repeat-code/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some nucleases of gut bacteria may use two zinc-finger arrays to recognize conserved phage genes (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/234

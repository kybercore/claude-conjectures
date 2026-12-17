---
id: 320
title: "A small protein and its guide RNA may replace primase in some Bacteroidota mobile elements"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Bacteria", "Phages", "Chromosome biology", "Mobile elements", "RNA-guided systems", "CRISPR", "Phages and archaeal viruses", "Mobile genetic elements", "Guide RNAs", "Replication and repair", "Plasmids", "Microbiology", "Molecular biology", "RNA-guided proteins", "Protospacer-adjacent motif", "Plasmid replication", "Bacteroidota phages, plasmids, and integrated elements", "Microbes", "Genes and RNA", "Proteins", "Genomes", "RNA reads", "Structures"]
related: [272, 201, 307, 257]
version: 1
released_at: "2026-12-17T16:22:13Z"
source: "https://conjectures.claude.com/genome-gazing/320"
---

# 320. A small protein and its guide RNA may replace primase in some Bacteroidota mobile elements

## Teaser

The guide RNA matches sites at the likely replication origins of some plasmids and could serve as a primer for DNA synthesis.

## Significance if true

DNA synthesis usually starts from a short RNA primer, which the enzyme primase builds from nucleotides. Guide RNAs instead direct proteins to matching sequences and are not known to serve as primers. If the conjecture is correct, a small protein would take the place of primase in some mobile genetic elements of Bacteroidota bacteria, often using a guide RNA as the primer. The sequence of a guide could thus specify where DNA synthesis begins.

## Summary

RNAs help proteins recognize DNA in phage defense [1] and at a *Tetrahymena* replication origin [2]. Transcripts also prime replication in phage T4 [3] and probably initiate it in some prophages [4]. Genome and metagenome assemblies now reveal a small protein encoded by Bacteroidota phages, plasmids, and integrated elements, often beside a short RNA. A ten-nucleotide segment of this RNA, the guide, matches sites elsewhere in the same mobile element (Fig. 1a). Two patterns link the guide and the protein to replication (Fig. 1b, c). First, in one class of these plasmids, the guide matches a site at 28 of the 31 likely replication origins scored. Second, some integrated elements encode the protein beside a short helicase, where many related elements encode primase. None of 60 short-helicase loci with the protein has a primase or the uncharacterized domain DUF6371, whereas about half of short-helicase loci without the protein have one or the other. The protein may therefore replace primase in elements that have short helicases, often with the guide serving as a programmable primer (Fig. 1a).

![Gene maps and DNA strands compare primase, which builds an RNA primer from nucleotides, with a small protein proposed to use a guide cut from an RNA as the primer, above bars showing that primase or DUF6371 occurs at none of 60 loci with the protein but about half of those without it, and that guides match 28 of 31 likely plasmid origins.](figures/figure.svg)

**Fig. 1.** A small protein, often with a guide RNA, may replace primase in some Bacteroidota mobile elements. (a) Rows show genes, primer source, and DNA synthesis. The protein is encoded beside a short helicase (under 520 residues), where many related elements encode primase, which builds the primer. The guide, a ten-nucleotide RNA segment, could be cut free and prime DNA synthesis at a matching site. Dashes mark proposed steps. (b) In integrated elements, primase or the uncharacterized domain DUF6371 occurs at 0 of 60 short-helicase loci (helicase, light gray) with the protein, 121 of 244 control loci without it, and 11 of 58 control loci (two helicase families) with another small gene in its place. The difference from the latter control is not significant under stricter matching of loci. (c) In plasmids with a Rep_3 replication initiator, the plasmid’s own guide matches a site at 28 of 31 likely origins, whereas the reversed guide (control) does so at 1. Eleven of the 31 origins share one guide.

## Outcome

_None._

## Evidence

### E1. Genome and metagenome assemblies show that a guide RNA encoded beside the small protein matches recurring sites and tends to evolve with them.

The small protein (median length, 64 residues) occurs in Bacteroidota mobile elements, mostly phages, and is often encoded beside an RNA of 54–85 nucleotides. Nucleotides 2–11 of this RNA form the guide, which matches sites elsewhere in the element, just downstream of a short sequence termed the protospacer-adjacent motif (PAM). Of 1,619 elements selected for having such a site, 69% had two or more, compared with less than 0.5% when the search used guides from other elements (Fig. 2a). These foreign guides were not selected for a first site, and in separate counts, 3–9% of those with one had another. Where related elements had different guides, the sites agreed with their own element’s guide in 55 of 105 comparisons and with the relative’s guide in only one (the rest were mixed, informative in only one of the two elements, or uninformative; Fig. 2b). This covariation suggests that the guide recognizes its sites by base pairing. Mismatches can help to show whether the guide pairs with DNA or RNA, because in an RNA:DNA hybrid, G·T wobble pairs are much more stable than U·G pairs [5]. Across about 2,100 sites, 14% of guide Gs faced a T, but only 1% of guide Us faced a G. By contrast, both wobble pairs were common in the RNA’s predicted stem, where RNA pairs with RNA. The mismatches thus tentatively favor a DNA target.

![Under drawings of a guide fitting two sites and of two related elements whose different guides each fit their own site, bars show that 69% of 1,619 elements have two or more sites for their own guide, against under 0.5% for guides from other elements (3–9% of those with a site, in separate counts), and that sites agree with their own guide in 55 of 105 comparisons and with the relative’s in one, with 49 mixed or undecided.](figures/ev-sites-chart.svg)

**Fig. 2.** Guides match recurring sites and tend to evolve with them. (a) Sites follow a protospacer-adjacent motif (PAM) and match the RNA’s ten-nucleotide guide. Teeth represent sequences. Of 1,619 Bacteroidota mobile elements selected for having a site, 1,115 (69%) have another. Bars for foreign guides, taken from other elements, show under 0.5% without selection for a first site and 3–9% with it (counted separately). (b) Among 105 comparisons of related elements with different guides, sites agree with their own element’s guide in 55 and with the relative’s guide (control) in 1, whereas 49 are mixed or undecided.

**Limitations.** The guide RNA could instead be an antisense regulator that targets mRNA. Sites in a separate count favored their own element’s guide over a relative’s only when the RNA’s expected start was shifted by one nucleotide.

- **Data:** Carrier genome records (D1); JGI metagenome assemblies (D2); IMG/VR viral genomes
- **Inputs:** Assemblies from NCBI, GTDB, IMG/VR, ENA, JGI, and Logan, including MWWJ01000056.1, MWWJ01001375.1 and JGI 3300039750. The 1,619 elements (at least 5 kb) were drawn from 3,547 of the 5,142 loci that encode the protein. Other sets comprised 1,953 test loci, 169 phages with all genes on one strand, and 78 loci with inverted gene blocks.
- **Method:** Custom programs identified RNA genes from a promoter (TAnnTTTG) and a terminator within 2 kb of the protein gene, and the count of 77 pairs used a start shifted one nucleotide upstream, so that it scored nucleotides 1–10; most other counts chose the start among the expected position and its two neighbors by site match. In the survey of the whole protein family, a site had to match 9 of the 10 guide nucleotides and follow a PAM, which was scored by position weight matrix. For the 1,619 elements and 105 comparisons, separate programs selected the sites. In the elements, a site had to match at least 9 of the 10 guide nucleotides and follow a fixed PAM pattern; in the comparisons, sites were selected by PAM score and shared guide bases, but every element had been chosen for a site matching its own guide. The most similar elements were pairs with at least 97% genome identity or with at most two protein differences. The one-nucleotide shift of the transcription start was exploratory.
- **Outputs:** Sites per element, agreement of sites with the cognate or the relative’s guide, and frequency of each wobble pair.

### E2. Small-RNA reads show that the predicted guide RNA is transcribed in a cultured *Chryseobacterium* strain and in environmental and host-associated samples.

The guide RNA, which does not match any Rfam family, was first predicted from its promoter and intrinsic terminator. A search of public small-RNA libraries then recovered the transcript in eight studies, with 2,345 reads from the predicted strand and only one from the opposite strand (Fig. 3). Three reads, from *Medicago* root samples, spanned the whole RNA. In cultured *Chryseobacterium* sp. R1909, seawater vesicles, and crab gill, no read overlapping the RNA began more than one nucleotide upstream of the RNA’s predicted start (nucleotide 1). If transcription begins at this position, the RNA should carry a 5′ triphosphate, which ligation libraries capture poorly unless the sample is treated with tobacco acid pyrophosphatase (TAP). In the one sample tested, a nematode culture, TAP did raise the share of reads that began at nucleotide 1, from 6 of 114 reads to 18 of 106 (*P* = 0.008). This increase fits, but does not establish, a transcription start immediately before the guide.

![Under three kinds of samples from eight studies and a two-strand map of the guide RNA gene, two bars show 2,345 small-RNA reads from the predicted strand and one from the opposite strand.](figures/ev-rna-chart.svg)

**Fig. 3.** Small-RNA reads show that the predicted guide RNA is transcribed. The reads come from eight studies of cultured *Chryseobacterium* and environmental and host-associated samples (top left). The map shows the proposed guide RNA gene between the promoter and terminator from which it was predicted, and wide arrows give read direction. Bars (bottom) compare counts, summed over all studies, from the strand predicted to encode the RNA (2,345 reads) and from the opposite strand of the same gene (1 read), which serves as the control.

**Limitations.** Transcription alone does not show that the RNA primes DNA synthesis, because it could instead terminate opposite-strand transcripts. Fewer than a tenth of reads began with the guide, whereas priming predicted at least half.

- **Data:** Small-RNA libraries (D3); Stranded RNA libraries (D4); SRA sequencing runs
- **Inputs:** About 23,600 sequencing runs, most searched as samples of 0.2–1 gigabase. Small-RNA data were SRR28640893 (R1909), PRJNA694552 (seawater), PRJNA723144 (crab gill), PRJNA977610 (pikeperch eggs), PRJEB21191 (nematode culture), PRJNA431767 (*Medicago*), PRJNA752804 (mitten crab), and PRJNA401976 (sea squirt). Long-insert data were SRR28640894 (R1909), SRR10270512 (*Chryseobacterium* sp. 7) and PRJNA1278921 (*Arenibacter* sp. 6A1).
- **Method:** Custom programs scanned ligation small-RNA libraries and stranded long-insert libraries for the RNA gene and its sites. Reads had to be at least 16–20 nucleotides long, depending on the dataset, with at most one mismatch per 10 nucleotides. Environmental reads were mapped to assembled contigs or to loci of cultured relatives. Read ends were counted at each position, by reads and by distinct inserts. The test of read starts (nucleotide 1 or 2) was specified in advance.
- **Outputs:** Reads per strand, and 5′ and 3′ ends per position.

### E3. Sequence alignments suggest that the small protein recognizes the protospacer-adjacent motif (PAM), because specific residues covary with PAM bases within branches of its family.

Because the PAM lies next to the sequence that the guide matches, rather than within it, the protein was examined for residues that vary with the PAM bases and might therefore recognize them. In one branch of the protein family, residue 7 varied with the base at PAM position −5. This base was nearly always A when the residue was isoleucine (252 of 256 groups of similar proteins) and nearly always T when it was threonine (60 of 63 groups; Fig. 4). The same association held in a branch whose elements lack the guide RNA but have tandem PAM copies beside the inferred replication origin, which suggests that the PAM can be recognized without a guide. When this association and four others were tested in 251 additional groups, all five recurred, including one between residue 23 and the guide’s first base, which was G in all 15 groups with lysine but in only 1 of 73 groups with asparagine. Structure predictions for ten proteins with threonine 7 further suggested that this residue could contact base −5 in the DNA major groove. This pose appeared in 55 of 90 models from one predictor (ESMFold2) and in 5 of 60 from another (OpenDDE), whereas with a shuffled PAM or duplex RNA it appeared in none of 90 ESMFold2 models and in 1 of 60 OpenDDE models.

![Two drawings of the small protein above the PAM, with dashed arrows for proposed recognition, stand beside two stacked bars showing that, in one family branch, PAM base −5 is A in 252 of 256 protein groups with isoleucine at residue 7 and T in 60 of 63 groups with threonine.](figures/ev-code-chart.svg)

**Fig. 4.** Residue 7 of the small protein covaries with base −5 of the protospacer-adjacent motif (PAM), which lies beside the site matching the guide RNA. At left, dashed arrows mark proposed recognition of this base. At right, bars show the percentage of protein groups (sets of similar proteins) with the indicated base in one family branch. Base −5 is A in 252 of 256 groups with isoleucine 7 (top) and T in 60 of 63 groups with threonine 7 (bottom). The association mostly reflects shared descent, and binding has not been measured.

**Limitations.** Covariation alone does not show that the protein binds the PAM, because the association with residue 7 mostly reflects shared descent. A separate analysis did not find any residue that predicts PAM bases.

- **Data:** Carrier genome records (D1); Protein structures (D5); AlphaFold DB
- **Inputs:** 387 protein groups with at least two sites, 251 additional groups, another test set of 120 groups, 20,157 loci for residue tests, and 203 loci from the branch without the guide RNA, including NZ_CP092099.1. Modeling used 40 proteins (10 with threonine 7 and 30 with isoleucine 7).
- **Method:** Similar proteins were grouped, and groups without a consensus base were excluded. Mutual information and joint covariation were computed between protein alignment columns and PAM or guide positions, with a phylogenetic test (corrected *P* below 0.01). Complexes were predicted with ESMFold2 (three seeds) and OpenDDE (two seeds). The major-groove pose required clash-free contacts within 4.5 Å from residue 7 to base −5 and from residue 20 or 22 to bases −1 to −3. The five associations, scored once, and the 40-protein test were specified in advance.
- **Outputs:** Residue and base counts per branch, agreement with each association in the additional groups, and the fraction of models in the major-groove pose per substrate.

### E4. Plasmid sequences place guide-matched sites at likely replication origins, and integrated elements encode the protein where many related elements encode primase.

Some plasmids that encode the protein have a Rep_3 initiator, which binds repeats (iterons) at the replication origin. The guide matched a site just beyond the iterons at 28 of the 31 likely origins scored, whereas the reversed guide did so at only one (Fig. 5a). In other plasmids, the arrangement of sites (identified by the PAM alone) varied with the type of replication protein. Nicking (rolling-circle) initiators expose one DNA strand, and 31 of the 33 plasmids with these initiators and any site (nearly half had none) had sites on only one strand, usually a single site. By contrast, plasmids with a helicase or a RepL initiator were assumed to expose both strands, although staphylococcal RepL is classed as a rolling-circle initiator [6]. Among plasmids with a site, sites did occupy both strands in 75 of 78 plasmids with a helicase and in 63 of 73 with a RepL initiator. Integrated elements, in turn, suggest a role for the protein: many encode primase beside a helicase, but in most of 22 lineages from three helicase families, the protein’s gene occupies this position (47 of 60 loci). All 60 loci with the protein had a short helicase (under 520 residues), and none encoded primase or the uncharacterized domain DUF6371. Of 244 short-helicase loci without the protein, however, 121 encoded one or the other (Fig. 5b). Together, these patterns fit the replacement of primase by the protein in elements with short helicases.

![A plasmid map and bars show that the plasmid’s own guide matches a site just beyond the iterons at 28 of 31 likely origins and the reversed guide at one, and aligned gene maps and bars show the small protein’s gene in primase’s position at 47 of 60 loci, with primase or DUF6371 at none of the 60 but at 121 of 244 loci without the protein.](figures/ev-origin-chart.svg)

**Fig. 5.** Two patterns link a small protein and its guide RNA to replication. (a) A plasmid’s own guide matches a site beyond the iterons (initiator-binding repeats) at 28 of 31 likely origins, vs. 1 for the reversed guide (control). (b) Integrated elements often encode the protein in primase's position, beside a short helicase (under 520 residues). Primase or the uncharacterized domain DUF6371 occurs at 0 of 60 loci with the protein and 121 of 244 without it (control), but at only 11 of 58 with another small gene in that position (two helicase families, not plotted).

**Limitations.** The absence of primase alone does not show replacement, because primase could be partly dispensable [7]. Most position-matched controls also lacked primase, so its absence at 40 loci encoding the protein in that position was not significant by lineage.

- **Data:** Carrier genome records (D1); Pfam protein families
- **Inputs:** 86 regions around Rep_3 initiator genes (56 with the protein, 30 without), 386 plasmids and other elements encoding the protein, and 493 helicase loci from three families (VapE, DUF5906, and DUF3987), from GenBank, RefSeq, public assemblies, and metagenome contigs. The test of shared descent used a possibly overlapping set of public short-helicase loci.
- **Method:** Initiators, primases, and plasmid helicases (AAA_22, AAA_24, or AAA_25) were identified with Pyrodigal and Pfam 39.0 (pyhmmer). Likely origins comprised iterons followed by an AT-rich region and were counted once per initiator group (90% identity). A custom program, blind to the presence of the protein, sought sites (a PAM followed by a match to 9 of the 10 guide nucleotides) on the initiator’s coding strand within 350 bp past the last iteron. Helicases of 250–519 residues were classed as short, and primases (including DUF6371) were counted if fused to the helicase or encoded within 2 kb of it. For the control of gene position, 302 of the 304 short-helicase loci were annotated again; another small gene was counted if the next gene on the helicase’s strand began within 400 nucleotides of its end, was complete, had at most 150 residues, and matched no primase or helicase family. For this control, helicases were grouped into lineages at 50% identity and compared by one-sided Fisher tests; the 60-residue and 100-nucleotide cutoffs and the test of lineages with the gene elsewhere were exploratory. The separate set comprised GTDB Bacteroidota genomes, which may overlap these loci, with helicases grouped at 90% identity. In the test of shared descent, helicases were grouped at 90% identity, and the primase count was compared with that expected from their length and family. The origin, strand, and primase expectations were specified in advance, although the strand pattern had been seen in a few plasmids. Iteron spacing, promoter-to-start distance, and two score cutoffs were exploratory.
- **Outputs:** Site presence and distance from the last iteron per origin, site strands per initiator class, and presence of primase or the protein per helicase locus and lineage.

## Validation

_None._

## Follow-ups

*If a small protein, often RNA-guided, replaces primase in some Bacteroidota mobile elements…*

### Q1. Do scarce priming sites make these elements replicate and mutate like mammalian mitochondrial DNA?

Giving up primase could change how an element’s whole genome is copied. Phage T7 primase starts Okazaki fragments at five-base sites [8], but chance matches to a ten-nucleotide guide are far rarer. In elements primed only at guide sites, long stretches of template would remain single-stranded and prone to damage, as in the strand-displacement replication thought to create mutation gradients [9] along mouse and human mitochondrial DNA. An answer could show whether distance from a guide site affects how fast genes mutate.

### Q2. Can the guide RNA write its own sequence into the DNA sites it primes?

A primer made by primase merely mirrors its template, whereas a primer with its own gene could carry new information into DNA. In HIV and SIV, for example, the primer-binding site can inherit its sequence from the tRNA primer [10]. Bacteria normally remove primers, but *Bacillus subtilis* DNA polymerase I can copy RNA into DNA [11], so a mutant guide occasionally left in the new strand could rewrite its site. The answer might reveal whether such copying helps guides and sites evolve together.

## Data sources

### D1. Carrier genome records

NCBI records of cultured *Arenibacter* and *Chryseobacterium* carriers, related elements, lake phages, and a guideless element

- [NZ_AUCB01000003.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_AUCB01000003.1)
- [NZ_FQYX01000030.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_FQYX01000030.1)
- [NZ_CAESCJ010000031.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CAESCJ010000031.1)
- [MWWJ01000056.1](https://www.ncbi.nlm.nih.gov/nuccore/MWWJ01000056.1)
- [MWWJ01001375.1](https://www.ncbi.nlm.nih.gov/nuccore/MWWJ01001375.1)
- [JBFDQP010001817.1](https://www.ncbi.nlm.nih.gov/nuccore/JBFDQP010001817.1)
- [JBFDFG010000196.1](https://www.ncbi.nlm.nih.gov/nuccore/JBFDFG010000196.1)
- [NZ_CP092099.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_CP092099.1)

### D2. JGI metagenome assemblies

Glacier-soil and lake metagenome assemblies containing a related element and a lake phage

- [3300039750](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300039750)
- [3300045081](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300045081)

### D3. Small-RNA libraries

Small-RNA reads on the RNA gene from *Chryseobacterium* sp. R1909 and environmental or host samples

- [SRR28640893](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28640893)
- [PRJNA694552](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA694552)
- [PRJNA723144](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA723144)
- [PRJNA977610](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA977610)
- [PRJEB21191](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB21191)
- [ERR2000494](https://www.ebi.ac.uk/ena/browser/view/ERR2000494)
- [ERR2000495](https://www.ebi.ac.uk/ena/browser/view/ERR2000495)
- [PRJNA431767](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA431767)
- [PRJNA752804](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA752804)
- [PRJNA401976](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA401976)

### D4. Stranded RNA libraries

Long-insert stranded RNA reads across the RNA gene and sites in cultured carriers

- [SRR28640894](https://www.ncbi.nlm.nih.gov/sra/?term=SRR28640894)
- [SRR10270512](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10270512)
- [PRJNA1278921](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1278921)

### D5. Protein structures

Predicted family members, a predicted structural neighbor, solved neighbors (including Dmd, AcrIF9, φ29 p56, and ribosomal protein LX), and two nicking initiators used as fold references

- [AF-A0A1W9SJ82-F1](https://alphafold.ebi.ac.uk/entry/A0A1W9SJ82)
- [A0A4R6IZX4](https://www.uniprot.org/uniprotkb/A0A4R6IZX4)
- [MBT34192.1](https://www.ncbi.nlm.nih.gov/protein/MBT34192.1)
- [5HY3](https://www.rcsb.org/structure/5HY3)
- [5I8J](https://www.rcsb.org/structure/5I8J)
- [7BB5](https://www.rcsb.org/structure/7BB5)
- [2LE2](https://www.rcsb.org/structure/2LE2)
- [2JXT](https://www.rcsb.org/structure/2JXT)
- [6SKF](https://www.rcsb.org/structure/6SKF)
- [4V9F](https://www.rcsb.org/structure/4V9F)
- [6WHI](https://www.rcsb.org/structure/6WHI)
- [4CIJ](https://www.rcsb.org/structure/4CIJ)
- [4CWC](https://www.rcsb.org/structure/4CWC)

## References

1. Yoon et al. 2026, Science. “A noncontiguous code for RNA-guided DNA recognition at the origin of CRISPR-Cas.” Described VIPR systems, in which a Vipr protein older than CRISPR-Cas uses repeat vrRNAs to recognize double-stranded DNA through a noncontiguous code, enabling programmable phage defense. [Link](https://doi.org/10.1126/science.aei0498)
2. Mohammad et al. 2007, The EMBO Journal. “*Tetrahymena* ORC contains a ribosomal RNA fragment that participates in rDNA origin recognition.” The study reported that the *Tetrahymena* origin recognition complex contains a ribosomal RNA fragment that participates in recognizing the rDNA replication origin. [Link](https://doi.org/10.1038/sj.emboj.7601919)
3. Kreuzer & Brister 2010, Virology Journal. “Initiation of bacteriophage T4 DNA replication and replication fork dynamics: a review in the Virology Journal series on bacteriophage T4 and its relatives.” Reviewed phage T4 origin initiation: middle-promoter transcripts at *oriF* form R-loops whose RNA primes leading-strand synthesis, whereas primase-mutant delays left primase-primed initiation at some origins possible. [Link](https://doi.org/10.1186/1743-422x-7-358)
4. Wetzel et al. 2020, mBio. “Protein-Mediated and RNA-Based Origins of Replication of Extrachromosomal Mycobacterial Prophages.” Most extrachromosomal cluster A mycobacteriophage prophages lacked *repA* and relied on a transcribed noncoding RNA region upstream of *parA*, necessary and sufficient for replication, likely initiating it. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7157519/)
5. Sugimoto et al. 2000, Biochemistry. “Thermodynamics−Structure Relationship of Single Mismatches in RNA/DNA Duplexes.” UV melting of 66 mismatched RNA/DNA duplexes showed rG·dT mismatches were by far the most stable, clearly exceeding rU·dG, with neighboring pairs slightly altering the order. [Link](https://doi.org/10.1021/bi000819p)
6. Kwong et al. 2017, Front Microbiol. “Replication of Staphylococcal Resistance Plasmids.” This review classed RepL (pSN2-family) initiators, small (about 18 kDa) helix-turn-helix proteins, among staphylococcal rolling-circle plasmid initiators, comprising 22% of sequenced *S. aureus* rolling-circle plasmids. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5703833/)
7. Úbeda et al. 2008, Molecular Microbiology. “SaPI mutations affecting replication and transfer and enabling autonomous replication in the absence of helper phage.” Deleting the primase homolog of the staphylococcal island SaPIbov1 reduced but did not eliminate its replication. [Link](https://doi.org/10.1111/j.1365-2958.2007.06027.x)
8. Kusakabe and Richardson 1997, Journal of Biological Chemistry. “Gene 4 DNA Primase of Bacteriophage T7 Mediates the Annealing and Extension of Ribo-oligonucleotides at Primase Recognition Sites.” Phage T7 primase made primers at five-base sites containing GTC, and all Okazaki fragments at a preformed replication fork began at one such sequence. [Link](https://doi.org/10.1074/jbc.272.19.12446)
9. Sanchez-Contreras et al. 2021, Nucleic Acids Research. “A replication-linked mutational gradient drives somatic mutation accumulation and influences germline polymorphisms and genome composition in mitochondrial DNA.” Somatic transition mutations in mouse and human mitochondrial DNA formed gradients delimited by the light-strand origin and the control region, supporting deamination-prone strand-displacement replication as their driver. [Link](https://doi.org/10.1093/nar/gkab901)
10. Berkhout and Das 2015, Retrovirology. “On the primer binding site mutation that appears and disappears during HIV and SIV replication.” A transient primer-binding site mutation in HIV and SIV was attributed to a variant tRNA primer, whose sequence viral progeny could inherit at that site. [Link](https://doi.org/10.1186/s12977-015-0201-5)
11. Lowder et al. 2025, bioRxiv (Cold Spring Harbor Laboratory). “DNA polymerase I is an efficient reverse transcriptase that mediates RNA-templated DNA repair synthesis.” Several bacterial DNA polymerase I enzymes, including that of *Bacillus subtilis*, had reverse transcriptase activity, and polymerase I traversed long stretches of RNA embedded in DNA. [Link](https://doi.org/10.64898/2025.12.22.696026)

## Related conjectures

- [272. Some array-less mycobacterial CRISPR systems may encode a guide RNA that targets their own plasmids](../../02-gene-editors/272-a-candidate-crispr-guide/conjecture.md)
- [201. Some archaeal mobile elements may encode guide RNAs that direct TasR to their empty insertion sites](../../02-gene-editors/201-archaeal-tasr-elements/conjecture.md)
- [307. Rep fused to a family A DNA polymerase may initiate rolling-circle replication of mobile elements](../../06-mobile-dna/307-predicted-reppolymerase-fusion/conjecture.md)
- [257. Many BEL/Pao retrotransposons may use RNA splicing to build their own reverse transcription primers](../../06-mobile-dna/257-self-priming-bel-pao-retrotransposons/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). A small protein and its guide RNA may replace primase in some Bacteroidota mobile elements (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/320

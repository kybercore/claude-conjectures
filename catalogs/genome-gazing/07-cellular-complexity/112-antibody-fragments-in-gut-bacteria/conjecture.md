---
id: 112
title: "Horse gut bacteria may use distinct DNA sequences to encode near-exact fragments of host antibodies"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Bacteria", "Vertebrates", "Horizontal transfer", "Immunity and defense", "Organelles and symbiosis", "Gut", "Horizontal gene transfer", "Microproteins", "Immunity", "Protein targeting", "Mammals", "Microbiology", "Molecular evolution", "molecular mimicry", "equid gut metagenome", "immunoglobulin A", "Uncultured gut bacteria of horses and kin, mostly Clostridia", "Microbes", "Proteins", "Evolution", "DNA reads", "Genomes", "Protein databases"]
related: [95, 9, 111, 137]
version: 3
released_at: "2026-12-17T16:20:00Z"
source: "https://conjectures.claude.com/genome-gazing/112"
---

# 112. Horse gut bacteria may use distinct DNA sequences to encode near-exact fragments of host antibodies

## Teaser

The predicted fragments match horse proteins exactly or nearly so, yet their genes mostly use different codons, which argues against contamination with horse DNA.

## Significance if true

Microbial mimicry of host proteins is known mainly from pathogens and often involves only a short motif. If the conjecture is correct, resident gut bacteria in horses would make and export longer, near-exact fragments of host proteins, including the gut’s main antibody, immunoglobulin A (IgA), and its transport receptor pIgR. In IgA-rich mucus, the exported fragments could act as decoys or signals. More broadly, antibody sequences in the gut would not always be made by the host.

## Summary

Parasites and gut bacteria can encode host-like sequences, from short peptides [1][2] to a secreted ubiquitin homolog [3][4]. Antibody-like bacterial sequences have also been reported, but without a test for contamination [5]. Gut metagenomes of horses and other equids now reveal small, apparently bacterial genes predicted to encode exact or near-exact fragments of horse proteins. These fragments chiefly match antibodies and the polymeric immunoglobulin receptor pIgR, and one fragment is identical to 32 residues of the commonest IgA allele in domestic horses (Fig. 1a). Yet taken together, the tested fragments share only 28% of their codons with the horse, no more than expected by chance, which argues against contamination with horse DNA. Moreover, both assemblies and raw reads show such fragments joined to a bacteriocin-type export signal. Uncultured equid gut bacteria may thus encode and export fragments of secreted horse gut proteins, above all antibodies and pIgR.

![A horse makes whole IgA and pIgR, while a gut bacterium carrying a small gene with mostly different codons may export matching fragments of them, above bar charts showing that predicted peptides match horse proteins more often than controls and that the fragments share the horse’s codons only at chance level.](figures/figure.svg)

**Fig. 1.** Horse gut bacteria may encode and export fragments of host antibodies and the polymeric immunoglobulin receptor (pIgR). (a) Apparently bacterial genes are predicted to encode an export signal joined to a fragment matching a horse protein, such as immunoglobulin A (IgA; 32 identical residues in one example) or pIgR (exact or near-exact match). Wavy lines mark shared sequence, solid outlines mark observations, and dashes mark proposals, including peptide export (dashed arrow). (b) Of 9,830 predicted bacterial peptides that follow an export signal in equid gut metagenomes, 45 match horse proteins, including 13 at universally conserved motifs. In the controls, the same peptides give 13–26 matches to proteins of other hosts and, with their residues shuffled, 3 matches to horse proteins. (c) At 697 residues identical to those in horse antibodies or pIgR, pooled fragment genes share 194 codons (28%) with the horse, compared with 204 expected by chance. By contrast, the contamination control (metagenome sequences classed as horse DNA) shares 90–100% of codons, which argues against contamination as the source of the fragment genes. Pale bar extensions in b and c show ranges.

## Outcome

_None._

## Evidence

### E1. Metagenome assemblies from equid guts contain small, apparently bacterial genes predicted to encode exact or near-exact fragments of secreted horse proteins, chiefly antibodies and pIgR.

Equid metagenome assemblies from 14 studies, mostly of gut samples, were searched for genes encoding a double-glycine leader, which directs the export of many bacteriocins and of the plant hormone mimic RaxX [6]. The peptide that follows each leader (the core) was then compared with horse proteins, and 45 of 9,830 cores matched (Fig. 1b). By contrast, reversed cores gave only 1 match and shuffled cores gave 3 (Fig. 2a). After horse DNA was excluded, cores also matched horse proteins more often than small leaderless genes did. Thirteen of the 45 matches were to universally conserved motifs, but the rest were to fragments of secreted proteins: antibody chains, the polymeric immunoglobulin receptor (pIgR), or apolipoprotein A-I (Fig. 2a). To test whether the resemblance is specific to equid proteins, fragments from a separate discovery search were also compared with the proteins of an outgroup, the black rhinoceros (Fig. 2b). The equid protein was the closer match in 30 of 31 gene lineages (groups of genes that share DNA sequence). Two comparisons with more species also favored equids, although another animal matched at least as well for a minority of fragments (19 of 87 in one comparison and 10 of 40 in the other). Most fragments are thus closest to equid proteins, but often by a narrow margin.

![A column of 45 core peptides that match horse proteins, mostly secreted ones such as antibodies and pIgR, towers over the reversed and shuffled controls (1 and 3), while a column over a horse gives the equid protein as the closer match in 30 of 31 lineages, with 0 for the black rhinoceros and 1 tie.](figures/ev-peptides-chart.svg)

**Fig. 2.** Apparently bacterial genes from equid guts are predicted to encode horse protein fragments. (a) Of 9,830 cores (peptides following an export leader), 45 matched horse proteins, compared with 1 reversed and 3 shuffled control cores. Thirteen matched universally conserved motifs, and 32 matched secreted proteins, namely antibodies, the polymeric immunoglobulin receptor (pIgR) or apolipoprotein A-I. (b) Among 31 gene lineages (groups of genes sharing DNA sequence) from a separate search, 30 encoded fragments closer to equid proteins than to those of the black rhinoceros, the outgroup control, and 1 matched both equally.

**Limitations.** The peptides could be pieces of abundant gut proteins rather than host mimics, because many matched microbial proteins. Matches to horse proteins exceeded matches to other hosts only 1.7- to 3.5-fold, not the expected 10-fold.

- **Data:** Equid gut genome bins (D4); Horse reference proteins (D3); Equid and rhinoceros genomes (D2)
- **Inputs:** 9,830 cores from 51 equid assemblies (28 Gb, 14 studies), of which 38 were from feces, gut contents, or anal swabs and 13 from skin, mouth, nasopharynx, serum, or placenta (26 cores found only there, none matching), and a separate set of 6,053 cores from the wider gene family. Proteomes of equids and other hosts. For the outgroup comparison, translated regions of three horse genomes (best of GCF_041296265.1, GCA_002863925.1, and Przewalski’s horse GCF_037783145.1), including pIgR (NP_001271468.2) and apolipoprotein A-I (XP_005611649.1), and the black rhinoceros genome (GCF_020826845.1). For comparisons among equids, gut runs from horses (including SRR25429142 and SRR25429144), donkeys, zebras, and wild asses. To identify the commonest IgA allele, raw genome reads of 60 domestic horses from 16 projects (PRJEB14779, PRJEB36380, PRJEB88483, PRJEB88789, PRJEB13863, PRJNA168142, PRJNA306677, PRJNA414341, PRJNA526073, PRJNA515160, PRJNA641243, PRJNA780752, PRJNA993255, PRJNA1005486, PRJNA1099933, PRJNA1127268).
- **Method:** Custom programs compared the 9,830 cores and their controls with the horse proteome, and export was inferred from the leader. The outgroup comparison used lineages from a separate discovery search, and the wider comparisons covered about 90 animals (87 fragments) and nine other mammals (40 fragments). To test abundance, matches from the discovery search were compared with spectrum counts from human gut fluid, and matches to whole equid proteomes were compared with the hindgut expression of genes with a signal peptide. The threefold enrichment threshold and the test for host residues in six fragments were specified in advance. The choice of gene family (in which 334 of 6,053 cores matched other proteins) and the exclusion of horse DNA were exploratory.
- **Outputs:** Horse protein matches per 9,830 cores or control sequences, the length and amino acid identity of each fragment, and the best ungapped alignment scores against equid and rhinoceros proteins for each lineage.

### E2. Raw reads from four laboratories argue against chimeric assembly of these genes, which recur mostly in equid samples.

Because an assembly can join unrelated sequences, unassembled reads were searched for the junction between a putative export leader and a horse-matching fragment. In 11 sequencing runs, 75 reads spanned such a junction, showing that both parts are encoded on the same DNA molecule. In principle, this DNA could still be a contaminant, like the human DNA that occurs in many assemblies [7] and has produced spurious bacterial proteins [8]. However, the 75 reads did not share any 25-nucleotide sequence with the horse genome. Nor did the genes resemble laboratory constructs, as they lacked five features of synthetic libraries, including adapters and optimized codons. Moreover, junctions recurred in each of six runs from horse manure but were not found in horse serum, horse placenta, or 12 horse-free control runs. The fragments also recurred in an independent survey of 42 equid gut metagenomes chosen by metadata alone. After DNA identical to the horse reference genome was excluded, 35 of these metagenomes still encoded exact 12-residue stretches of horse IgA, pIgR, or antibody lambda light chain. Together, these results argue against contamination with either horse DNA or synthetic DNA.

**Limitations.** DNA reads alone do not show that bacteria produce or export these fragments. Horse-matching fragments occurred in at least eight samples recorded as nonequid, mostly from rhinoceroses and elephants, although fewer than two were expected.

- **Data:** Equid gut metagenomes (D1); Equid and rhinoceros genomes (D2)
- **Inputs:** Raw reads from 11 runs of four laboratories and from six horse manure runs of 2026. As controls, 12 horse-free runs (513 million reads) and horse serum and placenta (385 million reads). For other animals, 25 black rhinoceros runs (PRJNA532626), 4 zoo elephant runs (PRJNA910109: SRR22576105, SRR22576120, SRR22576131, SRR22576132), and hippopotamus (ERR4083776), zebra (ERR4083928), and sheep (ERR13925487) runs. For the independent survey, 42 equid gut runs (23 BioProjects), with 19 fecal and 5 saliva runs from other zoo animals. For a separate count, 27 equid runs, mostly chosen for containing the genes, and 12 runs from other animals. Samples from the main horse study (PRJEB47977), and the horse genome.
- **Method:** Junction reads were identified by k-mer search, and every 25-mer in these reads and their mates was sought in the horse genome. The five features of synthetic libraries were fixed lengths, even tiling, adapters, optimized codons, and two tryptic ends. The host of the main horse study was inferred from another publication and from horse mitochondrial DNA. The independent survey searched reads in all six frames with a separate custom program and excluded one frequent peptide that belongs to an unrelated protein. The exclusions of this peptide and of the saliva samples were exploratory, whereas the thresholds for manure runs (at least four positive) and non-equid samples were specified in advance.
- **Outputs:** Counts of junction reads for each gene and run, of positive runs in each sample set, and of 25-mers shared with the horse genome.

### E3. Pooled codon comparisons show that the fragments share the horse’s codons only at chance level, arguing against contamination with horse DNA.

The fragments were compared with the horse’s genes codon by codon, because contaminating or recently captured horse DNA would retain the same synonymous codons. The comparison covered 40 gene lineages (groups of genes that share DNA sequence) from equid gut contigs. These lineages encoded fragments of IgA, pIgR, or the antibody lambda constant region, and most matched at least 14 horse residues exactly. Yet of 697 matching residues, only 194 (28%) had the same codon as in the horse (Figs. 1c, 3). This count lies within the 95% range expected by chance (181–226 codons), and a separate analysis also found chance-level identity. After Holm correction for multiple testing, individual lineages did not exceed chance either. Their codon identity was at most 64% (67% in one contig), compared with 90–100% in contig sequences classed as horse DNA (Fig. 3). These results argue against both contamination and recent capture.

![The bar for pooled fragments ends at 28% codon identity with the horse, inside the range expected by chance, a dot marks the highest single lineage at 64%, and the bar for horse DNA reaches 90–100%.](figures/ev-codons-chart.svg)

**Fig. 3.** Pooled gene fragments from equid gut contigs share the horse’s codons only at chance level, arguing against contamination. The upper bar pools 40 lineages (groups of genes sharing DNA sequence). Of 697 amino acids matching horse antibodies or the polymeric immunoglobulin receptor, 194 (28%) had the horse’s codon, within the 95% range expected from GC-matched codon frequencies (181–226, dashed box). The dot marks the highest codon identity of any lineage (64%, 9 of 14), which did not significantly exceed chance after Holm correction. The lower bar shows the contamination control, contig sequences classed as horse DNA, whose codon identity was 90–100%.

**Limitations.** The fragments could still descend from horse DNA, because old copies would also show chance-level codon identity. Five short fragments did have horse-like codons, and two IgA lineages together exceeded chance (uncorrected *P* = 0.018).

- **Data:** Equid gut metagenomes (D1); Equid and rhinoceros genomes (D2); Human transcripts (D5)
- **Inputs:** Contigs from 543 equid gut runs (182 positive, from 15 projects; 41 further runs searched were excluded or were not from equid guts), 150 genes from the discovery search, and, for the GC-matched null model, 286 cores without a protein match. Genomes of horse (GCF_041296265.1, GCA_002863925.1), Przewalski’s horse (GCF_037783145.1), donkey (GCA_016077325.2), zebra (GCF_021613505.1), and black rhinoceros (GCF_020826845.1). Human GENCODE v44 transcripts.
- **Method:** Contigs (Logan v1.2) were searched with protein k-mers for ungapped matches of at least 12 of 16 residues, or 14 overall. Matches were grouped into lineages if their DNA shared a 15-mer within the fragment. An overlapping set of genes from the discovery search was analyzed separately. Sequences at least 90% identical to horse or human sequences over 60 nucleotides were classed post hoc as animal DNA. Codons were compared at identical residues other than methionine and tryptophan, with each lineage counted once. The GC-matched null model used codon frequencies of the unmatched cores, and power was estimated from simulated copies. The codon test was specified in advance, whereas the analysis of the two IgA lineages was exploratory.
- **Outputs:** Observed and expected numbers of matching codons, for each lineage and pooled, and detection power at each level of synonymous divergence.

### E4. Genomic context and allele variation leave open whether the fragments arose de novo or through an old capture of host sequence.

Three routes of origin were examined for 35 families of horse-matching genes. Two of these routes would create the fragments de novo, as can occur for other host-like peptides [9]. In the first, a diversity-generating retroelement would hypermutate a gene by reverse transcribing a nearby template, and selection would follow. However, the expected templates and reverse transcriptase genes were not found near the 12 families that could be assessed. In the second route, stepwise selection would build each fragment through intermediates that only partly match the horse protein. This route has only partial support for the horse fragments, because their alleles clustered around a nearly complete match and no complete series was found, although changes at positions where equids have several alleles reached another equid allele about twice as often as expected (14 compared with 7.2), partly because these positions tolerate change. The third route is capture from the host, as proposed for genes of a coral symbiont [10]. Chance-level codon identity argues against a recent capture, and an old one would require strong purifying selection to preserve the amino acids while synonymous substitutions replaced the horse’s codons. Such long-term selection was neither shown nor ruled out by the few variants in nine gene lineages (ratio of nonsynonymous to synonymous polymorphism, pN/pS, 0.43; interval 0.15–1.24). The data thus do not demonstrate any of the three routes.

**Limitations.** Short contigs and limited search sensitivity could have hidden a de novo origin. Missing horse codons do not exclude capture, because related genes capture bacterial DNA yet rarely keep donor codons (3 of about 175 fragments).

- **Data:** Equid gut metagenomes (D1); Equid and rhinoceros genomes (D2)
- **Inputs:** Thirty-five families of related horse-matching genes from equid gut metagenomes, of which 34 (184 alleles) were compared with horse DNA and 12 (24 loci, 0.3 Mb) lay on contigs of at least 5 kb. For changes between alleles, fragment genes from contigs or raw reads of about 3,200 equid gut metagenome runs and host alleles from 707 equid genome runs. Raw reads from 944 horse gut runs.
- **Method:** The routes were examined in different gene sets. Templates and reverse transcriptase genes were sought within 20 kb of each locus, and the codons of each allele were compared with the horse’s. The ratio of nonsynonymous to synonymous polymorphism (pN/pS) was estimated, with an exact interval, from raw-read pileups of nine gene lineages (10 nonsynonymous and 9 synonymous variants). The predictions of horse-like codons and of templates near at least five lineages were specified in advance for the 40 gene lineages of the codon comparison and then applied to the families. The comparison with known templates was exploratory. In another exploratory analysis, changes between genes differing at no more than three other codons, each form in at least two runs, were counted once per lineage, position and residue pair and compared with the substitution spectrum of unmatched cores.
- **Outputs:** Templates and reverse transcriptase genes near each family, the codon identity of each allele to the horse, and pN/pS.

## Validation

_None._

## Follow-ups

*If horse gut bacteria encode and export fragments of host antibodies and of the receptor pIgR…*

### Q1. Do the fragments act as bacterial pheromones whose receptors also detect digested horse IgA or pIgR?

A host-like pheromone would let bacteria sense one another and their host through a single receptor. The fragments’ double-glycine export motif also occurs in a *Streptococcus pneumoniae* pheromone precursor [11], and group A *Streptococcus* can sense a short piece of a human peptide [12]. If a bacterial receptor first evolved to detect digested IgA, pheromones selected to fit it could come to resemble IgA without gene transfer. An answer might show whether host mimicry can serve communication among bacteria rather than immune evasion.

### Q2. Does the same bacterial fragment calm or provoke T cells, depending on the horse’s IgA alleles?

Inherited differences in what counts as self could make individuals respond differently to one gut bacterium. Certain IgG peptides can activate human regulatory T cells [13], which calm immunity, whereas in a mouse model, gut *Bacteroides* peptides resembling heart myosin prime self-reactive T cells [14]. One fragment matches 32 residues of domestic horses’ commonest IgA allele, so horses with that sequence might tolerate it while others react. An answer could reveal whether immunity against imperfect copies keeps the mimicry so close.

## Data sources

### D1. Equid gut metagenomes

Public gut metagenome runs of horses, Przewalski’s horses, donkeys, onagers, and zebras

- [PRJEB47977](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB47977)
- [PRJEB73511](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB73511)
- [PRJNA1535545](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1535545)
- [ERR4083928](https://www.ebi.ac.uk/ena/browser/view/ERR4083928)
- [ERR6929699](https://www.ebi.ac.uk/ena/browser/view/ERR6929699)

### D2. Equid and rhinoceros genomes

Genome assemblies of horse, Przewalski’s horse, donkey, zebra, and black rhinoceros

- [GCF_041296265.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041296265.1/)
- [GCA_002863925.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002863925.1/)
- [GCF_037783145.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_037783145.1/)
- [GCA_016077325.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_016077325.2/)
- [GCF_021613505.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_021613505.1/)
- [GCF_020826845.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_020826845.1/)

### D3. Horse reference proteins

Horse pIgR, J chain, ApoA-I, albumin, transferrin, and pancreatic lipase proteins

- [NP_001271468.2](https://www.ncbi.nlm.nih.gov/protein/NP_001271468.2)
- [XP_014594899.3](https://www.ncbi.nlm.nih.gov/protein/XP_014594899.3)
- [NP_001271464.1](https://www.ncbi.nlm.nih.gov/protein/NP_001271464.1)
- [XP_005611649.1](https://www.ncbi.nlm.nih.gov/protein/XP_005611649.1)
- [NP_001075972.2](https://www.ncbi.nlm.nih.gov/protein/NP_001075972.2)
- [NP_001075415.2](https://www.ncbi.nlm.nih.gov/protein/NP_001075415.2)
- [NP_001157421.1](https://www.ncbi.nlm.nih.gov/protein/NP_001157421.1)

### D4. Equid gut genome bins

Genome bins of *Darwinimomas* and *Crickella* from equid gut metagenomes

- [GCA_045600945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045600945.1/)
- [GCA_045639825.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_045639825.1/)

### D5. Human transcripts

GENCODE v44 human transcripts used to flag animal DNA

## References

1. Ludin et al. 2011, PLoS ONE. “Genome-Wide Identification of Molecular Mimicry Candidates in Parasites.” Parasite 14-mers fully identical to human proteins were found in *Brugia malayi* (4), *Cryptosporidium parvum* (1), *Plasmodium falciparum* (13), and *Schistosoma mansoni* (15), none from scrambled controls. [Link](https://doi.org/10.1371/journal.pone.0017546)
2. Negi et al. 2017, PLoS ONE. “Gut bacterial peptides with autoimmunity potential as environmental trigger for late onset complex diseases: In–silico study.” A computational search of gut bacterial proteins found many short peptides identical to human ones and predicted to bind HLA class II. [Link](https://doi.org/10.1371/journal.pone.0180518)
3. Patrick et al. 2011, Microbiology. “A unique homologue of the eukaryotic protein-modifier ubiquitin present in the bacterium *Bacteroides fragilis*, a predominant resident of the human gastrointestinal tract.” *Bacteroides fragilis* carried *ubb*, encoding a protein 63% identical to human ubiquitin, closest to an entomopoxvirus gene, suggesting inter-kingdom horizontal transfer. [Link](https://doi.org/10.1099/mic.0.049940-0)
4. Chatzidaki-Livanis et al. 2017, mBio. “Gut Symbiont *Bacteroides fragilis* Secretes a Eukaryotic-Like Ubiquitin Protein That Mediates Intraspecies Antagonism.” *Bacteroides fragilis* secreted a ubiquitin homolog (BfUbb), 84% similar to human ubiquitin with a signal peptide, whose mature 76-residue protein inhibited the growth of susceptible *B. fragilis* strains. [Link](https://doi.org/10.1128/mbio.01902-17)
5. Pachón-Suárez et al. 2025, JMIR Bioinformatics and Biotechnology. “Immunogenicity of Adalimumab in Bacterial Molecular Mimicry: In Silico Analysis.” Bacterial database immunoglobulin-domain proteins matching adalimumab’s light chain (up to 94% identity in *Escherichia coli*) were interpreted as molecular mimicry, based solely on in silico analyses. [Link](https://doi.org/10.2196/83872)
6. Luu et al. 2019, Proceedings of the National Academy of Sciences. “Biosynthesis and secretion of the microbial sulfated peptide RaxX and binding to the rice XA21 immune receptor.” The *Xanthomonas* sulfated peptide RaxX was cleaved at a Gly-Gly motif and secreted by RaxB, acting as a host peptide hormone mimic binding rice XA21. [Link](https://doi.org/10.1073/pnas.1818275116)
7. Kryukov & Imanishi 2016, PLoS ONE. “Human Contamination in Public Genome Assemblies.” Human-derived, primate-specific fragments were found in 154 of 45,735 non-primate assemblies, including *Plasmodium gaboni* (>2% of assembly), and were interpreted as contamination rather than conservation. [Link](https://doi.org/10.1371/journal.pone.0162424)
8. Breitwieser et al. 2019, Genome Research. “Human contamination in bacterial genomes has created thousands of spurious proteins.” Human sequence contaminated 2250 RefSeq bacterial and archaeal genomes, mostly in small draft contigs, creating 3437 spurious protein entries that propagated across genomes. [Link](https://doi.org/10.1101/gr.245373.118)
9. Koch et al. 2025, Trends in Biochemical Sciences. “Molecular mimicry: ecology, evolution, and applications of doppelgänger peptides.” Doppelgänger peptides mimicking target hormones arose in venomous animals, parasites, and pathogens, often from hormone precursors via gene duplication or *de novo*, with imperfect mimicry. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12962067/)
10. Ide et al. 2022, Microbiome. “Targeted single-cell genomics reveals novel host adaptation strategies of the symbiotic bacteria Endozoicomonas in Acropora tenuis coral.” Coral-associated *Endozoicomonas* carried intronless copies of intron-containing host genes (ephrin ligand, survivin), suggesting host-to-bacterium transfer possibly via host mRNA. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC9743535/)
11. Håvarstein et al. 1995, Proceedings of the National Academy of Sciences. “An unmodified heptadecapeptide pheromone induces competence for genetic transformation in Streptococcus pneumoniae.” A 17-residue pheromone induced competence for genetic transformation in *Streptococcus pneumoniae*, and its precursor contained the double-glycine processing site found in bacteriocins. [Link](https://doi.org/10.1073/pnas.92.24.11140)
12. Velarde et al. 2014, Journal of Biological Chemistry. “The Human Antimicrobial Peptide LL-37 Binds Directly to CsrS, a Sensor Histidine Kinase of Group A Streptococcus, to Activate Expression of Virulence Factors.” The human antimicrobial peptide LL-37 bound the sensor kinase CsrS of group A *Streptococcus*, and a ten-residue fragment of LL-37 retained the ability to signal. [Link](https://doi.org/10.1074/jbc.m114.605394)
13. Groot et al. 2013, Clinical and Developmental Immunology. “Tregitope Peptides: The Active Pharmaceutical Ingredient of IVIG?” Certain peptides from the heavy and light chains of IgG activated regulatory T cells when added to human blood cells ex vivo. [Link](https://doi.org/10.1155/2013/493138)
14. Gil-Cruz et al. 2019, Science. “Microbiota-derived peptide mimics drive lethal inflammatory cardiomyopathy.” In a mouse model of myocarditis, helper T cells reactive to cardiac myosin were initially primed by mimic peptides from commensal gut *Bacteroides*. [Link](https://doi.org/10.1126/science.aav3487)

## Related conjectures

- [95. A diversity-generating retroelement in equid gut bacteria may rewrite entire peptide cores behind a conserved leader](../../05-genome-rearrangement/095-retroelement-randomized-peptides/conjecture.md)
- [9. A mouse gut bacterium may vary a surface protein by accurately copying dozens of stored templates](../../05-genome-rearrangement/009-stored-templates-for-one-gene/conjecture.md)
- [111. Common hippos may make heavy-chain-only IgG antibodies that evolved independently of those in camelids](../../08-animals-and-humans/111-hippo-heavy-chain-only-antibodies/conjecture.md)
- [137. Repeat proteins of some Asgard archaea may recognize short peptides encoded by neighboring genes](../../07-cellular-complexity/137-archaeal-peptide-and-repeat-protein-gene-pairs/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Horse gut bacteria may use distinct DNA sequences to encode near-exact fragments of host antibodies (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/112

---
id: 293
title: "Eukaryote-like tubulins of a marine bacterium may fold without the chaperonin CCT"
status: "conjecture"
being_tested: true
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Bacteria", "Horizontal transfer", "Protein structure", "Organelles and symbiosis", "Marine", "Gene transfer", "Protein folds", "Symbiosis", "Cell biology", "Microbial genomics", "Tubulin", "Protein folding", "Horizontal gene transfer", "A marine Opitutales bacterium, probably an epixenosome", "Microbes", "Proteins", "Evolution", "DNA reads", "Genomes", "RNA reads", "Protein databases", "Structures"]
related: [270, 279, 315, 181]
version: 3
released_at: "2026-12-17T16:21:57Z"
source: "https://conjectures.claude.com/genome-gazing/293"
---

# 293. Eukaryote-like tubulins of a marine bacterium may fold without the chaperonin CCT

## Teaser

The predicted β-tubulin is 91% identical to an animal homolog, yet genes for the eukaryotic tubulin-folding machinery were not found in the bacterium’s draft genome.

## Significance if true

Eukaryotic cells build microtubules from α- and β-tubulin, which depend on the chaperonin CCT to fold. A few bacteria and archaea have tubulins that fold without CCT, but these proteins are only distant relatives of the eukaryotic pair. The tubulins of one marine bacterium are far closer relatives. If the conjecture is correct, they too would fold and dimerize without the chaperonin. A protein could thus become independent of its usual chaperone while keeping most of its sequence.

## Summary

Eukaryotic tubulins require not only the chaperonin CCT but also five cofactors that assemble them into dimers [1]. This machinery is characteristic of eukaryotes, yet partial genomes of the bacterium *Beggiatoa* contain eukaryote-like tubulin genes [2]. A meeting abstract also reported that an epixenosome, a bacterial symbiont of ciliates [3], has two such genes but lacks known tubulin chaperones [4]. Metagenomes and metatranscriptomes of marine biofilms now show that a bacterium of the order Opitutales, probably itself an epixenosome, carries and transcribes adjacent α- and β-tubulin genes (Fig. 1a). The predicted β-tubulin is 91% identical to its closest animal homolog (Fig. 1b), and its few differences from eukaryotic β-tubulins lie mainly at buried residues and the dimer interface. Such a well-conserved tubulin would normally need CCT and the cofactors, but genes for these chaperones were not found in the bacterium’s draft genome. The two eukaryote-like tubulins may thus fold and dimerize without CCT.

![Eukaryotic α- and β-tubulin pass through the chaperonin CCT and five cofactors to form a dimer, whereas a dashed arrow takes the tubulins of an Opitutales bacterium past both, above bar charts showing their 91% and 77% identity to animal tubulins and a draft genome in which most marker genes, but no CCT or cofactor genes, were found.](figures/figure.svg)

**Fig. 1.** A marine Opitutales bacterium encodes eukaryote-like tubulins that may fold and dimerize without the chaperonin CCT. (a) In eukaryotes, CCT folds α- and β-tubulin, and five cofactors assemble them into dimers. The bacterium transcribes both tubulin genes. Solid lines mark observed components and steps, and dashed lines mark those proposed or not found. (b) The predicted Opitutales β- and α-tubulins (443 and 448 residues) share 91% and 77% amino acid identity, respectively, with their closest animal homologs. By comparison, two tubulin pairs known to fold without CCT (*Prosthecobacter* BtubA/B and a pair from Asgard archaea) share at most 43% with eukaryotic tubulins. (c) Searches of the Opitutales draft genome found no genes for CCT or the five cofactors but recovered 76 of 86 completeness markers (88%), single-copy genes that serve as a control for how much of the genome was assembled.

## Outcome

**Being tested** *by* Johns Hopkins University

## Evidence

### E1. Marine biofilm metagenomes reveal genes for eukaryote-like α- and β-tubulins in an Opitutales bacterium, probably an epixenosome.

A reanalysis of metagenomes from Hong Kong biofilms [5] found the two genes in tandem, 56 bp apart, on a 14.6-kb contig. Both lacked the introns typical of eukaryotes and were surrounded by bacterial genes. One of these, the 23S rRNA gene of an Opitutales bacterium, lay 5 kb away, and the locus also included a 145-bp mobile repeat characteristic of this organism. The same gene order was recovered in assemblies from two sequencing runs and was supported by the raw reads. When reads from five libraries were combined, every position between the 23S rRNA and α-tubulin genes was spanned by at least six read pairs, nearly as many as in control genes. Together, these results indicate that the tubulin genes belong to a bacterium and not to a eukaryote in the biofilm. To classify this bacterium further, the contigs binned with the tubulin locus were examined for 16S rRNA genes. The only intact Opitutales 16S gene among them was 98.4% identical to that of epixenosomes, but at most 89.1% identical to those of sequenced Opitutales genomes. The bacterium thus probably belongs to the epixenosomes, which live on the ciliate *Euplotidium* and contain microtubule-like tubules 22 nm wide [3].

**Limitations.** Eukaryotic tubulin genes, abundant in these biofilms, could have been misassembled onto a bacterial contig, although read pairs suggest otherwise. The two original runs are labeled as whole-genome amplified, and three of eight contigs had a false junction.

- **Data:** NCBI SRA; ENA (D4); GTDB
- **Inputs:** Reads and assemblies from 12 metagenomes of Hong Kong biofilms (PRJNA438384) [5], reads from a second study in Hong Kong, the 16S rRNA gene of epixenosomes (ENA Y19169), and reference rRNA genes from the Genome Taxonomy Database (GTDB, release 232).
- **Method:** The gene pair was found by screening the tubulins annotated in public metagenome assemblies for GTP-site substitutions known from other bacterial α-tubulins. The flanking genes were then identified, and their order was compared among four assemblies built from two sequencing runs. Reads were mapped by exact matching of 24-mers, and spanning pairs were counted at every tenth position, allowing spans of 60–1,000 nucleotides. The rRNA genes were compared by Smith-Waterman alignment.
- **Outputs:** A map of the tubulin locus, numbers of spanning read pairs, and rRNA sequence identities.

### E2. Metatranscriptomes show that both tubulin genes are transcribed in biofilms from the same waters.

Five years after the metagenome samples were collected, two other projects sampled Hong Kong biofilms, and their data contained transcripts of both genes. Four RNA libraries each had 7–25 α-tubulin reads, as well as β-tubulin reads. Such reads were almost absent from the DNA libraries of the same projects, which argues against carryover of DNA into the RNA samples. Fragments of both transcripts were also found far from Hong Kong, in RNA-seq data from Auckland. The α-tubulin fragment shared 56 of its 61 predicted residues with the Hong Kong protein, but at most 44 with any of 230 other α-tubulins. Moreover, the Auckland data included a 16S rRNA with 99.85% identity to the published sequence from epixenosomes. A related bacterium at this distant site therefore appears to transcribe both genes as well.

**Limitations.** Transcription alone does not show that the genes yield folded, functional tubulin, and neither protein has been detected. Transcripts were found inconsistently outside Hong Kong, with α-tubulin reads missing from most Auckland runs.

- **Data:** NCBI SRA; α-tubulin sequences
- **Inputs:** RNA and DNA sequencing runs from two projects on Hong Kong biofilms (PRJNA870680 and PRJNA858609), RNA-seq runs from Auckland and the Mediterranean, and the sequences of the two tubulin genes and of 230 other α-tubulins.
- **Method:** k-mers from the bacterium’s genes were used to search public sequencing runs, and reads with exact matches were aligned with the tubulin and rRNA genes. The Auckland α-tubulin fragment was translated and compared with the Hong Kong protein and the other α-tubulins.
- **Outputs:** Counts of tubulin reads in each library, rRNA sequence identities, and an alignment covering residues 277–337 of α-tubulin.

### E3. Searches of the bacterium’s draft genome did not find genes for the chaperonin CCT or the cofactors on which eukaryotic tubulins depend.

The draft genome, obtained by binning contigs from the biofilm metagenomes, spanned 2.34 Mb and contained 2,669 genes and gene fragments. These included 76 of the 86 single-copy marker genes used to assess completeness, none of them duplicated. Domain annotation of the predicted proteins identified the bacterial chaperonin GroEL and its co-chaperonin GroES, but did not detect CCT, the co-chaperone prefoldin, or any of the tubulin cofactors (Fig. 1c). Genes for cofactors C, D, and E were likewise not found in the annotations of 1,128 other Opitutales genomes. To fold inside this bacterium, the two tubulins would therefore have to be independent of the machinery that eukaryotes use.

**Limitations.** The tubulins could instead be exported and folded by a eukaryote’s CCT, because the bacterium encodes an injection system. The draft genome lacks about one in nine marker genes and could miss a single chaperone gene.

- **Data:** NCBI SRA; Pfam 39 (D8); Opitutales genome annotations
- **Inputs:** Eight assemblies from four sequencing runs of Hong Kong biofilms, reads from 12 DNA runs, the Pfam 39 database, and gene annotations for 1,128 other Opitutales genomes in GTDB release 232.
- **Method:** Overlapping contigs were joined and then binned by read depth and sequence composition, and single-copy marker genes were counted to assess completeness. Pfam annotations of the predicted proteins were searched for the chaperonin, prefoldin, and tubulin cofactor families.
- **Outputs:** A draft genome, with counts of its marker genes and a list of its chaperone genes.

### E4. Sequence comparisons show that the β-tubulin nevertheless remains close to its eukaryotic counterparts, differing mainly at buried residues and at the dimer interface.

The predicted β-tubulin shared 91% identity with its closest animal homologs, and the α-tubulin shared 77% with a divergent homolog from the hydrozoan *Hydractinia*. By comparison, *Prosthecobacter* BtubA/B [6] and a characterized pair from Asgard archaea [7] share at most 43% with eukaryotic tubulins (Fig. 1b). In a phylogeny, the α-tubulin grouped with the hydrozoan lineage, suggesting an animal origin. The β-tubulin gene showed evidence of purifying selection, with copies from five sequencing runs differing by 102 synonymous but only 20 nonsynonymous substitutions, although these copies could come from other organisms. The protein was likewise well conserved, retaining all 21 residues of the taxol pocket (Fig. 2a) and at least 52 of the 53 that form microtubule lattice contacts. Overall, it differed from the eukaryotic consensus at only 27 of 396 positions. These changes were mostly internal, with 24 of the 27 positions at least partly buried or in contact with α-tubulin (Fig. 2b). Four of the changes made buried polar positions more hydrophobic, and all four recur in a group of tubulins that other bacteria acquired independently. The dimer’s two GTP sites were separately compared with those of cattle tubulin. Substitutions were found at 9 of the 24 residues enclosing the GTP of α-tubulin, but at none of the 21 around the exchangeable nucleotide of β-tubulin. These internal changes could have made the β-tubulin independent of the cofactors that assemble the dimer [1], and perhaps of CCT.

![(a) Dots on solved cattle tubulin mark the candidate β-tubulin’s changes, which lie outside taxol’s pocket, shown enlarged. (b) One bar shows that only 27 of 396 positions in the Opitutales β-tubulin differ from the eukaryotic consensus, and a second bar enlarges those 27 to show that 24 are at least partly buried or at the dimer interface.](figures/ev-residues-chart.svg)

**Fig. 2.** The predicted β-tubulin of the Opitutales bacterium differs little from the eukaryotic β-tubulin consensus, and its changes are mostly internal. (a) Orange dots mark 26 of the candidate’s 27 changed positions on solved cattle tubulin (gray, PDB 1JFF) with taxol (yellow sticks). The last lies in the unresolved tail. All 21 residues that contact taxol (yellow in the enlarged pocket) are unchanged. No structure of the candidate has been solved. (b) The upper bar shows that, of 396 amino acid positions compared, 369 (93%) match the consensus and 27 (7%) differ. The lower bar enlarges these 27 changed positions, of which 24 (89%) are buried (at least partly enclosed within the protein) or at the dimer interface (in contact with α-tubulin), whereas 3 (11%) lie elsewhere.

**Limitations.** Internal sequence changes alone do not show that the β-tubulin folds without eukaryotic chaperones. Its CCT-contacting residues are more conserved than the rest of the protein (94% vs. 87%), predicting continued dependence on CCT.

- **Data:** NCBI RefSeq (D9); EukProt v3 (D10); Protein Data Bank (D11)
- **Inputs:** The predicted α- and β-tubulins (448 and 443 residues), copies of the β-tubulin gene on seven contigs from five runs, 205 α-tubulins, 80 eukaryotic β-tubulins, proteins in RefSeq and EukProt v3, and solved tubulin structures in the Protein Data Bank.
- **Method:** Both proteins were aligned with their closest database matches, and the β-tubulin was also compared with the eukaryotic consensus. Residues were classified by their burial and by their contacts with GTP, drugs, other tubulin subunits, CCT, or the cofactors. Copies of the β-tubulin gene that lay directly downstream of an α-tubulin gene were used to count synonymous and nonsynonymous substitutions. The position of the α-tubulin in a maximum-likelihood tree was tested against trees constrained to place it elsewhere.
- **Outputs:** Amino acid identities, numbers of retained and changed residues by structural class, substitution counts, and a phylogeny of α-tubulins.

## Validation

_None._

## Follow-ups

*If eukaryote-like tubulins of a marine Opitutales bacterium fold without the chaperonin CCT…*

### Q1. Do the substitutions found in this bacterial tubulin make microtubules shrink more slowly?

If tubulin can fold without CCT, the puzzle becomes why eukaryotes keep a version that cannot. One reason may be flexibility: in eukaryotic tubulin, a buried mutation greatly slowed microtubule shrinking [8] by suppressing a shape change. The Opitutales β-tubulin’s mostly internal substitutions might trade such flexibility for easier folding, although the more divergent *Prosthecobacter* tubulins fold unaided and build dynamic miniature microtubules [9]. Slower shrinking could mean that dependence on CCT is the price of full-sized microtubules that disassemble quickly.

### Q2. Has the bacterial dimer loosened its hold on the GTP that eukaryotic tubulin traps between subunits?

Tubulin’s move into a bacterium offers a natural test of which conserved features are dispensable. In eukaryotic tubulin, magnesium at the trapped GTP stabilizes the dimer [10], and an assembly cofactor binds nearby [11]. The Opitutales pair, apparently lacking cofactors, has changed 9 of 24 residues around this GTP and might resemble chaperone-independent *Prosthecobacter* tubulins, which dimerize weakly yet polymerize [12]. An answer could show whether trapping GTP is essential to microtubules or a byproduct of how eukaryotes assemble dimers.

## Data sources

### D1. NCBI SRA, biofilm metagenomes

Reads and assemblies of twelve Hong Kong marine biofilms

- [PRJNA438384](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA438384)
- [SRR6854709](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854709)
- [SRR6854710](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854710)
- [SRR6854711](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854711)
- [SRR6854712](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854712)
- [SRR6854713](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854713)
- [SRR6854714](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854714)
- [SRR6854715](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854715)
- [SRR6854716](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854716)
- [SRR6854717](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854717)
- [SRR6854719](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854719)
- [SRR6854720](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854720)
- [SRR6854721](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6854721)

### D2. NCBI SRA, later Hong Kong studies

Further DNA and RNA sequencing runs from Hong Kong

- [PRJNA870680](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA870680)
- [PRJNA858609](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA858609)
- [PRJNA1307277](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1307277)
- [SRR35743276](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35743276)
- [SRR35743275](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35743275)
- [SRR21130499](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21130499)
- [SRR21130500](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21130500)
- [SRR21130501](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21130501)
- [SRR21130514](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21130514)
- [SRR21185470](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21185470)

### D3. NCBI SRA, other sites

RNA sequencing runs from Auckland and the Mediterranean

- [SRR35895458](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35895458)
- [SRR35895463](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35895463)
- [SRR35895467](https://www.ncbi.nlm.nih.gov/sra/?term=SRR35895467)
- [ERR4579594](https://www.ebi.ac.uk/ena/browser/view/ERR4579594)

### D4. ENA

Epixenosome sequences of the 16S rRNA gene, hsp70 and groEL, and the region upstream of the 23S rRNA gene

- [Y19169](https://www.ebi.ac.uk/ena/browser/view/Y19169)
- [AJ966881](https://www.ncbi.nlm.nih.gov/nuccore/AJ966881)
- [EF650087](https://www.ncbi.nlm.nih.gov/nuccore/EF650087)

### D5. RNAcentral 28.0

Epixenosome 16S rRNA sequence

- [URS0000261772](https://rnacentral.org/rna/URS0000261772)

### D6. SILVA 138.2

Ciliate 18S rRNA sequences

- [DQ864734](https://www.ncbi.nlm.nih.gov/nuccore/DQ864734)
- [Y19166](https://www.ebi.ac.uk/ena/browser/view/Y19166)

### D7. GTDB release 232

1,128 Opitutales genomes and reference rRNA genes

### D8. Pfam 39

Protein families used to annotate the draft genome

### D9. NCBI RefSeq

Hydrozoan and jellyfish α-tubulins

- [XP_057313582.1](https://www.ncbi.nlm.nih.gov/protein/XP_057313582.1)
- [XP_065668516.1](https://www.ncbi.nlm.nih.gov/protein/XP_065668516.1)
- [XP_066930540.1](https://www.ncbi.nlm.nih.gov/protein/XP_066930540.1)
- [XP_065059052.1](https://www.ncbi.nlm.nih.gov/protein/XP_065059052.1)

### D10. EukProt v3

Tubulin sequences of animals and unicellular eukaryotes

### D11. Protein Data Bank

Structures of microtubules and tubulin-drug complexes, including tubulin with nocodazole

- [5CA1](https://www.rcsb.org/structure/5CA1)
- [1JFF](https://www.rcsb.org/structure/1JFF)

## References

1. Nithianantham et al. 2015, eLife. “Tubulin cofactors and Arl2 are cage-like chaperones that regulate the soluble αβ-tubulin pool for microtubule dynamics.” Reconstituting yeast cofactors showed that TBCD, TBCE and Arl2 form a cage-like chaperone that binds αβ-tubulin and TBCC, among five conserved cofactors assembling heterodimers. [Link](https://doi.org/10.7554/elife.08811)
2. Yutin & Koonin 2012, Biology Direct. “Archaeal origin of tubulin.” A phylogeny of the tubulin/FtsZ superfamily placed two distinct tubulins from partial *Beggiatoa* genomes within the eukaryotic alpha/beta tubulin branch, suggesting horizontal transfer from eukaryotes. [Link](https://doi.org/10.1186/1745-6150-7-10)
3. Petroni et al. 2000, Proceedings of the National Academy of Sciences. “Defensive extrusive ectosymbionts of *Euplotidium* (Ciliophora) that contain microtubule-like structures are bacteria related to Verrucomicrobia.” Small subunit rRNA sequencing and in situ hybridization showed that epixenosomes, defensive ectosymbionts on *Euplotidium* ciliates, were bacteria related to *Verrucomicrobia*. [Link](https://doi.org/10.1073/pnas.030438197)
4. Joint Annual Meeting 2024, abstract book (meeting abstract, unreviewed). Reported two tubulin-like genes, etubA and etubB, in the epixenosome genome that cluster with eukaryotic tubulins, and the absence of known tubulin chaperones. [Link](https://sginf2024.congress-imk.ch)
5. Zhang et al. 2019, Nature Communications. “Marine biofilms constitute a bank of hidden microbial diversity and functional potential.” Deep metagenomic sequencing of 101 marine biofilms from eight locations, including Hong Kong waters sampled 2013–2017, revealed over 7,300 biofilm-specific OTUs and 479 reconstructed genomes. [Link](https://doi.org/10.1038/s41467-019-08463-z)
6. Jenkins et al. 2002, Proceedings of the National Academy of Sciences. “Genes for the cytoskeletal protein tubulin in the bacterial genus *Prosthecobacter*.” Identified two cotranscribed tubulin-like genes, *btubA* and *btubB*, in *Prosthecobacter*, whose products were phylogenetically divergent and predicted by modeling to be monomeric. [Link](https://doi.org/10.1073/pnas.012516899)
7. Löwe et al. 2026, Science Advances. “Eukaryotic-like microtubules and dynamic instability of Asgard archaeal tubulins.” Phylogenetic surveys found Asgard archaeal tubulins clustering with eukaryotic tubulins; a heimdallarchaeial AtubAB pair formed four-protofilament mini microtubules showing dynamic instability and maytansine sensitivity. [Link](https://doi.org/10.1126/sciadv.aeh1082)
8. Geyer et al. 2015, eLife. “A mutation uncouples the tubulin conformational and GTPase cycles, revealing allosteric control of microtubule dynamics.” A buried mutation in αβ-tubulin greatly reduced microtubule shrinking rate and catastrophe frequency by suppressing a conformational change that normally follows GTP hydrolysis in the lattice. [Link](https://doi.org/10.7554/elife.10113)
9. Deng et al. 2017, Proceedings of the National Academy of Sciences. “Four-stranded mini microtubules formed by Prosthecobacter BtubAB show dynamic instability.” The *Prosthecobacter* tubulins BtubAB formed hollow mini microtubules that showed dynamic instability, the switching between growth and rapid shrinkage seen in eukaryotic microtubules. [Link](https://doi.org/10.1073/pnas.1705062114)
10. Menéndez et al. 1998, Journal of Biological Chemistry. “Control of the Structural Stability of the Tubulin Dimer by One High Affinity Bound Magnesium Ion at Nucleotide N-site.” One tightly bound magnesium ion at the GTP site of α-tubulin controlled the dimer's stability, and its dissociation was followed by slow nucleotide release and inactivation. [Link](https://doi.org/10.1074/jbc.273.1.167)
11. Taheri et al. 2025, Nature Communications. “Cryo-EM structures of the tubulin cofactors reveal the molecular basis of alpha/beta-tubulin biogenesis.” Cryo-electron microscopy showed tubulin cofactors forming a cage around αβ-tubulin, with cofactor C engaging the interface between the subunits near the GTP bound to α-tubulin. [Link](https://doi.org/10.1038/s41467-025-68142-0)
12. Schlieper et al. 2005, Proceedings of the National Academy of Sciences. “Structure of bacterial tubulin BtubA/B: Evidence for horizontal gene transfer.” *Prosthecobacter* BtubA and BtubB folded without chaperones and dimerized weakly, yet closely resembled tubulin in structure and formed tubulin-like protofilaments. [Link](https://doi.org/10.1073/pnas.0502859102)

## Related conjectures

- [270. A deep-sea bacterium may load its contractile injection system with a histone H2A fusion protein](../../07-cellular-complexity/270-histone-h2a-in-a-bacterial-protein/conjecture.md)
- [279. The immunity-related GTPases of animals may descend from a protein family found in diverse bacteria](../../07-cellular-complexity/279-origin-of-immunity-related-gtpases/conjecture.md)
- [315. Some bacteria may encode a homolog of p52, the TFIIH subunit that anchors XPB in eukaryotes](../../07-cellular-complexity/315-a-candidate-bacterial-p52/conjecture.md)
- [181. A ciliate may have turned an aerobic bacterium into an organelle using an N-terminal targeting sequence](../../07-cellular-complexity/181-candidate-organelle-in-a-ciliate/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Eukaryote-like tubulins of a marine bacterium may fold without the chaperonin CCT (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/293

---
id: 53
title: "In some brown algae, an EsV-1-7 repeat protein may direct meiotic crossovers to specific DNA sequences"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Eukaryotic viruses", "Protists and algae", "Chromosome biology", "DNA/RNA binding", "Marine", "DNA-binding and RNA-binding proteins", "Recombination", "DNA-binding proteins", "Repeat proteins", "Algae", "DNA viruses", "Meiotic recombination", "Protein–DNA recognition", "EsV-1-7 repeat", "Crossover hotspots", "Giant viruses", "Brown algae (bull kelp, Scytosiphon, sugar kelp, kombu) and giant viruses", "Plants and algae", "Microbes", "Proteins", "DNA reads", "Genomes", "Protein databases"]
related: [59, 44, 51, 198]
version: 3
released_at: "2026-12-17T16:19:22Z"
source: "https://conjectures.claude.com/genome-gazing/53"
---

# 53. In some brown algae, an EsV-1-7 repeat protein may direct meiotic crossovers to specific DNA sequences

## Teaser

Mammals and brown algae could have independently evolved proteins for setting where chromosomes swap DNA.

## Significance if true

In mice and humans, meiotic crossovers are positioned by PRDM9, a protein whose tandem zinc fingers recognize specific DNA sequences. If the conjecture is correct, this role would instead fall, in some brown algae, to a protein built from EsV-1-7 repeats, short motifs that also occur in giant viruses. Each repeat would recognize particular bases, so alleles with different repeats would direct crossovers to different sequences. Dedicated proteins that, like PRDM9, position crossovers by reading DNA could thus have evolved more than once.

## Summary

The EsV-1-7 repeat is a short, cysteine-rich motif encoded by large gene families in brown algae [1][2], and zinc-ribbon repeats fused to some giant-virus nucleases have been proposed to bind DNA [3]. Giant-virus sequences now yield a candidate recognition code, in which two amino acids of each EsV-1-7 repeat specify two bases and a third base is skipped (Fig. 1a). This code converts an array of repeats into a predicted DNA sequence, or target, which in some viruses matches part of a neighboring gene. Applied to one algal EsV-1-7 protein, the same code predicts targets that are enriched at crossovers. In reanalyzed offspring genomes from a single *Scytosiphon* cross [4], one such target occurs at 224 crossover loci (Fig. 1b), compared with 70–72 expected. In Puget Sound bull kelp, a target of the protein’s probable ortholog is also enriched at crossovers (Fig. 1c). The algal protein may thus read DNA by a code shared with some giant-virus repeats and, like PRDM9, position meiotic crossovers.

![PRDM9 zinc fingers bind DNA and position a crossover in mice and humans, and in the same form four EsV-1-7 repeats of a brown algal protein may bind a target predicted by a giant-virus code and position a crossover there, above bars showing more Scytosiphon and bull kelp crossovers at predicted targets than expected.](figures/figure.svg)

**Fig. 1.** An EsV-1-7 repeat protein may position meiotic crossovers in two brown algae. (a) In mice and humans, PRDM9 positions crossovers by binding DNA through zinc fingers (Zn). The algal protein instead carries short, cysteine-rich EsV-1-7 repeats. In a candidate recognition code from giant viruses, two amino acids per repeat specify two bases, and a third base (n) is skipped. Four *Scytosiphon* repeats thus predict a DNA sequence, or target, although binding is untested. Solid lines mark observations, and dashed lines mark proposals. (b) In one *Scytosiphon* cross, this target occurs at 224 of about 1,100 crossover loci, compared with 70–72 expected from control intervals, which are matched to the crossover intervals or shifted from them. (c) Bull kelp adds weaker support, with a predicted target of the protein’s probable ortholog occurring at 263 of about 2,500 historical crossovers inferred from haplotype sharing, compared with 131 expected from control intervals. In both algae, targets of other alleles were less enriched.

## Outcome

_None._

## Evidence

### E1. Giant-virus sequences yield a candidate code that predicts DNA targets from EsV-1-7 repeats, and these targets match a neighboring gene in about 15 of 160 lineages.

Some giant viruses encode a nuclease with an array of EsV-1-7 repeats. A code was fitted to 169 arrays [5] and their neighboring genes, with one repeat aligned to each codon. In this viral code, two residues of each repeat predict two adjacent bases (for example, His and Gln predict C and T) and the next base is skipped, so that a whole array predicts a DNA sequence, its target (Fig. 2a). When the code was tested in 160 distantly related lineages, the targets of real arrays matched the neighboring gene better than did those of arrays with shuffled repeats. With the skipped bases at third codon positions, the difference was 8.1 standard deviations (SD) on the coding strand and 8.3 SD on the noncoding strand (Fig. 2b). In other frames, the difference fell below 2 SD. The few arrays that matched lay mostly beside capsid genes. At the ends of capsid genes, but not of other genes, arrays also matched the sequence from their own lineage better than sequences from other lineages (*P* = 0.005). However, one class of capsid gene ends carried this advantage, and in a separate count of that class, the advantage weakened to *P* = 0.056 without the three best-fitting clusters. Some viral repeats may thus read DNA by this code.

![Giant-virus EsV-1-7 repeats each predict two bases per codon (His and Gln predict C and T) of a target that matches the neighboring gene in about 15 of 160 lineages, and bars show an overall match 8.1 and 8.3 standard deviations above shuffled repeats on the coding and noncoding strands, against below 2 in other frames.](figures/ev-viral-chart.svg)

**Fig. 2.** A candidate code predicts DNA targets that match a neighboring gene in about 15 of 160 giant-virus lineages. (a) Two residues per EsV-1-7 repeat predict two bases, and the next base (n) is skipped. (b) With skipped bases at third codon positions, targets match neighboring genes better than do targets of shuffled repeats (the same arrays reordered), by 8.1 (coding strand) and 8.3 (noncoding strand) standard deviations (SD). Other frames, which skip other codon positions, score below 2 SD. Scoring only the best alignment weakened the match to 2.9–4.6 SD, and six new datasets did not confirm it.

**Limitations.** The viral repeats could recognize protein instead of DNA, because they did not track synonymous changes. The algae need not share the viral code; ordinary amino-acid base preferences [6][7] could give the same top algal targets.

- **Data:** IMG/VR v4 (D5); Pfam EsV-1-7 family (D6); Public metagenomes and SRA
- **Inputs:** IMG/VR v4 [5] supplied the 169 training arrays of EsV-1-7 repeats (Pfam PF19114), each of which lies beside a core gene. Assembled public metagenomes and SRA runs supplied 209 test arrays, each paired with 130 codons of its neighboring gene. The test arrays fall into 160 lineages, all less than 45% identical to every training array. The six new datasets were ten families at capsid gene ends, long arrays, arrays beside noncore genes, 97 chlorovirus arrays, 111 algal and protist arrays, and *Ectocarpus* arrays.
- **Method:** A custom program fitted the code by expectation-maximization, treating the target’s position as a hidden variable. The first code residue, identified post hoc, lies three positions before the first cysteine. There, Asp or Ser predicts G, His predicts C, Thr predicts A, and Asn weakly predicts T. At the second code residue, which gives the next base, Gln predicts T, Arg predicts C, Ile or Val predicts A, and Asn or Leu predicts G. For the control, repeats were shuffled 200–1,000 times. Stricter scoring counted only the best alignment and used a separate code table and 161 lineages. Preference for an array’s own lineage was tested in 81 clusters at capsid gene ends and 24 at other gene ends. Synonymous changes were tested at first and second codon positions. The threshold for confirmation in new datasets (4 SD) was specified in advance.
- **Outputs:** The base predicted by each amino acid at either code residue, and a match score (SD above arrays with shuffled repeats) for each frame, neighboring gene, and test.

### E2. In offspring genomes from a single *Scytosiphon* cross, crossovers are enriched at the targets that the viral code predicts from an algal EsV-1-7 gene.

DNA reads from a cross between the brown algae *Scytosiphon promiscuus* and *S. shibazakiorum* [4] were reanalyzed to locate crossovers and genotype the parents at a single-copy EsV-1-7 gene. Under the viral code, four inner repeats of parent 1’s allele predict the DNA target CCnTCnCCnCT, where n is a skipped base. This target occurred at 224 crossover loci, compared with 70–72 expected from control intervals (Fig. 3). It was the most enriched of all 32,896 sequences with this length and spacing. Parent 2’s three-repeat target, TCnGTnTC, was less strongly enriched (369 loci compared with 242 expected) but also ranked first for its length and spacing (Fig. 3). Both targets remained in the top four when the same cross was analyzed with a separate crossover caller or other control intervals. Further controls varied the alleles, code, and species in turn. Random allele pairs, assembled from this gene’s repeat types, rarely matched the enriched sequences as well as the real pair did (*P* = 0.0001). Likewise, among 1,024 ways of assigning bases to residues, the viral code matched best. Finally, in three kelps with different alleles, the two *Scytosiphon* targets ranked low or were not enriched, although the reverse control was less clear (a bull kelp target ranked 119th of 32,896 at *Scytosiphon* crossovers). Together, these controls argue against a chance match in the *Scytosiphon* cross.

![For each of two crossed Scytosiphon parents, the viral code converts inner EsV-1-7 repeats into a predicted target, and bars show parent 1’s CCnTCnCCnCT at 224 crossover loci against 70–72 expected and parent 2’s TCnGTnTC at 369 against 242, ranked first of 32,896 and of 2,080 sequences.](figures/ev-scytosiphon-chart.svg)

**Fig. 3.** In one *Scytosiphon* cross, crossovers are enriched at both parents’ predicted DNA targets. At left, a candidate recognition code from giant viruses assigns two bases to each inner repeat of an EsV-1-7 protein (n, skipped base), although DNA binding is untested. Bars compare crossover loci containing each target with counts expected from control intervals, which are matched to or shifted from crossover intervals. Parent 1’s target occurs at 224 loci, compared with 70–72 expected, and parent 2’s at 369, compared with 242. At right, each target is ranked by enrichment among all sequences of equal length and spacing.

**Limitations.** Another protein with the same specificity could instead position the crossovers, because DNA binding is untested. The EsV-1-7 gene was selected only after other repeat arrays failed to match the already known crossover-enriched sequences.

- **Data:** *Scytosiphon* cross reads (D3); Brown algal genomes (D1)
- **Inputs:** DNA reads came from the F1 gametophytes (PRJNA941777) of one cross [4] and from later sequencing of its parental strains (SRR36908213, SRR36908214; PRJNA1405965). On *Scytosiphon* assembly GCA_964200315.2, these reads gave 1,668 crossovers, which fell at about 1,100 loci. The gene lies on contig CAXNAJ020001682.1. The separate caller worked from another assembly (GCA_964200365.2) and retained 106 of the 137 offspring, with 1,399 crossovers mapped to within 2 kb, of which 1,270 had matched controls.
- **Method:** Alleles and crossovers were both determined from raw reads with custom programs. The viral code, which was fixed before genotyping, converted the inner repeats of each allele into a target. Each sequence was ranked by the Poisson tail probability of its count, with expected counts taken from control intervals that were either matched to the crossover intervals or shifted by 3–33 kb. Three-repeat targets were ranked among 2,080 sequences. For the separate caller, control intervals were matched for length, marker density, and GC content after both targets were known. Random allele pairs (20,000 draws) were read in either direction, with a threshold of *P* < 0.05 specified in advance. The targets were also counted at bull kelp, giant kelp, and *Undaria* crossovers. The counts for skipped bases were exploratory. Genotyping of the parents and the comparison of their predicted targets with crossovers were not blind to the enriched sequences.
- **Outputs:** Crossover counts (observed and expected) and an enrichment rank for each target, and a *P* value against random allele pairs.

### E3. Gametophyte genomes from Puget Sound bull kelp add weaker support, showing that targets predicted from two alleles are enriched at historical crossovers.

Bull kelp (*Nereocystis*) has a probable ortholog of the *Scytosiphon* EsV-1-7 gene, and the viral code predicts one DNA target from each run of four repeats in the bull kelp gene’s alleles. These targets were counted at historical crossovers, whose positions were inferred from haplotype sharing among 14 haploid gametophytes. As in *Scytosiphon*, a predicted target was the most enriched of all 32,896 sequences with its length and spacing. This target, CCnTTnTCnCC, belongs to the common allele A and occurred at 263 of about 2,500 crossovers, compared with 131 expected (Fig. 4). It ranked first even away from exons, which argues against its being a promoter motif or another motif tied to genes. One target of a second allele, A′, ranked eighth overall (Fig. 4), whereas the targets of two other alleles ranked far lower. In a wider sample of 58 populations, some targets were also more enriched where their allele was more common. For four of six alleles, the sequence that showed this trend most strongly was one of the allele’s predicted targets.

![Beside a bull kelp silhouette, bars show allele A’s predicted target CCnTTnTCnCC at 263 historical crossovers against 131 expected (first of 32,896 sequences) and one target of allele A′ at 259 against 190 (eighth), while targets of two other alleles rank far lower.](figures/ev-kelp-chart.svg)

**Fig. 4.** DNA targets predicted from the repeats of two bull kelp EsV-1-7 alleles are enriched at historical crossovers, although this alone is weak evidence. Crossovers were inferred from haplotype sharing among 14 gametophytes. Bars compare the number of crossovers containing each target with the number expected from control intervals, which estimate its background frequency. Allele A’s target, where n is any base, occurs at 263 crossovers, compared with 131 expected, and one target of allele A′ occurs at 259, compared with 190. At right, targets are ranked by enrichment among all sequences of equal length and spacing.

**Limitations.** The enrichment could reflect C/T-rich crossover motifs like those of plants [8][9] rather than this gene. The match between predicted targets and crossovers fails after correction for choosing this gene among about 123 repeat arrays.

- **Data:** Bull kelp reads (D2); Brown algal genomes (D1)
- **Inputs:** The main analysis used reads from 14 bull kelp gametophytes (PRJNA1335537) and covered the first 100 Mb (six contigs) of assembly GCA_031213475.2. Additional reads were taken from PRJNA1256528 and PRJNA1164249. The count away from exons was based on 27 gametophytes. The comparison across populations drew on 339 wild individuals, with four or more in each of 58 populations, and the comparison within populations drew on at most 250 individuals from 43 populations.
- **Method:** Custom programs genotyped the alleles and placed historical crossovers at the edges of each haplotype tract that two individuals shared. Alleles A and A′ were rebuilt from reads, and allele A’s repeat order was inferred mainly from read-pair distances. One allele’s targets spanned three repeats instead of four. Sequences were ranked against control intervals as for *Scytosiphon*, but the count away from exons (beyond 1.5 kb) used nearby DNA matched for length, GC content, repetitive DNA, and exons. Random allele sets were assembled from this gene’s repeat types, and targets in the top 0.1% counted as highly ranked. The null model that gave the higher percentages (36% and 6%) was exploratory. Enrichment was tested against allele frequency across populations, with and without a kinship control, and was compared between carriers and other individuals within populations.
- **Outputs:** Crossover counts (observed and expected) and an enrichment rank for each target, a *P* value for each null model, and the association across populations for each allele.

### E4. Recombination data extend the crossover enrichment to partly predicted targets in Icelandic sugar kelp and one kombu cross, whereas two other kelps require a refitted code.

The viral code was applied to the corresponding EsV-1-7 gene of four other kelps. In sugar kelp, an Arg/Gln substitution gives Iceland’s most common allele the target CCnCTnCTnTA (n is a skipped base), although the code does not predict the final A. With repetitive DNA masked, this target was enriched at historical crossovers in Iceland (63 sites compared with 29 expected) but not in the northeastern United States (27 sites compared with 26 expected), where the allele is absent. In one kombu cross, the maternal allele likewise predicted part of a sequence found at 71 of 171 narrowly mapped crossovers, compared with 5% of control sites. By contrast, giant kelp and *Undaria* repeats contain residues not covered by the code. Only after the code and the targets’ end bases were refitted within each genus did enriched targets emerge, for one giant kelp allele and in one *Undaria* family. In Californian giant kelp families, crossovers at CATACAGATC, a repetitive sequence not predicted by the viral code, were also associated with the parent’s allele (*P* < 0.0001 within populations). This sequence occurred at 228 narrowly mapped crossovers (28 expected) in parents with the common allele, but at 3 crossovers (3.7 expected) in parents without it.

**Limitations.** Enrichment of targets partly chosen from the data does not show that the protein positions crossovers. One sugar kelp target had similar historical enrichment whether 20% or 75% of gametophytes now carry its allele.

- **Data:** Other kelp reads (D4); Brown algal genomes (D1)
- **Inputs:** Sugar kelp was represented by reads of 12 individuals from Iceland (PRJNA1216407) and 51 gametophytes from the northeastern United States (PRJNA869128), and kombu was represented by one family (PRJNA274218). For giant kelp, the code was refitted on 2,745 crossovers in 150 gametophytes (PRJNA1050779, assembly GCA_031763025.1). Parents were compared using assembled contigs from 557 gametophytes of that study, 341 of which fell into 133 families (2,637 crossovers mapped to within 2.6 kb). The code was tested without refitting on a separate set of crossovers from the same study (SRP477163) and on 119 crossover loci in *Undaria* (SRR18788007 onward, assembly GCA_012845835.1).
- **Method:** Custom programs determined alleles from raw reads, identified crossovers by comparing siblings and inferred historical crossovers from breaks in linkage in populations. Targets were counted by exact match. To test giant kelp and *Undaria* without refitting, His at the second code residue was taken to predict C. Giant kelp parents with the common allele (88 families) or two other alleles (11 families) were genotyped through their offspring and compared by permuting families within populations. Expected counts for these families came from nearby windows with the same length and GC content. The 1.3-fold enrichment threshold for kombu and the main test in the genome-wide scan were specified in advance. The refitting of end bases, the number of repeats used for the Icelandic target and the count with the skipped A were exploratory.
- **Outputs:** The alleles of each individual, and site counts (observed and expected) and an enrichment rank for each target in each population.

## Validation

_None._

## Follow-ups

*If an EsV-1-7 repeat protein reads DNA to position meiotic crossovers in some brown algae…*

### Q1. Does the algal protein erode its own targets, favoring new alleles that read different sequences?

An independently evolved PRDM9 counterpart could reveal whether crossover sites chosen by DNA sequence are inherently short-lived. In humans, recombination gradually removes PRDM9’s strongest targets [10] through gene conversion, and a model of mammalian meiosis suggests that this loss favors alleles with new targets [11]. One sugar kelp EsV-1-7 allele is common in Iceland but absent in the northeastern United States, so its target may erode faster in Iceland. Such erosion could mean that mammals and seaweeds converged on one cycle of loss and replacement.

### Q2. Does the developmental protein IMMEDIATE UPRIGHT use the crossover protein’s code to regulate genes?

Brown algae evolved complex bodies independently of animals and plants, perhaps with their own class of gene regulators. In *Ectocarpus* sporophytes, another EsV-1-7 protein, IMMEDIATE UPRIGHT, affects when the body axis forms [1], but its molecular function is unknown. IMMEDIATE UPRIGHT may be a transcription factor sharing the crossover protein’s code, much as human C2H2 zinc-finger proteins broadly fit one recognition code [12]. Predicted target genes could show how the axis is set and why brown algae have so many EsV-1-7 proteins.

## Data sources

### D1. Brown algal genomes

Assemblies of bull kelp, *Scytosiphon*, giant kelp, *Undaria*, *Ectocarpus*, *Saccharina japonica*, and *Postelsia*

- [GCA_031213475.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031213475.2/)
- [GCA_964200315.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200315.2/)
- [GCA_964200365.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200365.2/)
- [GCA_031763025.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_031763025.1/)
- [GCA_012845835.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_012845835.1/)
- [GCA_000310025.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000310025.1/)
- [GCA_000978595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000978595.1/)
- [GCA_964200495.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964200495.2/)
- [GCA_037834295.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_037834295.1/)

### D2. Bull kelp reads

DNA reads of bull kelp gametophytes and sporophytes, and *Laminaria* RNA reads

- [PRJNA1335537](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1335537)
- [PRJNA1256528](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1256528)
- [PRJNA1164249](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1164249)
- [PRJNA1090323](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1090323)

### D3. *Scytosiphon* cross reads

DNA reads of the two *Scytosiphon* parents and their offspring, and RNA of life stages

- [SRR36908213](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36908213)
- [SRR36908214](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36908214)
- [PRJNA941777](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA941777)
- [PRJNA999486](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA999486)

### D4. Other kelp reads

Reads of giant kelp gametophytes, Icelandic and northeastern US sugar kelp, kombu, and *Undaria* (one family and population samples), and the kombu assembly

- [PRJNA1050779](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1050779)
- [PRJNA1216407](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1216407)
- [PRJNA869128](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA869128)
- [PRJNA646283](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA646283)
- [SRP477163](https://www.ncbi.nlm.nih.gov/sra/?term=SRP477163)
- [SRR18788007](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18788007)
- [PRJNA274218](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA274218)
- [GCA_048937375.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_048937375.1/)

### D5. IMG/VR v4

Viral genomes from environmental DNA containing giant-virus EsV-1-7 repeat arrays (IMGVR_UViG_3300033153_004802, IMGVR_UViG_3300004097_002274, IMGVR_UViG_GVMAG-S-1016716-111_000001, IMGVR_UViG_3300034021_000822, IMGVR_UViG_3300009180_000477, IMGVR_UViG_3300032327_001204, IMGVR_UViG_3300021165_003952, IMGVR_UViG_3300043399_001555, IMGVR_UViG_3300032244_000773)

### D6. Pfam EsV-1-7 family

Profile of the EsV-1-7 cysteine-rich repeat

- [PF19114](https://www.ebi.ac.uk/interpro/entry/pfam/PF19114/)

## References

1. Macaisne et al. 2017, Development. “The *Ectocarpus* IMMEDIATE UPRIGHT gene encodes a member of a novel family of cysteine-rich proteins with an unusual distribution across the eukaryotes.” *IMM* encoded a protein of unknown function with a repeated EsV-1-7 motif, and brown algae carried large EsV-1-7 domain gene families rare in other stramenopiles. [Link](https://doi.org/10.1242/dev.141523)
2. Denoeud et al. 2024, bioRxiv. “Evolutionary genomics of the emergence of brown algae as key components of coastal ecosystems.” Comparative analysis of 60 new brown algal and sister genomes identified gene family gains, domain rearrangements, and horizontal transfer accompanying the emergence of brown algae, and proposed that viral genome integration persisted throughout their history. [Link](https://doi.org/10.1101/2024.02.19.579948)
3. Mirzakhanyan & Gershon 2020, Journal of Virology. “Structure-Based Deep Mining Reveals First-Time Annotations for 46 Percent of the Dark Annotation Space of the 9,671-Member Superproteome of the Nucleocytoplasmic Large DNA Viruses.” Structure-based mining annotated 45% of 9,671 giant-virus proteins, finding abundant ankyrin and MORN repeat proteins and first-predicted endonucleases in ten of twenty viruses. [Link](https://doi.org/10.1128/JVI.00854-20)
4. Krasovec et al. 2023, Molecular Biology and Evolution. “Low Spontaneous Mutation Rate in Complex Multicellular Eukaryotes with a Haploid–Diploid Life Cycle.” Sequencing 137 F1 gametophytes from a *Scytosiphon promiscuus* × *S. shibazakiorum* cross yielded seven de novo mutations, a base-substitution rate of 1.22 × 10^-9 per site per generation. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10254074/)
5. Camargo et al. 2022, Nucleic Acids Research. “IMG/VR v4: an expanded database of uncultivated virus genomes within a framework of extensive functional, taxonomic, and ecological metadata.” Presented a downloadable database of over 15 million uncultivated virus genomes and fragments with taxonomic, quality, and host metadata. [Link](https://doi.org/10.1093/nar/gkac1037)
6. Zhang et al. 2024, Current Opinion in Structural Biology. “Updated understanding of the protein–DNA recognition code used by C2H2 zinc finger proteins.” Guanine was recognized by Arg, Lys, or His, adenine by Asn/Gln, thymine/5mC by Glu, and cytosine by Asp, whereas small residues like Ser contacted bases promiscuously. [Link](https://doi.org/10.1016/j.sbi.2024.102836)
7. Luscombe et al. 2001, Nucleic Acids Research. “Amino acid-base interactions: a three-dimensional analysis of protein-DNA interactions at an atomic level.” Across 129 protein–DNA structures, base–amino acid pairings correlated significantly, following side-chain stereochemistry, with specificities classed as universal or context-dependent. [Link](https://doi.org/10.1093/nar/29.13.2860)
8. Choi et al. 2013, Nature Genetics. “*Arabidopsis* meiotic crossover hot spots overlap with H2A.Z nucleosomes at gene promoters.” *Arabidopsis* crossover hotspots were enriched for CTT-repeat motifs with a three-base C periodicity. [Link](https://doi.org/10.1038/ng.2766)
9. Shilo et al. 2015, The Plant Cell. “DNA Crossover Motifs Associated with Epigenetic Modifications Delineate Open Chromatin Regions in *Arabidopsis*.” CTT- and CCN-repeat motifs were enriched at *Arabidopsis* crossovers, preferentially in genes. [Link](https://doi.org/10.1105/tpc.15.00391)
10. Lesecque et al. 2014, PLoS Genetics. “The Red Queen Model of Recombination Hotspots Evolution in the Light of Archaic and Modern Human Genomes.” High-affinity human PRDM9 target motifs were subject to strong biased gene conversion, which was predicted to remove most of them within three million years. [Link](https://doi.org/10.1371/journal.pgen.1004790)
11. Genestier et al. 2024, PLoS Genetics. “Bridging the gap between the evolutionary dynamics and the molecular mechanisms of meiosis: A model based exploration of the PRDM9 intra-genomic Red Queen.” In a model of mammalian meiosis, loss of high-affinity sites reduced PRDM9 binding to both homologs at once and so favored new alleles that recognized new targets. [Link](https://doi.org/10.1371/journal.pgen.1011274)
12. Najafabadi et al. 2015, Nature Biotechnology. “C2H2 zinc finger proteins greatly expand the human regulatory lexicon.” Binding of human C2H2 zinc-finger proteins in vivo was generally consistent with an inferred recognition code, and most of the proteins bound widely to regulatory regions. [Link](https://doi.org/10.1038/nbt.3128)

## Related conjectures

- [59. Phage nuclease-like proteins may use tandem DUF7487 repeats to recognize a neighboring gene codon by codon](../../02-gene-editors/059-one-repeat-per-codon/conjecture.md)
- [44. Long zinc-finger arrays in some giant viruses may direct fused nucleases to specific DNA sequences](../../02-gene-editors/044-possible-zinc-finger-nucleases-in-giant-viruses/conjecture.md)
- [51. Some phage GIY-YIG nucleases may recognize DNA through a code of two bases per protein repeat](../../02-gene-editors/051-phage-nuclease-repeat-code/conjecture.md)
- [198. Three genes controlling recombination hot spots in the fungus *Neurospora* may encode relatives of homing endonucleases](../../05-genome-rearrangement/198-homing-endonucleases-and-recombination-hot-spots/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). In some brown algae, an EsV-1-7 repeat protein may direct meiotic crossovers to specific DNA sequences (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/53

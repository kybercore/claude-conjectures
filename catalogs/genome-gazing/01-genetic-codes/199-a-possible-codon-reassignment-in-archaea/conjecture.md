---
id: 199
title: "Some archaea with extremely small genomes may translate the glutamine codon CAG mainly as glutamate"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Archaea", "Code and translation", "Marine", "Genetic code and translation", "Codon reassignment", "tRNA", "Molecular evolution", "Translation and the genetic code", "codon reassignment", "tRNA identity", "tRNA-dependent amidation", "uncultured small-genome archaea near Sukunaarchaeum", "Microbes", "Genes and RNA", "Evolution", "Genomes", "Protein databases"]
related: [66, 4, 132, 118]
version: 1
released_at: "2026-12-17T16:20:56Z"
source: "https://conjectures.claude.com/genome-gazing/199"
---

# 199. Some archaea with extremely small genomes may translate the glutamine codon CAG mainly as glutamate

## Teaser

In these small-genome archaea, CAG favors sites where homologous proteins conserve glutamate, whereas its usual synonym, CAA, favors sites where they conserve glutamine.

## Significance if true

In the standard genetic code and its established variants, the codons CAA and CAG both specify glutamine. If the conjecture is correct, the archaeon *Sukunaarchaeum* and most of its known relatives would instead give the two codons different meanings, reading CAG mainly as glutamate. Because archaea first charge their glutamine tRNAs with glutamate and only then convert it to glutamine, a tRNA that escaped this conversion would keep its glutamate. Skipping a single enzymatic step could thus change the genetic code.

## Summary

Reassignments of other sense codons have been predicted in bacteria [1][2] and archaea [3], and an engineered synthetase that charges only the CAG-reading tRNA has been suggested as a tool for reassigning codons [4]. Natural reassignments can be detected at conserved protein sites, where the amino acid shared by most homologs indicates what a codon encodes. Alignments of proteins from the extremely reduced genome of *Sukunaarchaeum* [5] and from ten uncultured relatives now show that CAG rarely occupies conserved glutamine sites in this lineage. Instead, CAG aligns with glutamate at 29 of its 47 conserved sites in *Sukunaarchaeum* and at 163 of 284 across the relatives (Fig. 1b). By contrast, CAA aligns mostly with glutamine, as does CAG in control genomes. Moreover, the lineage’s CAG-reading tRNA lacks a base pair that helps mark glutamine tRNAs for GatDE, the amidotransferase that converts their glutamate to glutamine [6] (Fig. 1a, c). *Sukunaarchaeum* and most of its known relatives may thus read CAG mainly as glutamate, whereas CAA remains mostly a glutamine codon.

![In typical archaea GatDE converts the glutamate on the CAG-reading tRNA to glutamine, whereas in Sukunaarchaeum and most relatives this tRNA has G–C in place of A–U and may escape conversion and add glutamate at CAG, and bars show CAG mainly at conserved glutamate sites, CAA mainly at glutamine sites, and G–C in all 14 of the relatives' CAG-reading tRNA genes against 0.1% across archaea.](figures/figure.svg)

**Fig. 1.** *Sukunaarchaeum* and most known relatives may read the glutamine codon CAG mainly as glutamate. (a) In typical archaea, the first acceptor-stem base pair (A–U) of the CAG-reading tRNA helps the amidotransferase GatDE (yellow) recognize the tRNA, and GatDE converts the attached glutamate (light orange) to glutamine. In *Sukunaarchaeum* and most relatives, this pair is G–C, which could let the tRNA escape conversion by a candidate GatDE. Dashes mark proposed steps. (b) At conserved protein sites, where at least 80% of homologs share one amino acid, CAG aligns with glutamate at 29 of 47 sites in *Sukunaarchaeum* and 163 of 284 in ten relatives, but with glutamine at only 1 and 6, respectively. The control glutamine codon CAA aligns with glutamine at 579 of 1,073 sites and glutamate at 115. Other residues are omitted. (c) All 14 CAG-reading tRNA genes from the relatives and related contigs have G–C. Among 6,040 such genes from surveyed archaea (control), 6 have G–C and 5,970 have A–U.

## Outcome

_None._

## Evidence

### E1. Protein alignments show that CAG mainly occupies conserved glutamate sites in *Sukunaarchaeum* and in ten relatives combined, whereas CAA mainly occupies conserved glutamine sites.

Proteins from the metagenome-assembled genomes of ten *Sukunaarchaeum* relatives were aligned to Swiss-Prot homologs, whose conserved amino acids indicate what each codon encodes (Fig. 2a). Pooled across these genomes, CAG aligned with glutamate at 163 of its 284 conserved sites and with glutamine at only 6 (Fig. 2b). This glutamate share (57%) approached that of the standard glutamate codon GAG (65%). CAA showed the opposite preference, aligning with glutamine at 579 of its 1,073 conserved sites and with glutamate at 115. In the independently assembled *Sukunaarchaeum* genome [5], CAA again favored glutamine, whereas CAG aligned with glutamate at 29 of its 47 conserved sites and with glutamine at 1 (unblinded test). Moreover, CAA did not replace CAG as freely as a synonym should. Comparisons among *Sukunaarchaeum* relatives found only 32 CAG-to-CAA exchanges, compared with 274 expected, a far greater deficit than in other archaea with small genomes. An alternative to reassignment is that CAG simply drifted into glutamate sites by mutation from GAG. Because the same mutation turns the glutamate codon GAA into CAA, such drift should bring CAA into these sites as well. However, the pooled ratio of CAG to GAG at conserved glutamate sites far exceeded that of CAA to GAA (0.50 vs. 0.03, compared with 0.02 vs. 0.01 in 22 control genomes from outside the lineage), which favors reassignment over drift.

![Beside a drawing of two codons aligned to conserved amino acids of homologous proteins, paired bars show CAG at glutamate in 62% of its conserved sites in Sukunaarchaeum and 57% in ten relatives, near the 65% of the glutamate codon GAG, whereas CAA is at glutamine in 54%.](figures/ev-codons-chart.svg)

**Fig. 2.** CAG mainly occupies conserved glutamate sites in *Sukunaarchaeum* and ten pooled relatives. (a) Conserved sites, where at least 80% of homologs share one amino acid, indicate what the aligned codon encodes. (b) In *Sukunaarchaeum* (unblinded test), CAG aligns with glutamate at 29 of 47 conserved sites and glutamine at 1, compared with 163 and 6 of 284 in the relatives. Among controls in the relatives, the glutamine codon CAA aligns with glutamate at 115 of 1,073 sites and glutamine at 579, whereas the glutamate codon GAG aligns with glutamate at 65% of sites. Each codon’s remaining sites are omitted.

**Limitations.** Alignments alone do not show that CAG is translated as glutamate. Tests excluded mutational drift in only five to nine of ten relatives, with the most favorable giving false positives in 3 of 24 control genomes.

- **Data:** Metagenome assemblies (ENA/NCBI/JGI/Logan); Sukunaarchaeum genome (D3); Reviewed Swiss-Prot proteins (D4); Pfam-A domain models; GTDB r232 archaeal genomes
- **Inputs:** The genomes of the ten relatives comprised 12 metagenome contigs, including at least two closed circles, from ENA (ERZ1764467, ERZ925373, ERZ21818090, ERZ28654971, ERZ28011780), NCBI (GCA_041442895.1, GCA_041443065.1, GCA_041447055.1), JGI (3300071366, 3300045476), and Logan (SRR23031602). Homologs came from Pfam-A and from 35,368 reviewed Swiss-Prot proteins, covering every archaeal entry and ten model bacterial strains. Codon ratios were also calculated for 22 control genomes. The published *Sukunaarchaeum* genome (GCA_059737155.1) and 24 control archaea (0.30–0.50 Mb) were compared with 178 GTDB r232 archaea (one per order). Codon exchanges were counted in 18 genomes or fragments of the lineage (3,210 sites) and in 14 other archaea with small genomes.
- **Method:** The ten genomes grouped with *Sukunaarchaeum* (support 0.999) on a marker-gene tree built without regard to codons. Their reading frames were translated with CAG masked and searched against Swiss-Prot with phmmer (at least 30% identity over 70% of the homolog). A conserved site required at least three homologs and 80% agreement. Codon ratios came from Pfam searches (E ≤ 1e−8, consensus emission ≥ 0.5). *Sukunaarchaeum* reading frames, with CAG and CAA masked, were searched with DIAMOND, and conserved sites required ten reference genomes and 80% agreement. This test had preset criteria and followed an inspection of 14 sites in *Sukunaarchaeum* reads (DRR628309, DRR628310). Exchanges were counted between sequences at least 80–85% identical, and equivalent silent changes in the same genomes gave the expected number. Pfam scores and ESMFold2 confidence were compared before and after CAG was translated as glutamate.
- **Outputs:** Codon counts by conserved amino acid and codon ratios at conserved glutamate sites, per genome and pooled. Observed and expected codon exchanges. Score changes per protein after translation of CAG as glutamate.

### E2. Alignments of control genomes argue against a bias in the method, because CAG favors glutamine in every control with enough conserved sites.

The controls included archaea with small genomes or high A+T content, two traits that could bias the method toward glutamate. In searches against Pfam protein domains, CAG aligned most often with glutamine in all 16 controls that had at least ten conserved CAG sites (Fig. 3a). It also favored glutamine in each of 40 still smaller archaeal genomes (0.30–0.47 Mb). In a positive control, the Pfam search recovered the reassignment reported in Njordarchaeales archaea [3], aligning the arginine codon CGG with tryptophan at 47 of 74 conserved sites. To compare the *Sukunaarchaeum* relatives directly with controls, CAG was then scored on a scale from glutamine-like (0) to glutamate-like (1). CAG scored near 0 across four A+T-rich controls, but between 0.61 and 0.95 in each of the nine relatives in this comparison (pooled score, 0.85; 95% interval, 0.79–0.91; Fig. 3b). With cutoffs adjusted to the observed counts, the same difference emerged in two analyses that were blinded to the codon and the conjecture. Both analyses assigned CAG to glutamate in all ten relatives, confidently in at least five, and neither made a false assignment in 36 control sequences.

![Columns show that CAG favors glutamine in 16 of 16 controls and 40 of 40 small archaeal genomes and glutamate in none, and a scale from glutamine-like (0) to glutamate-like (1) places CAG near 0 in four A+T-rich controls and at 0.61 to 0.95 in nine Sukunaarchaeum relatives.](figures/ev-controls-chart.svg)

**Fig. 3.** Control genomes argue against a methodological bias toward glutamate. (a) CAG aligns most often with glutamine in 16 of 16 controls with at least ten conserved CAG sites and in 40 of 40 small-genome control archaea (0.30–0.47 Mb). None favors glutamate. (b) The CAG score places CAG between the glutamine codon CAA (0) and the glutamate codons GAA and GAG (1), based on protein alignments. CAG scores −0.06 across four A+T-rich controls, archaea whose base composition could bias the method, but 0.61–0.95 in nine *Sukunaarchaeum* relatives (pooled score, 0.85).

**Limitations.** Extreme genome reduction could still bias the method, because the lineage’s complete genomes are smaller than any control. Two partly blinded analyses detected the CAG reassignment only after cutoffs were adjusted to the observed counts.

- **Data:** Control reference genomes; GTDB r232 archaeal genomes; Metagenome assemblies (ENA/NCBI/JGI/Logan)
- **Inputs:** The 27 control genomes (19 archaea and 8 bacteria) covered A+T-rich archaea, small-genome archaea of the DPANN group, and species with reported reassignments of other codons. They included *Nanoarchaeum equitans* (GCA_000008085.1), *Methanocaldococcus jannaschii* (GCF_000091665.1), Njordarchaeales (GCA_027068385.1), *Anaeroplasma bactoclasticum* (GCF_003550015.1), and *Absconditicoccus praedator* (GCF_021057185.1). Further inputs were 40 small archaeal genomes (0.30–0.47 Mb) and a 95-kb contig of GCA_041443045.1, which represented the possible sister genome. The 66 entries given to the blinded analyses included the ten relatives, related contigs, 42 fragments of 21 other genomes, three simulated reassignments, and two unaltered genomes.
- **Method:** Twenty-two of the controls underwent the same Pfam search as the ten relatives, and the 40 small genomes were compared with 120 reference archaea. To place a codon on the glutamine-to-glutamate scale, the genes that contain it were aligned to Pfam models with that codon masked. A site was counted as informative if it favored glutamate or glutamine at least twofold. Criteria for the Pfam-searched controls and for the scale were specified before each run. For the two blinded analyses, the entries were shuffled and renamed, and each analysis used a different custom program. Cutoffs for the blinded analyses were adjusted after the control sequences had been seen.
- **Outputs:** Conserved amino acids at CAG sites per control genome. Position of CAG on the glutamine-to-glutamate scale per group, with 95% intervals. Blinded codon assignments per genome or fragment.

### E3. tRNA gene sequences point to a possible mechanism, because the CAG-reading tRNA of *Sukunaarchaeum* and all ten relatives lacks a base pair that marks glutamine tRNAs.

The tRNA genes were compared at the first acceptor-stem base pair, which helps bacterial amidotransferases [7] and their archaeal counterpart GatDE [6][8] to recognize glutamine tRNAs. In *Methanothermobacter*, a tRNAGln mutant with G1:C72 had 50-fold lower amidotransferase activity in vitro, although GatE still bound the mutant [8]. In a survey of archaeal genomes, the first pair was the glutamine-type A1:U72 in 5,970 of 6,040 CAG-reading tRNA genes and G1:C72 in only 6. By contrast, it was G1:C72 in *Sukunaarchaeum* and in all 14 such genes from the ten relatives and related contigs (Fig. 1c). The CAA-reading tRNA did not share this change, retaining the glutamine-type A1 in *Sukunaarchaeum* and in all nine genes found elsewhere in the lineage. The 14 CAG-reading tRNAs also had some features of glutamate tRNAs. Thirteen had the base pair G51:C63, which occurred in all 61 reference glutamate tRNAs but in only 15 of 64 glutamine tRNAs. Two classifiers that predict a tRNA’s amino acid from its sequence, with the anticodon masked, each ranked glutamate first for five or six of the genes and above glutamine for all 14. In a separate, unblinded comparison with the acceptor stem masked, at least 12 of the genes still scored closer to glutamate tRNAs than to glutamine tRNAs, so the changes extend beyond the first pair. Among these changes, the loss of A1:U72 could allow the CAG-reading tRNA to escape amidation by GatDE and retain its glutamate (Fig. 1a).

**Limitations.** The CAG-reading tRNA could instead descend from a glutamate tRNA, which would not need to escape GatDE. In two further metagenome bins, CAG aligns with glutamate although their only detected CAG-reading candidate lacks G1:C72.

- **Data:** Metagenome assemblies (ENA/NCBI/JGI); Sukunaarchaeum genome (D3); GTDB r232 representatives (D5); Control reference genomes
- **Inputs:** The ten relatives and related contigs supplied 14 genes for the CAG-reading tRNA(CUG), nine for the CAA-reading tRNA(UUG), and 16 for glutamate tRNAs. These were compared with tRNA genes from *Sukunaarchaeum*, overlapping sets of reference archaea (37 for pair 51:63), and two metagenome bins, one from Lake Erie (JGI 3300057159; Logan SRR31514691, SRR31514744, SRR31534962) and one from the Arctic (ENA ERZ27247672). Archaeal GTDB r232 representatives supplied 6,040 well-folded tRNA(CUG) genes. The classifiers received 783 tRNA genes, 595 of them with the anticodon masked, from 45 genomes or fragments.
- **Method:** tRNA genes were identified by a full-length match to Rfam RF00005 of at least 25 bits or, in *Sukunaarchaeum*, with tRNAscan-SE. A custom cloverleaf-folding program surveyed 10,111 archaeal GTDB r232 representatives for well-folded tRNA(CUG) genes. Custom programs compared identity elements and sequence similarity. With positions 34–36 masked, two independent classifiers compared each gene with the tRNA classes of all 20 amino acids, and their accuracy was measured on classes other than glutamate and glutamine.
- **Outputs:** The nucleotides at the identity positions of each tRNA class. The amino acid that each classifier ranked first for each masked gene, and its choice between glutamate and glutamine.

### E4. Homology searches find candidate genes for GatDE, the amidotransferase that would keep CAA a glutamine codon in this lineage.

The ten *Sukunaarchaeum* relatives were searched for the two subunits of GatDE, which amidates the glutamate that archaea first attach to their glutamine tRNAs, converting it to glutamine [6]. All ten had a GatE-like gene, and nine had a probable GatD-like gene as well, identified by an asparaginase-type domain in six and by sequence alignment in three. The lineage also appears to encode a second amidotransferase, with GatA-like and GatB-like subunits. Each genome had a GatA-type amidase gene and two copies of a domain shared by GatE and GatB, as expected if both subunits are present. In six genomes, the candidate genes also matched the GatA, GatB, GatD, and GatE proteins annotated in *Sukunaarchaeum* (one GatB match was ambiguous). Amidation itself cannot have been lost altogether, because CAA still aligns mostly with glutamine. Instead, under the proposed mechanism, the candidate GatDE would continue to act on the CAA-reading tRNA but let the CAG-reading tRNA escape.

**Limitations.** Homology alone does not show that GatDE is active or skips the CAG-reading tRNA. Three GatDE domains found in every reference genome tested, including one proposed to contact tRNA, went undetected in the candidates.

- **Data:** Metagenome assemblies (ENA/NCBI/JGI); Pfam-A domain models; Sukunaarchaeum genome (D3)
- **Inputs:** The searches covered the predicted proteins of the ten relatives and related contigs. Queries were Pfam-A domain models and four amidotransferase subunits annotated in *Sukunaarchaeum* (GatA, GatB, GatD, and GatE).
- **Method:** Candidate subunits were identified by their Pfam domains, including GatB_N (GatE and GatB), asparaginase (GatD), and amidase (GatA), and by jackhmmer searches with the *Sukunaarchaeum* subunits. Genomes without a detected asparaginase domain were searched for GatD homologs by direct sequence alignment.
- **Outputs:** The candidate amidotransferase genes of each genome and the domains detected in them.

## Validation

_None._

## Follow-ups

*If Sukunaarchaeum and most known relatives read the glutamine codon CAG mainly as glutamate…*

### Q1. Does resembling a glutamate tRNA help the CAG-reading tRNA bind the archaeal elongation factor?

How easily the genetic code changes depends on how many safeguards a tRNA must evade. One safeguard in pea chloroplasts is the bacterial-type elongation factor, which delivers tRNAs to ribosomes but rejects glutamine tRNA carrying glutamate [9]. The CAG-reading tRNAs of *Sukunaarchaeum* relatives might bind the archaeal elongation factor tightly because most match glutamate tRNAs at base pair 51:63, which tunes binding in the bacterium *Thermus thermophilus* [10]. An answer could show whether codon reassignment takes only a tighter-binding tRNA or also a less selective factor.

### Q2. Is CAG mistranslated as glutamate more often than CAA in microbes with the standard code?

Codons treated as exact synonyms may differ slightly in meaning even in ordinary microbes. Like archaea, most bacteria convert glutamate to glutamine on tRNA [11], and under some conditions mycobacteria substitute glutamate for glutamine at high rates [12]. In the bacterium *Acidithiobacillus ferrooxidans*, the CAG-reading tRNA shares structural features with glutamate tRNAs [13], so it might escape conversion more often than the CAA-reading tRNA. Such a bias could mean that *Sukunaarchaeum* turned a widespread error into a rule of its code.

## Data sources

### D1. Clade metagenome assemblies

Public metagenome assemblies and runs containing contigs of the *Sukunaarchaeum*-related genomes

- [ERZ1764467](https://www.ebi.ac.uk/ena/browser/view/ERZ1764467)
- [ERZ21818090](https://www.ebi.ac.uk/ena/browser/view/ERZ21818090)
- [ERZ925373](https://www.ebi.ac.uk/ena/browser/view/ERZ925373)
- [ERZ28654971](https://www.ebi.ac.uk/ena/browser/view/ERZ28654971)
- [ERZ28011780](https://www.ebi.ac.uk/ena/browser/view/ERZ28011780)
- [3300071366](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300071366)
- [3300045476](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300045476)
- [SRR23031602](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23031602)
- [GCA_041442895.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041442895.1/)
- [GCA_041443065.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041443065.1/)
- [GCA_041447055.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041447055.1/)

### D2. Control genomes

Archaeal and bacterial genomes used as standard-code and known-reassignment controls

- [GCA_030055615.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030055615.1/)
- [GCA_964347835.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964347835.1/)
- [GCA_019894715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_019894715.1/)
- [GCF_000091665.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000091665.1/)
- [GCF_000017185.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000017185.1/)
- [GCF_003550015.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003550015.1/)
- [GCF_000016525.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000016525.1/)
- [GCF_000012545.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000012545.1/)
- [GCA_000008085.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000008085.1/)
- [GCF_021057185.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_021057185.1/)
- [GCA_002438785.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002438785.1/)
- [GCA_002399785.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002399785.1/)
- [GCA_002404835.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002404835.1/)
- [GCA_018829335.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_018829335.1/)
- [GCA_035655375.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035655375.1/)
- [GCA_002483745.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002483745.1/)
- [GCA_000402355.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000402355.1/)
- [GCA_002404995.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002404995.1/)
- [GCA_002297045.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_002297045.1/)
- [GCA_027068385.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027068385.1/)
- [GCA_964577235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964577235.1/)
- [GCA_964480435.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964480435.1/)
- [GCA_038874355.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038874355.1/)
- [GCA_038874475.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038874475.1/)
- [GCA_020854825.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020854825.1/)
- [GCA_030606485.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_030606485.1/)

### D3. Sukunaarchaeum genome

Published genome of *Sukunaarchaeum*, 238 kb; its codons and tRNA genes were counted

- [AP040136](https://www.ncbi.nlm.nih.gov/nuccore/AP040136)

### D4. Reviewed Swiss-Prot proteins

35,368 reviewed protein chains of all archaea and ten bacterial model strains

### D5. GTDB r232 representatives

Representative archaeal genomes behind the tRNA(CUG) G1:C72 base rate and the *Sukunaarchaeum* codon counts

### D6. Pfam and Rfam models

Protein family models for conserved columns and the general tRNA model for tRNA calls

- [RF00005](https://rfam.org/family/RF00005)

## References

1. Shulgina & Eddy 2021, eLife. “A computational screen for alternative genetic codes in over 250,000 genomes.” Screening over 250,000 bacterial and archaeal genomes found five new arginine codon (AGG, CGA, CGG) reassignments, all bacterial, with no validated archaeal reassignments. [Link](https://doi.org/10.7554/elife.71402)
2. Fakih et al. 2026, Microbial Genomics. “A threonine-to-aspartate ACA codon reassignment in uncultivated Acidimicrobiales bacteria.” ACA was predicted to encode aspartate in a clade of uncultivated Acidimicrobiales, whose tRNA(UGU) lacks the G1:C72 threonine identity element. [Link](https://doi.org/10.1099/mgen.0.001896)
3. Melnykov 2026, bioRxiv. “New genetic codes in bacteria and archaea identified with a fast k-mer based algorithm.” A k-mer genome-screening method identified candidate new genetic code variants in bacteria and archaea, including the first archaeal sense-codon reassignment. Journal version: PNAS 123:e2610659123. [Link](https://doi.org/10.64898/2026.04.02.715157)
4. O’Donoghue et al. 2011, Proceedings of the National Academy of Sciences. “Rational design of an evolutionary precursor of glutaminyl-tRNA synthetase.” Archaeal *Methanothermobacter* GluRS preferred tRNAGln(CUG); an engineered variant acylated only this CAG-reading isoacceptor, suggested as a tool for reassigning freed codons in engineered *E. coli*. [Link](https://doi.org/10.1073/pnas.1117294108)
5. Harada et al. 2025, bioRxiv. “A cellular entity retaining only its replicative core: Hidden archaeal lineage with an ultra-reduced genome.” *Candidatus* Sukunaarchaeum mirabile, a deep-branching dinoflagellate-associated archaeon, had a 238-kb genome encoding mainly replication, transcription, and translation machinery, lacking metabolic pathways. Journal version: Current Biology 2026, doi 10.1016/j.cub.2026.09.042. [Link](https://doi.org/10.1101/2025.05.02.651781)
6. Sheppard et al. 2008, Nucleic Acids Research. “From one amino acid to another: tRNA-dependent amino acid biosynthesis.” Reviewed how most prokaryotes form Gln-tRNA and Asn-tRNA by amidotransferase-catalyzed amidation of misacylated Glu-tRNA or Asp-tRNA, coupling ammonia release with a tRNA-dependent kinase. [Link](https://doi.org/10.1093/nar/gkn015)
7. Giegé & Eriani 2023, Nucleic Acids Research. “The tRNA identity landscape for aminoacylation and beyond.” This review reported that bacterial tRNA-dependent amidotransferases recognized the U1–A72 pair of tRNA-Asn and tRNA-Gln, while G1–C72 in tRNA-Asp acted as an antideterminant. [Link](https://doi.org/10.1093/nar/gkad007)
8. Oshikane et al. 2006, Science. “Structural Basis of RNA-Dependent Recruitment of Glutamine to the Genetic Code.” The *Methanothermobacter thermautotrophicus* GatDE–tRNAGln structure showed tRNAGln recognition by indirect readout of D-loop shape complementarity, independent of the anticodon. [Link](https://doi.org/10.1126/science.1128470)
9. STANZEL et al. 1994, European Journal of Biochemistry. “Discrimination against misacylated tRNA by chloroplast elongation factor Tu.” Pea chloroplast elongation factor Tu bound charged glutamate tRNA but not glutamine tRNA mischarged with glutamate, whereas the *Escherichia coli* factor bound both. [Link](https://doi.org/10.1111/j.1432-1033.1994.tb19956.x)
10. Sanderson and Uhlenbeck 2007, RNA. “The 51–63 base pair of tRNA confers specificity for binding by EF-Tu.” One residue of *Thermus thermophilus* elongation factor Tu stabilized binding of tRNAs with guanine in T-stem pair 51:63, and mutating this pair changed the affinity of several tRNAs. [Link](https://doi.org/10.1261/rna.485307)
11. Nakamura et al. 2006, Science. “Ammonia Channel Couples Glutaminase with Transamidase Reactions in GatCAB.” Work on *Staphylococcus aureus* showed that GatCAB, which converts tRNA-bound glutamate to glutamine in most bacteria, recognized glutamine tRNA by its first base pair and D loop. [Link](https://doi.org/10.1126/science.1127156)
12. Javid et al. 2014, Proceedings of the National Academy of Sciences. “Mycobacterial mistranslation is necessary and sufficient for rifampicin phenotypic resistance.” Mycobacteria substituted glutamate for glutamine, and aspartate for asparagine, at high rates under specific growth conditions. [Link](https://doi.org/10.1073/pnas.1317580111)
13. Salazar et al. 2003, Proceedings of the National Academy of Sciences. “Coevolution of an aminoacyl-tRNA synthetase with its tRNA substrates.” In *Acidithiobacillus ferrooxidans*, the CAG-reading glutamine tRNA shared two structural elements and a glutamyl-tRNA synthetase with both glutamate tRNAs, whereas a second synthetase preferred the CAA-reading tRNA. [Link](https://doi.org/10.1073/pnas.1936123100)

## Related conjectures

- [66. A fungal mitochondrial code may split normally synonymous codons AGU and AGC between serine and arginine](../../01-genetic-codes/066-split-agu-agc-codon-pair/conjecture.md)
- [4. Some soil bacteria may read the glutamate codon GAA as a 23rd amino acid](../../01-genetic-codes/004-a-candidate-23rd-amino-acid/conjecture.md)
- [132. Some giant DNA elements of lake bacteria may read the isoleucine codon AUA mostly as leucine](../../01-genetic-codes/132-an-isoleucine-codon-at-leucine-sites/conjecture.md)
- [118. Some soil virus tRNAs may read the stop codon UAG as part of a four-nucleotide codon](../../01-genetic-codes/118-stop-codon-plus-one-nucleotide/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some archaea with extremely small genomes may translate the glutamine codon CAG mainly as glutamate (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/199

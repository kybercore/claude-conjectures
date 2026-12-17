---
id: 258
title: "Some algal RNA viruses may encode RNases that cut at trinucleotides their own genomes nearly lack"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Eukaryotic viruses", "Protists and algae", "DNA/RNA binding", "Immunity and defense", "RNA processing", "Marine", "Splicing and RNA processing", "DNA-binding and RNA-binding proteins", "Nucleases", "RNA viruses", "Algae", "Virology", "RNA biology", "Restriction without modification", "RNA viruses of algae", "Zinc-knuckle proteins", "RNA viruses (dinoRNAVs) of Symbiodiniaceae in corals and giant clams", "Microbes", "Genes and RNA", "Evolution", "Proteins", "Genomes", "RNA reads", "Protein databases", "Structures"]
related: [264, 212, 26, 85]
version: 1
released_at: "2026-12-17T16:21:33Z"
source: "https://conjectures.claude.com/genome-gazing/258"
---

# 258. Some algal RNA viruses may encode RNases that cut at trinucleotides their own genomes nearly lack

## Teaser

One virus of giant-clam algae nearly lacks UAU and UAA, and algal mRNA fragments joined to its RNA mostly begin at these same trinucleotides.

## Significance if true

Bacteria use restriction enzymes to cut foreign DNA at short sequences and usually protect their own DNA by methylation. If the conjecture is correct, some RNA viruses of the symbiotic algae in corals and giant clams would likewise use an enzyme to cut foreign RNA at particular trinucleotides. Their own RNA would be largely spared because it has lost nearly every copy of these targets, which differ among viral lineages. Different versions of the viral RNase would cut at different trinucleotides.

## Summary

Viral genomes can be depleted of short motifs [1], including the targets of host defenses [2][3][4]. Certain viruses also encode sequence-specific RNases [5], such as influenza PA-X, whose preferred motif is enriched in host but not viral mRNAs [6]. Genome assemblies now reveal that some Symbiodiniaceae viruses nearly lack one to three trinucleotides, which differ among viral lineages even within one host genus (Fig. 1a). This depletion occurs in 23 of 40 viruses that encode a predicted zinc-binding (zinc-knuckle) protein, but in only 6 of 47 relatives that do not (Fig. 1b). Moreover, RNA-seq reads from clams and corals show algal mRNA fragments joined to the RNA of several viruses that encode the protein. These fragments mostly begin at the trinucleotides that the joined virus lacks, as expected if the mRNAs are cut there. The zinc-knuckle protein may therefore be an RNase that cuts other RNA at these trinucleotides (Fig. 1a).

![Unlike a related virus, a virus with a zinc-knuckle gene nearly lacks UAU, so its proposed RNase would cut algal mRNA within UAU and largely spare its own RNA, and bars show that such depletion is more common with the gene and that algal fragments joined to one virus’s RNA begin at the third base of its missing trinucleotides far more often than by chance.](figures/figure.svg)

**Fig. 1.** Some RNA viruses of Symbiodiniaceae algae may encode a zinc-knuckle RNase that targets trinucleotides their genomes nearly lack. The target varies by lineage. (a) Unlike typical relatives, one virus from giant clams nearly lacks UAU (gold, drawn at illustrative positions) and UAA. Its proposed RNase (dashed) would cut algal mRNA after the second base of these trinucleotides and largely spare viral RNA. (b) One to three trinucleotides are missing (depleted to at most 10% of expected copies) from 23 of 40 viruses with the predicted zinc-knuckle gene and 6 of 47 relatives without it (control), although shared descent could explain this association. (c) In RNA-seq reads, 103 of 145 algal mRNA fragments joined to the clam virus’s RNA begin at the third base of UAU or UAA, compared with 1.9 expected by chance from simulated junctions (control). Only junctions without microhomology (nucleotides shared by both RNAs) are counted. Other viruses, some with weaker results, are not plotted.

## Outcome

_None._

## Evidence

### E1. Genome assemblies of algal RNA viruses link a predicted zinc-knuckle gene to the near absence of one to three trinucleotides.

A virus could escape its own RNase by losing the target trinucleotide from every reading frame. Such losses were sought in the RNA viruses that infect Symbiodiniaceae [7]. A trinucleotide was counted as missing if a genome had at most 10% of the copies expected from its proteins and codon usage. By this criterion, trinucleotides were missing from 23 of 40 viruses with the zinc-knuckle gene (carriers) but from only 6 of 47 related noncarriers (*P* = 1 × 10⁻⁵; Fig. 2). The association recurred in a second set of viral species from newer sequencing data (45 of 59 carriers, compared with 2 of 54 noncarriers, with expected copies taken from dinucleotide counts; Fig. 2). The association also appeared, at a looser cutoff of 35%, in a phylogenetically controlled test of 80 viral species (Pagel’s test, *P* = 2 × 10⁻⁵). When the synonymous codons of a separately drawn set of 80 species from the same genomes were shuffled as a control, the losses disappeared. Together, these analyses show that trinucleotide loss tends to accompany the zinc-knuckle gene, as expected if this gene encodes an RNase.

![Bars beside viral genomes drawn with and without the gene show that trinucleotides are nearly absent from 23 of 40 viruses with the zinc-knuckle gene versus 6 of 47 without it, and from 45 of 59 versus 2 of 54 in a second set.](figures/ev-gene-chart.svg)

**Fig. 2.** In RNA viruses of Symbiodiniaceae algae, trinucleotide loss tends to accompany a predicted zinc-knuckle gene, although shared descent could explain this association. Bars show the percentage of viruses nearly lacking one to three trinucleotides, defined as having at most 10% of the copies expected from their proteins and codon usage (upper panel) or dinucleotide counts (lower panel). The upper panel compares viruses with the gene (carriers, 23 of 40, 57.5%) and related viruses without it (noncarriers, the control, 6 of 47, 12.8%). The lower panel compares carriers (45 of 59, 76.3%) and noncarriers (2 of 54, 3.7%) among additional species from newer sequencing data.

**Limitations.** Shared viral descent remains a strong rival explanation for the trinucleotide losses. The polymerase gene, a marker of descent, predicted which trinucleotides were lost about as well as the zinc-knuckle gene.

- **Data:** IMG/VR v4.1; Logan SRA assemblies
- **Inputs:** The first set comprised 104 nearly complete viral genomes, including 40 carriers from IMG/VR v4.1 and Logan assemblies of public SRA runs. The second comprised 126 further species from SRA runs released in 2026, assembled from the public reads with a custom program. The phylogeny used 80 species with complete polymerases from Logan and IMG/VR.
- **Method:** Carriers were identified by a cysteine and histidine pattern and by sequence profiles. Non-carriers counted as related if they had a blastp polymerase match (E below 10⁻¹⁰), an exploratory filter that excluded 17 genomes. The second set omitted distant non-carriers and those from plankton runs. Custom programs then counted trinucleotides, excluding stop codons and near-identical genomes. The 10% cutoff, specified in advance, also required at least 20 expected copies, Poisson *P* below 10⁻⁸, and an opposite-strand count of at least 0.6 of expectation. The exploratory 35% cutoff used expectations from dinucleotide counts, required at least six expected copies, ignored the opposite strand and used a slightly different set of non-carriers. A similarly loose rule was applied to 400 codon-shuffled genomes. To compare the gene with descent, a carrier’s missing trinucleotides were also predicted from the virus with the most similar zinc-knuckle gene or polymerase.
- **Outputs:** The carrier status and the observed and expected trinucleotide counts of each genome, and the protein identity and overlap of missing trinucleotides for each pair of viruses.

### E2. In RNA-seq reads from giant clams and corals, algal mRNA fragments joined to RNA from several gene carriers mostly begin at each carrier’s missing trinucleotides.

If the zinc-knuckle protein is an RNase, algal mRNAs should be cut at the trinucleotides that the infecting virus lacks. These cuts were sought indirectly, in RNA-seq reads spanning a junction between viral RNA and an algal mRNA fragment. Tracing such a fragment to its source mRNA reveals the trinucleotide at which the fragment begins (its breakpoint; Fig. 3a). In the giant clam *Tridacna maxima*, one carrier nearly lacks UAU and UAA in every reading frame. Junctions recurred at four sites in this viral genome, and most traced fragments joined there (286 of 324) began at UAU or UAA. Such junctions could arise without cutting, by template switching at nucleotides shared by both RNAs (microhomology). However, even where microhomology was absent, most breakpoints fell at UAU or UAA (103 of 145 junctions, compared with 1.9 expected by chance; Figs. 1c, 3b). In the coral *Stylophora pistillata*, different carriers lack different trinucleotides, and the breakpoints varied accordingly. At sites of recurrent junctions, 299 of 370 traced breakpoints matched the trinucleotides missing from the joined carrier, whereas only 17 matched those missing from another carrier (Fig. 3b). Matches to the joined carrier also exceeded chance in newer coral data. For several carriers, the breakpoints thus tend to lie where the proposed RNase would cut.

![Beside a drawn read that joins viral RNA to an algal mRNA fragment at the third base of UAU, bars show that 103 of 145 algal fragments in a giant clam begin within the joined carrier’s missing trinucleotides, against 1.9 expected by chance, and that 299 of 370 do in a coral, against 17 within another carrier’s.](figures/ev-joints-chart.svg)

**Fig. 3.** Algal mRNA fragments joined to RNA from several carriers (viruses with the zinc-knuckle gene) mostly begin within trinucleotides that each carrier nearly lacks. (a) For a read spanning a junction, the trinucleotide spanning the breakpoint in the source mRNA (two bases before, one after) marks a proposed, unobserved RNase cut. (b) At *Tridacna maxima* junctions without microhomology (nucleotides shared by both RNAs), 103 of 145 fragments (71%) begin within UAU or UAA, compared with 1.9 (1.3%) expected by chance (simulated control). At recurrent *Stylophora pistillata* junctions, 299 of 370 fragments (81%) begin within the joined carrier’s missing trinucleotides, whereas 17 (4.6%) begin within those of another carrier (control).

**Limitations.** The junctions could come from an algal nuclease rather than the proposed viral RNase. Algal–algal mRNA junctions did not increase consistently at missing trinucleotides with carriers; three coral studies refuted the predicted increase, counting only adequately powered studies.

- **Data:** Giant clam RNA-seq; Coral RNA-seq; Algal and animal genomes
- **Inputs:** RNA-seq runs came from *Tridacna maxima* (30 poly(A) runs, PRJNA579426), *Stylophora pistillata* (PRJNA681108, PRJNA1475769; 16 runs and five gene variants for the recurrent sites), *Pocillopora damicornis* (PRJNA1072965, PRJNA1065319) and other corals. The newer runs, released in 2026, came from 14 studies, including one of *Pocillopora acuta* (PRJNA1429816). Cultured algae were *Cladocopium goreaui* (PRJNA1092428) and *Cladocopium* C1 (PRJNA295075). Algal and animal genome assemblies included *Symbiodinium microadriaticum* (GCA_001939145.1).
- **Method:** Custom programs traced deduplicated fragments to their source mRNAs, and only traced fragments were counted. Chance was estimated at random positions in these mRNAs or, for junctions without microhomology, by simulation. The newer runs were scored at the 35% cutoff. RNA ends were examined in 104 coral runs, a virus-rich clam and small RNA from *Montipora* embryos. Junctions between two algal mRNAs were counted in whole runs. In three coral studies (PRJNA970794, PRJNA1475769, PRJNA1202945), their excess counted as a refutation if it was below a quarter of that in a positive-control *S. pistillata* run. This criterion and the stated predictions were specified in advance, and other analyses were exploratory.
- **Outputs:** The viral site and breakpoint trinucleotide of each traced junction, and counts of junctions between algal mRNAs by run and trinucleotide.

### E3. In coral sequencing data, carriers with dissimilar zinc-knuckle genes lack different trinucleotides even within one algal host genus, arguing against selection by a single genus-wide algal enzyme.

The viruses could have lost trinucleotides to escape an algal enzyme rather than a viral one. If one enzyme acts throughout an algal genus, the viruses that infect this genus should all lack the same trinucleotides. If the enzyme is instead the zinc-knuckle protein, the missing trinucleotides should vary with its gene. To distinguish these cases, viruses were assigned to hosts using coral sequencing runs dominated by one algal genus. Within a genus (mostly *Symbiodinium*), carriers with dissimilar genes had few missing trinucleotides in common (mean Jaccard overlap 0.085 on a scale of 0 to 1; Fig. 4). By contrast, carriers with similar genes lacked nearly the same trinucleotides, whether they shared a host genus (overlap 0.95) or not (0.875; Fig. 4). Overall, sharing a host genus did not significantly raise the overlap (permutation test, *P* = 0.17). A genus-wide enzyme should also affect noncarriers, yet 18 of 19 noncarriers from *Symbiodinium* retained every trinucleotide. Within the genera sampled, the missing trinucleotides therefore follow the viral lineage.

![Columns above pairs of viruses drawn in their algal hosts show that the overlap of missing trinucleotides is 0.085 for 52 pairs with dissimilar zinc-knuckle genes in the same host genus, far below the 0.7 or more expected from a genus-wide algal enzyme, whereas control pairs with similar genes reach 0.95 within a host genus (20 pairs) and 0.875 across host genera (8 pairs).](figures/ev-host-chart.svg)

**Fig. 4.** Carriers (viruses with a zinc-knuckle gene) share few missing (strongly depleted) trinucleotides when these genes are dissimilar. Bars show mean Jaccard overlap, the fraction of a pair’s missing trinucleotides that both carriers lack. Within one algal host genus, pairs with dissimilar genes (under 50% identical) overlap by 0.085 (left), below the minimum of 0.7 expected from selection by a genus-wide algal enzyme (dashed bar). Control pairs with similar genes (at least 65% identical) overlap by 0.95 within a host genus (middle) and 0.875 across genera (right).

**Limitations.** An algal enzyme that differs among species or strains remains a strong rival explanation. Trinucleotide losses may reflect viral descent, not the zinc-knuckle gene, because dissimilar genes nearly always accompany dissimilar polymerases. In *Cladocopium*, 6 of 8 viruses without the zinc-knuckle gene (counting those with an unrelated gene family) lacked trinucleotides, and one shared a co-occurring carrier’s losses.

- **Data:** IMG/VR v4.1; Logan coral assemblies; Symbiodiniaceae genome assemblies
- **Inputs:** The 80 viral species came from Logan contigs and IMG/VR v4.1. Hosts were assigned using 17 Symbiodiniaceae genome assemblies and one of *Polarella* (INSDC) and Logan assemblies of 1,445 public coral runs, 1,008 of them dominated by one algal genus. Differences between algal strains were sought in reads from three *Acropora palmata* colonies.
- **Method:** Custom programs assigned hosts to 52 viruses from runs with at least 200 genus-specific 25-mers and at least 95% of distinct 25-mers from one genus. In these viruses, a missing trinucleotide had at most 35% of its expected copies in the two shifted reading frames (Poisson *P* below 10⁻⁴) and at most 45% of the dinucleotide-based expectation genome-wide. Controls were codon-shuffled genomes, permuted genus labels and simulated genus-wide losses. Minimum sample sizes and overlap thresholds (at least 0.7 for a genus-wide enzyme, at most 0.2 for a viral RNase) were specified in advance. Counting viruses with an unrelated gene family as non-carriers was exploratory.
- **Outputs:** The host genus of each virus and run, and the mean overlap of missing trinucleotides by gene identity and host genus.

### E4. In structure models, part of the zinc-knuckle protein loosely resembles the RNase T1 active site, but models with RNA do not favor the missing trinucleotides.

To act as the proposed RNase, the zinc-knuckle protein would need both an active site and a means of recognizing its target. The protein’s two predicted knuckles (zinc-binding loops) have their nearest homologs in retroelements, and a Pfam-A search did not find any known nuclease domain. However, the second knuckle almost always retains an arginine and two histidines in addition to its predicted zinc ligands (403 of 405 sequences). In ESMFold2 models, this arginine and one histidine overlie two active-site residues of RNase T1 (Arg77 and His92). To test target recognition, variants of the protein were modeled with RNA containing different trinucleotides. At least 70% of variants were expected to favor the trinucleotides missing from their virus, but at most 1 of 10 did. A clue to specificity came instead from the sequences of 95 variants, in which one residue covaried with the first nucleotide of each virus’s most depleted trinucleotide. This residue and a second one together predicted the first two nucleotides of that trinucleotide in all 14 further variants, compared with about 6 expected by chance. A comparable rule for the third nucleotide was not found, so the two residues narrow the range of possible trinucleotides but do not specify one.

**Limitations.** Structural resemblance does not show RNase activity, and the protein could instead recruit an algal nuclease. The proposed active site lacks RNase T1’s catalytic glutamate and contacts the target phosphate in only 2 of 73 models.

- **Data:** Pfam-A; Pfam HH-suite library; PDB
- **Inputs:** The domain search used 300 variants of the protein, the residue associations used 95, and the conservation count used 405 sequences. The databases were Pfam-A (September 2026), a Pfam 38 HH-suite library and 25,934 PDB entries.
- **Method:** Homologs were sought with hhsearch and jackhmmer (three rounds, E below 10⁻³). Structures with two or three zinc ions were predicted with ESMFold2 and OpenDDE, and models with RNA contained either a missing trinucleotide or a control trinucleotide. In an exploratory analysis, ESMFold2 models (pLDDT 79–88) were compared with RNase T1, one of 16 selected nucleases. A custom program scanned the PDB for the same arrangement with a 10-residue backbone template (RMSD at most 1.3 Å). The first predictive residue lies in the helix between the knuckles, and the other lies in the second knuckle. The choice of the helix residue was exploratory, but the prediction rules were fixed before further variants were tested.
- **Outputs:** The residue positions and RNA contacts in each model, the template fit of each PDB entry, and the residues and missing trinucleotides of each protein variant.

## Validation

_None._

## Follow-ups

*If some Symbiodiniaceae viruses encode an RNase that cuts at trinucleotides their genomes nearly lack…*

### Q1. Does the RNase let a resident virus exclude rivals that still carry its target trinucleotides?

An enzyme that distinguishes self from foreign RNA could determine which viruses can share a cell. Some Symbiodiniaceae RNA viruses appear to infect persistently [8] and might repel newcomers, much as bacteriophage ΦPA3 uses a sequence-specific endonuclease against a coinfecting phage [9]. Newcomers that lack the same trinucleotide would largely be spared, so competition could favor an RNase that cuts a different one. Such rivalry could explain why targets differ among viral lineages and might make some infections protective for the alga.

### Q2. Does weak off-target cutting let the RNase evolve new targets without destroying its own virus?

Nucleases aimed at foreign sequences must evolve without harming their owners, yet one mutation could turn this RNase against its virus. The RNase MazF of the bacterium *Candidatus* Desulforudis audaxviator weakly cuts two single-base variants of its target [10]. Selection against similar cuts could clear future targets from the viral genome, much as many prokaryotes avoid sites of some of their own restriction enzymes [11]. One virus nearly lacks both UAU and UAA, and such cases might show targets shifting one base at a time.

## Data sources

### D1. Giant clam RNA reads

RNA of *Tridacna maxima*, *Tridacna squamosa*, and *Tridacna crocea* with their algae

- [PRJNA579426](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA579426)
- [SRR12486146](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12486146)
- [SRR12486147](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12486147)
- [SRR12486150](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12486150)
- [SRR12486156](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12486156)
- [PRJNA1165945](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1165945)
- [SRR30861281](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30861281)
- [PRJNA750310](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA750310)
- [SRR15276491](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15276491)
- [SRR15276492](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15276492)
- [SRR15276493](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15276493)
- [SRR15276496](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15276496)
- [SRR13022179](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13022179)

### D2. Coral RNA reads

RNA of *Stylophora pistillata* and *Pocillopora damicornis* with their algae, plus further coral runs and cultured *Cladocopium goreaui*

- [PRJNA681108](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA681108)
- [SRR13196818](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13196818)
- [PRJNA1475769](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1475769)
- [SRR39036467](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39036467)
- [PRJNA1072965](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1072965)
- [SRR27853919](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27853919)
- [SRR27853921](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27853921)
- [SRR27853927](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27853927)
- [SRR27853930](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27853930)
- [PRJNA1065319](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1065319)
- [SRR13196843](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13196843)
- [PRJNA970794](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA970794)
- [SRR8386734](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8386734)
- [PRJNA1189141](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1189141)
- [PRJNA1092428](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1092428)
- [SRR7067623](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7067623)
- [SRR7067732](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7067732)
- [SRR7067767](https://www.ncbi.nlm.nih.gov/sra/?term=SRR7067767)

### D3. Further coral reads

Raw coral and zoanthid (*Zoanthus sansibaricus*, *Palythoa grandis*) RNA reads used for further junction counts, plus cultured *Cladocopium* C1

- [PRJNA1202945](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1202945)
- [PRJNA1313875](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1313875)
- [PRJNA1429816](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1429816)
- [PRJNA1494117](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1494117)
- [PRJNA1177827](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1177827)
- [PRJNA834622](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA834622)
- [PRJNA1467703](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1467703)
- [PRJNA1441658](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1441658)
- [PRJEB52301](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB52301)
- [PRJNA1533899](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1533899)
- [PRJNA1435796](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1435796)
- [PRJNA1123499](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1123499)
- [PRJNA1452292](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1452292)
- [PRJNA1414119](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1414119)
- [PRJEB107474](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB107474)
- [PRJNA1496434](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1496434)
- [PRJNA295075](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA295075)

### D4. Algal and coral assemblies

*Symbiodinium*, *Durusdinium*, *Stylophora*, and *Pocillopora* genome assemblies

- [GCA_003297005.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003297005.1/)
- [GCA_905221615.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905221615.1/)
- [GCA_001939145.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_001939145.1/)
- [GCA_963970005.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963970005.1/)
- [GCF_002571385](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002571385/)
- [GCF_003704095](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_003704095/)

### D5. IMG/VR coral virus datasets

IMG/VR v4.1 datasets containing counted coral and clam algal virus genomes

- [3300008006](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008006)
- [3300008015](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008015)
- [3300008016](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008016)
- [3300008030](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008030)
- [3300008031](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008031)
- [3300008033](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008033)
- [3300008037](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008037)
- [3300008040](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008040)
- [3300008041](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008041)
- [3300008042](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008042)
- [3300008043](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008043)
- [3300008044](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300008044)
- [3300022595](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300022595)
- [3300022596](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300022596)
- [3300022597](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300022597)
- [3300022598](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300022598)
- [3300022599](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300022599)
- [3300022600](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300022600)
- [3300027103](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027103)
- [3300027264](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027264)
- [3300027507](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300027507)

## References

1. Poirot et al. 2019, Journal of Virology. “A Puzzling Anomaly in the 4-Mer Composition of the Giant Pandoravirus Genomes Reveals a Stringent New Evolutionary Selection Process.” Analyzing 4-mer composition of pandoravirus dsDNA genomes, the study found AGCT totally absent in *Pandoravirus dulcis* and *P. quercus* and strongly underrepresented in other strains. [Link](https://pubmed.ncbi.nlm.nih.gov/31534042/)
2. Takata et al. 2017, Nature. “CG dinucleotide suppression enables antiviral defence targeting non-self RNA.” Showed that suppression of CG dinucleotides enables an antiviral defense that targets non-self RNA. [Link](https://doi.org/10.1038/nature24039)
3. Rusinov et al. 2018, BMC Genomics. “Avoidance of recognition sites of restriction-modification systems is a widespread but not universal anti-restriction strategy of prokaryotic viruses.” Across about 3400 prokaryotic virus genomes, restriction-site avoidance appeared in dsDNA and ssDNA phages, whereas ssRNA and dsRNA phages showed no detectable under-representation of recognition sites. [Link](https://doi.org/10.1186/s12864-018-5324-3)
4. Nikolic et al. 2025, Biology Letters. “A bacterial toxin–antitoxin system as a native defence element against RNA phages.” The trinucleotide cut by MazF was mildly depleted in RNA phages of *Escherichia coli*. [Link](https://doi.org/10.1098/rsbl.2025.0080)
5. Piešiniene et al. 2004, Nucleic Acids Research. “The sequences and activities of RegB endoribonucleases of T4-related bacteriophages.” Across 36 T4-related phages, nearly all carried *regB* homologs, and RegB nucleases of T4, RB69, TuIa and RB49 differed in activity toward GGAG and GGAU motifs. [Link](https://pubmed.ncbi.nlm.nih.gov/15486207/)
6. Gaucherand et al. 2023, Nature Microbiology. “Cut site preference allows influenza A virus PA-X to discriminate between host and viral mRNAs.” Examined how the influenza A virus endonuclease PA-X distinguishes host from viral mRNAs, finding its preferred tetranucleotide enriched in human but not influenza transcripts and optimal cut sites selected against when inserted in the viral genome, and attributing the discrimination to a cut site preference. [Link](https://doi.org/10.1038/s41564-023-01409-8)
7. Veglia et al. 2023, Communications Biology. “Endogenous viral elements reveal associations between a non-retroviral RNA virus and symbiotic dinoflagellate genomes.” Described RNA viruses of coral symbionts (dinoRNAVs), their two known genes, and endogenous copies in dinoflagellate genomes. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10235124/)
8. Grupstra et al. 2022, The ISME Journal. “Thermal stress triggers productive viral infection of a key coral reef symbiont.” In heat-treated *Pocillopora* corals, changes in viral capsid variants suggested that some Symbiodiniaceae RNA viruses switched from persistent to productive infection. [Link](https://doi.org/10.1038/s41396-022-01194-y)
9. Birkholz et al. 2024, Science. “An intron endonuclease facilitates interference competition between coinfecting viruses.” A homing endonuclease of bacteriophage ΦPA3 targeted a specific sequence in the coinfecting phage ΦKZ and prevented assembly of that phage’s progeny. [Link](https://doi.org/10.1126/science.adl1356)
10. Tamiya-Ishitsuka et al. 2021, Frontiers in Microbiology. “Conserved Amino Acid Moieties of Candidatus Desulforudis audaxviator MazF Determine Ribonuclease Activity and Specificity.” The sequence-specific RNase MazF of *Candidatus* Desulforudis audaxviator preferentially cut UACAAA and weakly cut UACGAA and UACUAA. [Link](https://doi.org/10.3389/fmicb.2021.748619)
11. Rusinov et al. 2015, BMC Genomics. “Lifespan of restriction-modification systems critically affects avoidance of their recognition sites in host genomes.” Prokaryotic genomes avoided the sites of their own orthodox Type II restriction–modification systems in about half of cases, more often for long-resident than for recently acquired systems. [Link](https://doi.org/10.1186/s12864-015-2288-4)

## Related conjectures

- [264. Phages may encode solitary restriction enzymes that target sites missing from their own genomes](../../02-gene-editors/264-solitary-phage-nucleases/conjecture.md)
- [212. Maverick viruses integrated in hagfish chromosomes may encode a restriction enzyme that cuts the sequence GTNAC](../../06-mobile-dna/212-predicted-restriction-enzyme-in-hagfish/conjecture.md)
- [26. Human cells may religate and translate mRNAs cleaved by the antiviral enzyme RNase L](../../04-central-dogma/026-possible-religation-of-cleaved-mrnas/conjecture.md)
- [85. RNA of some toti-like viruses may enter the nucleus and acquire host exons by trans-splicing](../../03-splicing/085-host-exons-on-viral-rna/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Some algal RNA viruses may encode RNases that cut at trinucleotides their own genomes nearly lack (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/258

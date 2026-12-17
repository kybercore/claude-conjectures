---
id: 257
title: "Many BEL/Pao retrotransposons may use RNA splicing to build their own reverse transcription primers"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Invertebrates", "Vertebrates", "RNA processing", "Mobile elements", "Splicing and RNA processing", "Mobile genetic elements", "Retroelements", "Introns and inteins", "RNA biology", "BEL/Pao retrotransposons", "reverse transcription priming", "LTR introns", "Animals, cnidarians to frogs (BEL/Pao retrotransposons)", "Animals", "Genes and RNA", "Evolution", "Genomes", "RNA reads", "DNA reads"]
related: [141, 150, 320, 110]
version: 3
released_at: "2026-12-17T16:56:39Z"
source: "https://conjectures.claude.com/genome-gazing/257"
---

# 257. Many BEL/Pao retrotransposons may use RNA splicing to build their own reverse transcription primers

## Teaser

In thousands of copies, the site where tRNA primers normally bind is instead complementary to the element’s own RNA, usually across a predicted splice junction.

## Significance if true

Retroviruses and related retrotransposons need a primer to copy their RNA into DNA. Most use a host tRNA, although some prime themselves with the first bases of their transcript. The BEL/Pao retrotransposons of animals are thought to use a tRNA. If the conjecture is correct, many would instead prime themselves, usually with a sequence that spans two exons. Splicing, best known for assembling mRNAs, could thus also build a primer from a retrotransposon’s own RNA.

## Summary

BEL/Pao elements are widespread in animals [1][2], and their primer-binding site (PBS) is thought to pair with a tRNA [3][4], such as tRNA-Tyr in the silkworm element Pao [5]. However, some mosquito elements reportedly lack this site, perhaps because they replicate by another mode or use truncated tRNAs [6]. In one frog element, the site is complementary to the adjacent long terminal repeat (LTR) [7]. A similar pairing enables self-priming in Tf1 [8], a yeast retrotransposon with vertebrate relatives [9]. Genome assemblies from corals to frogs now reveal thousands of BEL/Pao copies in which splicing out a predicted LTR intron would create a junction exactly complementary to the PBS (Fig. 1a). When consensus splice sites are required, 10.9% of BEL/Pao PBSs in 258 animal genomes have this match, compared with 0.017% of control sites inside the elements (Fig. 1b). Where tested, most predicted junctions appear in RNA, and the matching PBSs almost never pair fully with a nuclear tRNA’s 3′ end. Many BEL/Pao elements may thus prime reverse transcription with their own RNA rather than a host tRNA, through pairing that usually spans a splice junction.

![A drawing contrasts a host tRNA priming new DNA at a retrotransposon's primer-binding site with a spliced BEL/Pao RNA that is proposed to fold back, be cut and act as its own primer, and bars show that 10.9% of BEL/Pao primer-binding sites match such a junction, against 0.017% of internal control sites and 1 of 5,952 Ty3/mdg4 and Ty1/copia sites, and that 0 of 2,834 junction-matched sites pair fully with a tRNA, against 4,404 of 5,691 tRNA-type sites.](figures/figure.svg)

**Fig. 1.** Many BEL/Pao retrotransposons may prime their own reverse transcription. (a) In most long terminal repeat (LTR) retrotransposons, a host tRNA pairs with the primer-binding site (PBS, yellow) to prime reverse transcription. In many BEL/Pao elements, from corals to frogs, splicing out an LTR intron would create an 11-nucleotide junction sequence exactly complementary to the PBS. The RNA could then fold back and be cut to form the primer. Dashed lines mark predicted or proposed features. (b) In 258 animal genomes, 5,585 of 51,101 BEL/Pao PBSs (10.9%) are junction-matched, meaning complementary to a junction predicted from consensus splice sites in their own LTR, compared with 0.017% of internal control sites from the same elements and 1 of 5,952 Ty3/mdg4 and Ty1/copia retrotransposon PBSs. (c) Nuclear tRNA 3′ ends pair fully (at least 11 nucleotides) with 4,404 of 5,691 tRNA-type PBSs, the positive control defined by TGG within 6 nucleotides of the LTR, but with none of 2,834 junction-matched PBSs (1 of 5,281 in a separate analysis).

## Outcome

_None._

## Evidence

### E1. Genome assemblies from corals to frogs contain thousands of BEL/Pao copies whose PBS is exactly complementary to a predicted splice junction in their own LTR.

In a survey of 258 animal genomes, 10.9% of BEL/Pao PBSs exactly matched a junction predicted from consensus splice sites in the adjacent LTR, compared with 0.017% of internal control sites (Fig. 2). This enrichment of about 640-fold fell to 27-fold when any GT–AG intron was allowed. In Ty3/mdg4 and Ty1/copia retrotransposons, by contrast, only 1 of 5,952 PBSs matched a consensus junction (Fig. 1b). Reversed controls, the BEL/Pao PBSs read backward, also rarely matched (34 of 51,101). About a quarter of all BEL/Pao PBS–LTR pairings involved an uninterrupted stretch of the LTR instead of a junction. Both kinds of pairing recurred in 248 genomes of other species, where 5,179 of 68,628 PBSs matched a consensus junction, 513 times the rate at internal control sites (Fig. 2). Finally, self-priming should leave mutations where the pairing ends. The RNA would be cut there, forcing the first DNA strand to switch templates, and errors made at this switch would then enter both LTRs of the new copy. This prediction was tested in 699 element families from 223 further, mostly invertebrate genera. In 34 of these families, the two LTRs shared a new substitution at the last paired nucleotide, compared with 9.2 expected by chance (*P* = 3 × 10⁻¹⁰). This excess supports self-priming but not a role for splicing, because the excess was larger in families that pair without splicing.

![Under a drawing of a PBS facing a predicted splice junction, bars show that 10.9% of BEL/Pao PBSs in 258 animal genomes match such a junction, against 0.017% of internal control sites, and that 7.5% do in 248 further genomes, 513 times the control rate.](figures/ev-match-chart.svg)

**Fig. 2.** Thousands of BEL/Pao primer-binding sites (PBSs) are exactly complementary to a predicted splice junction in their own long terminal repeat (LTR). The drawing shows how splicing would create this 11-nucleotide match. Bars compare how often PBSs and internal controls, which are other sites inside the same retrotransposons, match junctions predicted from consensus splice sites. In 258 animal genomes, 10.9% of PBSs match, compared with 0.017% of internal controls. This enrichment of about 640-fold falls to 27-fold when any GT–AG intron is allowed. In 248 further genomes, 7.5% of PBSs match, 513 times the rate of internal controls.

**Limitations.** The excess of shared substitutions could arise without self-priming, from errors at the end of any duplex. The main substitution measure fell short of its prediction, as did two further tests, including one in fish and frogs.

- **Data:** NCBI animal genome assemblies
- **Inputs:** The survey covered 51,101 BEL/Pao copies with two LTRs in 258 NCBI assemblies, five of which also supplied the Ty3/mdg4 and Ty1/copia elements. The 248 further assemblies were released from September 2025 to December 2026. Matches were counted by family in 32 assemblies, including those of zebrafish (GCF_049306965.1), *Xenopus tropicalis* (GCF_000004195.4), Pacific oyster (GCF_963853765.1), and the coral *Acropora palmata* (GCF_964030605.1). Substitutions were mapped in 223 mostly invertebrate genera and in 230 genera of fish and frogs. Data on transcription start sites came from *Nematostella*, sea urchin (SRP311353), zebrafish (ERP172268 and SRP145615), and eight bivalve element families.
- **Method:** Elements were found with jackhmmer, and LTR boundaries were set from flank alignments and target-site duplications. The PBS, taken as 11 nucleotides starting 0–2 nucleotides after the 5′ LTR, was tested against each junction with a custom program. A consensus junction joined a consensus-like GT donor to an AG acceptor preceded by a sequence of at least 60% pyrimidines. Controls included up to 40 internal sites per element and the reversed sequence of each PBS. Shared substitutions were counted in copies 99% identical to their nearest relative. This secondary measure, one of three measures tested, was chosen using 125 other genomes. The looser (GT–AG) rule and the tests of intronless copies, compensatory changes, and first-exon conservation were specified in advance, as were the main measure of substitutions and the thresholds for the further genomes.
- **Outputs:** Junction matches were tallied by copy, family, and genome, and shared substitutions at the last paired nucleotide were tallied by family.

### E2. Nuclear tRNA sequences show that the 3′ end of a tRNA, the conventional primer, is almost never fully complementary to the junction-matched PBSs tested.

The PBSs of about half of the junction-matched copies were compared with 18,999 nuclear tRNAs. None of these PBSs paired with 11 or more nucleotides at the 3′ end of a tRNA, whereas most conventional, tRNA-type PBSs did (Figs. 1c, 3). A separate analysis of 5,281 junction-matched copies found only one whose PBS matched a tRNA (Fig. 3). Other parts of a tRNA could also serve as primers, given that most PBSs of fungal *Helenus* elements are complementary to the anticodon loops of spliced tRNAs [10]. However, junction-matched PBSs paired with internal tRNA positions or the ends of tRNA halves no more often than reversed controls did. A wider search of host RNAs likewise found no clear enrichment of matches to any class. Finally, a primer can leave a trace of its sequence in the DNA just past the PBS, as host tRNA did in 14 tRNA-type families. None of the 1,315 junction-matched families examined carried such a trace of a host RNA. Instead, 60 of these families, nearly all from invertebrates, carried a trace of their own spliced first exon, which is part of the proposed primer. Together, these results argue against priming by any of the host RNAs examined.

![Bars beside drawings of a paired and an unpaired tRNA show that 77% of tRNA-type PBSs pair fully with a tRNA 3′ end, against 0 of 2,834 and 1 of 5,281 junction-matched PBSs.](figures/ev-trna-chart.svg)

**Fig. 3.** Nuclear tRNA 3′ ends almost never pair fully with the tested junction-matched primer-binding sites (PBSs), each complementary to a predicted splice junction of its own BEL/Pao retrotransposon. In the positive control (top), 4,404 of 5,691 copies (77%) with a conventional, tRNA-type PBS show full pairing, defined as at least 11 contiguous nucleotides (nt) complementary to a tRNA 3′ end. In contrast, none of 2,834 junction-matched copies shows full pairing, and a separate analysis found one tRNA match among 5,281 such copies (bottom). Dashed lines mark the proposed pairing between the PBS and the junction.

**Limitations.** A host primer could have been missed because some tRNAs went untested. About half of surveyed copies had neither a tRNA-type PBS nor exact predicted self-pairing, so lacking a tRNA match does not establish self-priming.

- **Data:** NCBI genome assemblies; tRNAscan-SE tRNA annotations
- **Inputs:** The 2,834 junction-matched copies came from 63 species in five phyla, and 5,691 tRNA-type copies served as the positive control. The 18,999 distinct nuclear tRNAs came from 23 assemblies, of which 18 had NCBI tRNAscan-SE annotations and 5 were annotated by similarity. The wider search (1,711 distinct junction-matched PBSs) and the search for traces used 258 genomes.
- **Method:** Mature tRNA sequences were built by removing introns and adding CCA. Exact 11-nucleotide complements of each PBS were then sought at full or shortened 3′ ends, at internal positions, and at the ends of tRNA halves. Reversed controls were the same sequences, reversed but not complemented. In the wider search, distinct PBSs and their reversed controls were compared with each class of host RNA. Traces were read, without predicting their sequence, where the DNA departed from the element’s sequence just past the pairing. The threshold for host RNA classes and the test of trace length were specified in advance.
- **Outputs:** Each copy was scored by its longest contiguous pairing with a tRNA, and the fraction reaching 11 nucleotides was calculated for each PBS type.

### E3. RNA-seq data from zebrafish, *Xenopus*, and bivalves contain most of the predicted splice junctions, which form mainly in the 5′ LTR.

Public sequencing runs contained 279 of 302 predicted junctions, compared with 27 of 110 control junctions with similar splice-site scores (Fig. 4a) (25 of the 27 were in *Aedes* mosquito families). Because genomic copies that lack the intron can mimic splicing, RNA was compared with DNA in 14 species. Although 214 of the 302 junctions did appear in DNA, 166 of the 302 gave at least tenfold more signal in RNA. In zebrafish RNA, 96.5% of long reads across the 5′ LTR were spliced, compared with 0.4% of those across the 3′ LTR (Fig. 4b), and this asymmetry recurred in *Xenopus tropicalis* and green mussel. Splicing of leader sequence was previously proposed to allow translation in nematode BEL-like elements, without a link to priming [2]. In the cycle proposed here, the unspliced 3′ LTR passes the intron to new copies, whereas the spliced 5′ LTR supplies the primer. To form this primer, the RNA would be cut where the pairing ends, as in yeast Tf1, whose reverse transcriptase makes this cut [11][12], and DNA synthesis would start from the cut. The resulting RNA and DNA ends were sought in Ninja, a *Drosophila* element whose PBS pairs better with a splice junction than with its reported tRNA. An earlier study of this element found an 81-bp deletion, longer than the intron predicted here, in both LTRs of three defective clones and suggested ectopic splicing [13]. In *D. simulans*, uncapped Ninja RNAs began at the expected cut (46 reads from at least seven molecules). Unintegrated Ninja DNA likewise began where the pairing ends (half of about 330 sequences from two-LTR circles), as self-priming predicts.

![Two bars show that 92% of predicted junctions and 25% of control junctions were found in sequencing runs, and bars under each LTR of a BEL/Pao RNA map show that 96.5% of zebrafish and 59% of Xenopus tropicalis long reads are spliced at the 5′ LTR, against 0.4% and 0% at the 3′ LTR.](figures/ev-rna-chart.svg)

**Fig. 4.** Most predicted BEL/Pao splice junctions appear in RNA and form mainly in the 5′ long terminal repeat (LTR). (a) Public sequencing runs contained 279 of 302 predicted junctions, compared with 27 of 110 control junctions, which have similar splice-site scores. (b) Bars below the RNA map give the percentage of long reads across each LTR that lack the intron. At the 5′ LTR, 2,263 of 2,344 zebrafish reads and 85 of 143 *Xenopus tropicalis* reads were spliced, compared with 3 of 668 and 0 of 422, respectively, at the 3′ LTR.

**Limitations.** The splicing pattern is not evidence of self-priming, because zebrafish families with tRNA primer-binding sites share it. A search for the predicted RNA cut in zebrafish was inconclusive: only 6 of 2,461 reads began there.

- **Data:** PacBio long RNA reads; Nanopore long RNA reads; Short-read RNA runs
- **Inputs:** Long reads comprised 32 PacBio runs of zebrafish eggs, embryos, and larvae (PRJNA1028258 and PRJNA973729), 22 PromethION runs of *X. tropicalis* (PRJDB17814), and 8 of Pacific oyster (PRJNA968059). Short reads came from oyster and the green mussel *Perna viridis* (PRJNA1225489, PRJNA1117608, PRJNA1149310, PRJNA964485; at least ten runs appear to be deposited twice). The junction search used contigs assembled from public runs through 2025. The *D. simulans* data were runs SRR24223876–SRR24223879, SRR10728577, and five runs of SRP576140.
- **Method:** Contigs were searched for k-mers spanning each family’s junction. A custom program scored each read as spliced or unspliced from the sequence preceding the second exon and assigned it to the 5′ or 3′ LTR by the flanking element sequence. The predicted RNase H cut was sought in zebrafish poly(A) RNA, in short-read fragment ends, and in *Nematostella* RNA ends. Uncapped Ninja RNA ends were read from four template-switch 5′-end libraries of testes from one study, and DNA ends were read from the junctions of two-LTR circles in two studies. A fivefold threshold for fragment ends was specified in advance, and the Ninja analysis was exploratory.
- **Outputs:** Each junction was scored as present or absent by family and species. Spliced and unspliced reads were counted for each LTR, and the start of each long read was recorded.

### E4. Reverse transcriptase trees group most junction-matched families on a single branch of the BEL/Pao phylogeny.

To test whether junction-matched elements are related to one another, BEL/Pao families were placed on trees of their reverse transcriptases. In one tree, 84% of the 1,150 junction-matched families lay on a single branch (support 1.0), although they made up only 46% of the families on that branch. Two neighbor-joining trees likewise set most junction-matched families apart from those with a tRNA-type PBS. In the smaller of these trees, 41 of the 58 junction-matched families fell in a clade that lacked tRNA-type families and brought together elements from oyster, zebrafish, frog and, in one case, coral. The trees therefore suggest that the match occurs mainly in one group of related elements, found in hosts as distant as corals and frogs.

**Limitations.** The pairing could have multiple origins, because some junction-matched families grouped separately. Recent insertions on one tree’s main branch reached the expected 50% pairing frequency only under looser matching and among families of known PBS type.

- **Data:** Reverse transcriptase sequences; Pol protein alignments; Dfam BEL/Pao references
- **Inputs:** The first tree included 1,150 junction-matched families. The larger neighbor-joining tree was built from reverse transcriptase fragments of the 5,526 families (out of 8,254) with an assigned PBS type. The smaller was built from 702 aligned Pol positions of 116 Dfam BEL/Pao references and 125 oyster, zebrafish, frog and coral families. The separate tree contained 177 sequences and was rooted on Ty3/mdg4, Ty1/copia, and retroviral enzymes.
- **Method:** The first tree was unrooted and had SH-like local support values. The neighbor-joining trees were built without bootstrapping, and the smaller was midpoint-rooted. In the larger, a family was counted as junction-matched if any copy matched under a looser search than that of the survey. The choice of bipartitions was exploratory, whereas the threshold for recently inserted copies was specified in advance.
- **Outputs:** Families were counted by PBS type on each side of each bipartition. The trees also gave the hosts of the main clade, the position of Ninja, and the share of recently inserted copies with the pairing.

## Validation

_None._

## Follow-ups

*If many BEL/Pao retrotransposons prime reverse transcription with their own RNA…*

### Q1. Do BEL/Pao primers rewrite their own binding sites, keeping the two matched as they evolve?

Sequences that must stay paired usually need two mutations to change, but a self-priming element might need only one. The fission yeast retrotransposon Tf1 tolerates a mutated self-primer only if its binding site changes to match [8]. In elements that, unlike Tf1, prime despite a mismatch, reverse transcription could supply that change, since HIV can copy its binding site from its tRNA primer [14] and occasionally appears to use a mismatched tRNA [15]. Such copying, which seems to have left traces in some BEL/Pao families, could explain how spliced primers diversify without losing their match.

### Q2. Do tRNA fragments restrain tRNA-primed BEL/Pao elements but spare their self-priming relatives?

By borrowing a host molecule, a parasite gives the host a way to recognize the parasite. Fragments of tRNA inhibit some mouse endogenous retroviruses by targeting the primer-binding site [16], which appears caught between binding tRNA and evading tRNA fragments [17]. Self-priming elements should avoid this conflict because they need no tRNA match. In zebrafish, where some BEL/Pao binding sites match a tRNA and others match a splice junction, unequal sensitivity to these fragments could point to host defense as a reason why self-priming evolved.

## Data sources

### D1. Survey genome assemblies

NCBI assemblies of 258 animal genomes, from sponges to mammals, scanned for BEL/Pao copies

- [GCA_004352715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_004352715.1/)
- [GCF_963678635.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963678635.1/)

### D2. Family-level genome assemblies

32 animal assemblies of 31 species used for the family-level analysis

- [GCF_963853765.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_963853765.1/)
- [GCF_000002235.5](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002235.5/)
- [GCF_053564925.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_053564925.1/)
- [GCF_965363235.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_965363235.1/)
- [GCF_015706575.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_015706575.1/)
- [GCF_049306965.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_049306965.1/)
- [GCA_964205215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964205215.1/)
- [GCF_902728285.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_902728285.1/)
- [GCF_964030605.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964030605.1/)
- [GCF_041260155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_041260155.1/)
- [GCF_000004195.4](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000004195.4/)
- [GCF_017654675.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_017654675.1/)
- [GCF_932526225.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_932526225.1/)
- [GCF_000237925.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000237925.1/)
- [GCF_001039355.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001039355.2/)
- [GCF_000003605.3](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000003605.3/)
- [GCA_048772135.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_048772135.1/)
- [GCA_020137815.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_020137815.1/)
- [GCA_048537945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_048537945.1/)
- [GCA_977020435.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977020435.1/)
- [GCF_000002985.6](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002985.6/)
- [GCF_000003815.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000003815.2/)
- [GCF_000090795.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000090795.2/)
- [GCF_000150275.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000150275.1/)
- [GCF_001194135.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001194135.2/)
- [GCF_002571385.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002571385.2/)
- [GCF_016699485.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016699485.2/)
- [GCF_018977255.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_018977255.1/)
- [GCF_030269925.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030269925.1/)
- [GCF_031307605.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_031307605.1/)
- [GCF_038396675.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_038396675.1/)
- [GCF_040954835.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_040954835.1/)

### D3. Zebrafish long reads

PacBio Iso-Seq and full-length cDNA of *Danio rerio*, unfertilized egg to day 6

- [PRJNA1028258](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1028258)
- [PRJNA973729](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA973729)

### D4. Frog and oyster long reads

PromethION cDNA of *Xenopus tropicalis* and *Magallana gigas*

- [PRJDB17814](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB17814)
- [PRJNA968059](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA968059)

### D5. Green mussel, oyster, and other runs

Public runs of *Perna viridis*, *Magallana gigas*, and other sources, mostly short-read RNA-seq, including 13 miRNA-seq and 15 DNA or metagenome runs

- [PRJNA1225489](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1225489)
- [PRJNA1117608](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1117608)
- [PRJNA1149310](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1149310)
- [PRJNA964485](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA964485)
- [SRR27673315](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27673315)
- [SRR30898453](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30898453)
- [SRR24954539](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24954539)
- [SRR32678499](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32678499)
- [SRR8475656](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8475656)
- [SRR29245534](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29245534)
- [SRR30565980](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30565980)
- [SRR8475658](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8475658)
- [SRR8475659](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8475659)
- [SRR10902201](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10902201)
- [SRR1503511](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1503511)
- [SRR17478037](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17478037)
- [SRR17478047](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17478047)
- [SRR17478056](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17478056)
- [SRR32392826](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32392826)
- [SRR8475657](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8475657)
- [SRR8475660](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8475660)
- [SRR14722403](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722403)
- [SRR14722404](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722404)
- [SRR14722411](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722411)
- [SRR17478036](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17478036)
- [SRR17478048](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17478048)
- [SRR29230617](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29230617)
- [SRR29245557](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29245557)
- [SRR30565979](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30565979)
- [SRR30565985](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30565985)
- [SRR14722421](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722421)
- [SRR24363657](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24363657)
- [SRR26132871](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26132871)
- [DRR244974](https://www.ncbi.nlm.nih.gov/sra/?term=DRR244974)
- [SRR26114374](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26114374)
- [SRR26215655](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215655)
- [DRR244975](https://www.ncbi.nlm.nih.gov/sra/?term=DRR244975)
- [DRR244977](https://www.ncbi.nlm.nih.gov/sra/?term=DRR244977)
- [DRR244978](https://www.ncbi.nlm.nih.gov/sra/?term=DRR244978)
- [SRR26215654](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215654)
- [SRR26215656](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26215656)
- [DRR249146](https://www.ncbi.nlm.nih.gov/sra/?term=DRR249146)
- [SRR15968044](https://www.ncbi.nlm.nih.gov/sra/?term=SRR15968044)
- [SRR29232725](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29232725)
- [SRR32392827](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32392827)
- [SRR12651211](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12651211)
- [SRR8475661](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8475661)
- [SRR14722417](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722417)
- [SRR17478055](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17478055)
- [SRR30565984](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30565984)
- [SRR8903079](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8903079)
- [SRR8903082](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8903082)
- [SRR10902197](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10902197)
- [SRR1503507](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1503507)
- [SRR17478043](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17478043)
- [SRR17478059](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17478059)
- [SRR32392829](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32392829)
- [SRR32392832](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32392832)
- [SRR34719317](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34719317)
- [SRR8903077](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8903077)
- [SRR14878015](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14878015)
- [SRR29245000](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29245000)
- [SRR30565978](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30565978)
- [SRR5723155](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5723155)
- [SRR17224010](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17224010)
- [SRR17478057](https://www.ncbi.nlm.nih.gov/sra/?term=SRR17478057)
- [SRR8903083](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8903083)
- [SRR10902202](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10902202)
- [SRR13364239](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13364239)
- [SRR10902198](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10902198)
- [SRR14722402](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722402)
- [SRR26469185](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26469185)
- [SRR32392831](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32392831)
- [DRR244976](https://www.ncbi.nlm.nih.gov/sra/?term=DRR244976)
- [DRR249147](https://www.ncbi.nlm.nih.gov/sra/?term=DRR249147)
- [DRR249148](https://www.ncbi.nlm.nih.gov/sra/?term=DRR249148)
- [DRR249149](https://www.ncbi.nlm.nih.gov/sra/?term=DRR249149)
- [DRR249150](https://www.ncbi.nlm.nih.gov/sra/?term=DRR249150)
- [DRR249151](https://www.ncbi.nlm.nih.gov/sra/?term=DRR249151)
- [DRR249152](https://www.ncbi.nlm.nih.gov/sra/?term=DRR249152)
- [SRR1005735](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1005735)
- [SRR10902199](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10902199)
- [SRR10902200](https://www.ncbi.nlm.nih.gov/sra/?term=SRR10902200)
- [SRR12560544](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12560544)
- [SRR13364238](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13364238)
- [SRR14454933](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454933)
- [SRR14454934](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454934)
- [SRR14454935](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454935)
- [SRR14454936](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454936)
- [SRR14454937](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454937)
- [SRR14454938](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454938)
- [SRR14454939](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454939)
- [SRR14454940](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454940)
- [SRR14454941](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454941)
- [SRR14454942](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454942)
- [SRR14454943](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454943)
- [SRR14454944](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14454944)
- [SRR14722400](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722400)
- [SRR14722401](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722401)
- [SRR14722405](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722405)
- [SRR14722406](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722406)
- [SRR14722407](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722407)
- [SRR14722408](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722408)
- [SRR14722409](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722409)
- [SRR14722410](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722410)
- [SRR14722412](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722412)
- [SRR14722413](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722413)
- [SRR14722414](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722414)
- [SRR14722415](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722415)
- [SRR14722416](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722416)
- [SRR14722418](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722418)
- [SRR14722419](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722419)
- [SRR14722420](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722420)
- [SRR14722422](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722422)
- [SRR14722423](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14722423)
- [SRR14878016](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14878016)
- [SRR1503498](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1503498)
- [SRR1503506](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1503506)
- [SRR1503508](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1503508)
- [SRR1503510](https://www.ncbi.nlm.nih.gov/sra/?term=SRR1503510)
- [SRR21930450](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21930450)
- [SRR21930451](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21930451)
- [SRR21930452](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21930452)
- [SRR21930453](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21930453)
- [SRR21930454](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21930454)
- [SRR21930455](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21930455)
- [SRR26189005](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26189005)
- [SRR27290307](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27290307)
- [SRR29243593](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29243593)
- [SRR29245600](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29245600)
- [SRR30565981](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30565981)
- [SRR30565982](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30565982)
- [SRR30565983](https://www.ncbi.nlm.nih.gov/sra/?term=SRR30565983)
- [SRR32392825](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32392825)
- [SRR32392828](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32392828)
- [SRR32392830](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32392830)
- [SRR3267213](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3267213)
- [SRR36743525](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36743525)
- [SRR36743526](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36743526)
- [SRR36743527](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36743527)
- [SRR36743528](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36743528)
- [SRR36743529](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36743529)
- [SRR36743530](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36743530)
- [SRR36743531](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36743531)
- [SRR36743532](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36743532)
- [SRR3714515](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3714515)
- [SRR3714516](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3714516)
- [SRR3714517](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3714517)
- [SRR3714518](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3714518)
- [SRR3714519](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3714519)
- [SRR3714520](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3714520)
- [SRR3714521](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3714521)
- [SRR3714522](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3714522)
- [SRR3714523](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3714523)
- [SRR3714524](https://www.ncbi.nlm.nih.gov/sra/?term=SRR3714524)
- [SRR39418845](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39418845)
- [SRR39418846](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39418846)
- [SRR39418847](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39418847)
- [SRR39418848](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39418848)
- [SRR39418849](https://www.ncbi.nlm.nih.gov/sra/?term=SRR39418849)
- [SRR8475654](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8475654)
- [SRR8475655](https://www.ncbi.nlm.nih.gov/sra/?term=SRR8475655)

### D6. Logan contigs

Assembled contigs of public sequencing runs up to 2025, searched by 31-mers

## References

1. de la Chaux & Wagner 2011, BMC Evolutionary Biology. “BEL/Pao retrotransposons in metazoan genomes.” A survey of 62 metazoan genomes found 7,861 BEL/Pao elements in 53, forming over 1,725 families in seven superfamilies, including new Dan and Flow, with none in mammals. [Link](https://doi.org/10.1186/1471-2148-11-154)
2. Frame et al. 2001, Gene. “New BEL-like LTR-retrotransposons in Fugu rubripes, Caenorhabditis elegans, and Drosophila melanogaster.” The study described new BEL-like LTR retrotransposons identified in the pufferfish *Fugu rubripes*, the nematode *Caenorhabditis elegans*, and the fruit fly *Drosophila melanogaster*. [Link](https://doi.org/10.1016/s0378-1119%2800%2900567-9)
3. Soriano et al. 2021, Journal of General Virology. “ICTV Virus Taxonomy Profile: Belpaoviridae 2021.” This taxonomy profile of *Belpaoviridae* described Bel/Pao LTR retrotransposons as carrying an 18-nt primer-binding site complementary to host tRNA-Arg or tRNA-Gly. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8742986/)
4. Ganko et al. 2001, Genome Research. “Evolutionary History of Cer Elements and Their Impact on the *C. elegans* Genome.” The study surveyed all LTR retrotransposons (Cer elements) in the *Caenorhabditis elegans* genome, finding 19 families that clustered by tRNA primer binding site, matching reverse transcriptase phylogenies. [Link](https://doi.org/10.1101/gr.196201)
5. Xiong et al. 1993, Nucleic Acids Research. “Pao, a highly divergent retrotransposable element from *Bombyx mori* containing long terminal repeats with tandem copies of the putative R region.” The study described Pao, a retrotransposon of the silkworm *Bombyx mori* with long terminal repeats, and a region beside its 5′ LTR complementary to the 3′ end of a *Drosophila* tRNA-Tyr. [Link](https://doi.org/10.1093/nar/21.9.2117)
6. Minervini et al. 2009, Gene. “Identification of novel LTR retrotransposons in the genome of *Aedes aegypti*.” A survey of LTR retrotransposons in *Aedes aegypti* reported that its ninja-like elements lack a primer-binding site. [Link](https://doi.org/10.1016/j.gene.2009.03.021)
7. Kapitonov & Jurka 2009, Repbase Reports. “Young families of BEL LTR retrotransposons from the frog genome.” This entry noted that the first 13 internal bases of frog family BEL-1_XT (entry BEL-1-I_XT) complement its own LTR, in place of a tRNA primer-binding site. [Link](https://girinst.org/2009/vol9/issue9/BEL-1-I_XT.html)
8. Levin 1995, Molecular and Cellular Biology. “A Novel Mechanism of Self-Primed Reverse Transcription Defines a New Family of Retroelements.” Mutational analysis showed the *Schizosaccharomyces pombe* retrotransposon Tf1 primes reverse transcription by pairing its primer-binding site with the first 11 bases of its own transcript, not tRNA. [Link](https://doi.org/10.1128/mcb.15.6.3310)
9. Butler et al. 2001, Journal of Molecular Evolution. “Vertebrate LTR Retrotransposons of the Tf1/Sushi Group.” The study described vertebrate LTR retrotransposons belonging to the Tf1/sushi group. [Link](https://doi.org/10.1007/s002390010154)
10. Kojima 2024, Biology. “Helenus and Ajax, Two Groups of Non-Autonomous LTR Retrotransposons, Represent a New Type of Small RNA Gene-Derived Mobile Elements.” This bioinformatic survey found most fungal *Helenus* PBSs complementary to anticodon loops of intron-containing tRNAs as mature spliced sequences, matching Copia partners and Ty5-like priming. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC10886601/)
11. Levin 1996, Molecular and Cellular Biology. “An Unusual Mechanism of Self-Primed Reverse Transcription Requires the RNase H Domain of Reverse Transcriptase To Cleave an RNA Duplex.” Tf1 RNA was found to be cut between its 11th and 12th bases, at the end of the pairing, and the cut required the RNase H domain of Tf1 reverse transcriptase. [Link](https://doi.org/10.1128/mcb.16.10.5645)
12. Hizi 2008, Journal of Virology. “The Reverse Transcriptase of the Tf1 Retrotransposon Has a Specific Novel Activity for Generating the RNA Self-Primer That Is Functional in cDNA Synthesis.” Recombinant Tf1 reverse transcriptase cut an RNA at the end of a duplex at the 5′ end of Tf1 RNA and extended the resulting primer, an activity lost in a mutant lacking RNase H. [Link](https://doi.org/10.1128/jvi.01370-08)
13. Ogura et al. 2005, Genetica. “A rapid decrease in number of the complete ninja element and concomitant increase of the defective element in a strain of *Drosophila simulans*.” Described complete and defective ninja elements in *Drosophila simulans*, including three defective clones sharing an 81-bp deletion in both LTRs, possibly from ectopic splicing. [Link](https://doi.org/10.1007/s10709-005-0877-x)
14. Berkhout and Das 2015, Retrovirology. “On the primer binding site mutation that appears and disappears during HIV and SIV replication.” A commentary on HIV and SIV explained that viral progeny inherit the primer-binding site sequence from either the tRNA primer or the viral RNA genome. [Link](https://doi.org/10.1186/s12977-015-0201-5)
15. Fennessey et al. 2019, Retrovirology. “Low-level alternative tRNA priming of reverse transcription of HIV-1 and SIV in vivo.” In human plasma, about 0.5% of HIV-1 genomes carried a binding site corresponding to a tRNA whose acceptor stem differs from the usual primer’s by one base. [Link](https://doi.org/10.1186/s12977-019-0473-2)
16. Schorn et al. 2017, Cell. “LTR-Retrotransposon Control by tRNA-Derived Small RNAs.” Fragments from tRNA 3′ ends targeted the primer-binding site and strongly inhibited the two most active mouse endogenous retrovirus families in retrotransposition assays. [Link](https://doi.org/10.1016/j.cell.2017.06.013)
17. Cullen and Schorn 2020, Viruses. “Endogenous Retroviruses Walk a Fine Line between Priming and Silencing.” A review described primer-binding site variation in two mouse endogenous retrovirus families as shaped by a conflict between tRNA priming and evading silencing by tRNA fragments. [Link](https://doi.org/10.3390/v12080792)

## Related conjectures

- [141. Some ciliate LINE retrotransposons may cleave off telomere-capped chromosome ends to prime reverse transcription](../../06-mobile-dna/141-chromosome-end-snatching/conjecture.md)
- [150. Group I intron-like elements may splice themselves onto fungal and protist RNAs and spread via retrotransposons](../../03-splicing/150-group-i-intron-like-elements-outside-ribosomal/conjecture.md)
- [320. A small protein and its guide RNA may replace primase in some Bacteroidota mobile elements](../../02-gene-editors/320-guide-rnas-as-possible-primers/conjecture.md)
- [110. Some gut Clostridia may acquire genes from other bacteria by reverse transcribing whole mRNAs](../../06-mobile-dna/110-bacterial-gene-copies-from-mrna/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Many BEL/Pao retrotransposons may use RNA splicing to build their own reverse transcription primers (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/257

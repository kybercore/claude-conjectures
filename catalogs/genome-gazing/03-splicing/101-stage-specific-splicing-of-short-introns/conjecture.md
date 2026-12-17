---
id: 101
title: "The parasite *Toxoplasma gondii* may lower its minimum intron length for splicing in early oocysts"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Protists and algae", "RNA processing", "Gene regulation", "Splicing and RNA processing", "Introns and inteins", "Protists", "RNA splicing", "Parasitology", "minimum intron length", "life-cycle stages", "Apicomplexa", "Toxoplasma gondii; five Eimeria species (coccidian parasites)", "Microbes", "Genes and RNA", "RNA reads", "Genomes"]
related: [1, 122, 175, 100]
version: 3
released_at: "2026-12-17T16:19:56Z"
source: "https://conjectures.claude.com/genome-gazing/101"
---

# 101. The parasite *Toxoplasma gondii* may lower its minimum intron length for splicing in early oocysts

## Teaser

About 200 genes, including several meiosis genes, contain introns of only 50–70 nucleotides, which are spliced in oocysts and sporozoites but almost never in replicating asexual stages.

## Significance if true

The spliceosome cannot remove introns below a minimum length, which is thought to be fixed in each species. If the conjecture is correct, the parasite *Toxoplasma gondii* would instead change this minimum during its life cycle, lowering it in the early oocysts formed by sexual reproduction. Genes with unusually short introns would then yield mature mRNAs in oocysts but not during asexual growth. One genome could thus encode two gene expression programs, distinguished by intron length.

## Summary

Splicing depends on intron length [1], and many short human introns need helper factors for their removal [2][3]. In *Toxoplasma gondii*, splicing reportedly also depends on life stage, with asexual stages retaining introns in some oocyst genes [4][5]. Likewise, in two microsporidia, the introns examined are spliced only in intracellular stages, not in spores [6]. The annotated *T. gondii* genome now reveals a distinct class of short introns (50–70 nucleotides), concentrated in oocyst genes (Fig. 1a). In public RNA-seq data, asexual cultures splice most longer introns but retain all 523 short ones examined. By contrast, early oocysts splice almost all short introns (1,501 of 1,540 in one sample; Fig. 1b), a difference between stages that recurs in the related genus *Eimeria*. Early *T. gondii* oocysts even excise short, intron-like sequences from exons of housekeeping genes, although at low rates. The parasite may thus lower its minimum intron length in early oocysts, from about 80–90 nucleotides (where about half of introns are spliced) to about 50 nucleotides, allowing transcripts of roughly 200 oocyst genes to be spliced (Fig. 1a).

![A short intron falls below the minimum length of about 80–90 nucleotides in replicating asexual Toxoplasma and is retained, but clears a proposed minimum of about 50 in early oocysts and is spliced out, above bar charts showing that early oocysts splice short introns that asexual cultures retain and even excise short intron-like segments from exons.](figures/figure.svg)

**Fig. 1.** *Toxoplasma gondii* may lower its minimum intron length for splicing in early (unsporulated or sporulating) oocysts. (a) Replicating asexual stages retain introns of 50–70 nucleotides (nt), which are too short to splice, whereas a lower minimum would let early oocysts splice them from transcripts of about 200 genes. Solid lines mark observations, and dashed lines mark the proposed change. (b) Bars show the percentage of introns spliced, where “spliced” means that junction reads outnumber unspliced reads in RNA-seq data. Early oocysts (one sample) spliced 1,501 of 1,540 short introns. Asexual cultures spliced none of 523 short introns but all 91 longer control introns. (c) Bars count excised intron-like segments, which are stretches of exon bounded by GT and AG (n, segments examined). Long control segments match the short segments in GC and pyrimidine content. Early oocysts excised 403 short and 80 long segments at low rates, whereas asexual tachyzoites excised 1 short and 137 long segments. This exploratory comparison suggests that the difference between stages depends on length.

## Outcome

_None._

## Evidence

### E1. Genome annotation of *T. gondii* shows that short introns form a distinct class, concentrated in about 200 oocyst genes.

Most introns in the coding sequences of the ME49 reference genome exceed 150 nucleotides (nt), but 1,608 are only 50–70 nt long. Intermediate lengths are rare (just 28 introns at 80–89 nt). This separate class of short introns is shared with other coccidian parasites (*Neospora*, *Besnoitia*, *Cyclospora*, and four *Eimeria* species), and 85% of its intron positions are conserved in *Cyclospora*. In *T. gondii*, about 1,570 of the short introns lie in only 210 genes, and two observations link such genes to the oocyst. First, about seven of the genes, including *SPO11*, *DMC1*, *HOP1*, and *MND1*, have annotated roles in meiosis, which occurs as the oocyst matures (sporulates) to form sporozoites. Second, in public RNA-seq data, oocysts contained spliced mRNAs from all 172 short-intron genes (those with three or more introns, at least 80% of them short), whereas none of these spliced mRNAs were detected in tachyzoites, an asexual stage. Short introns are thus a hallmark of one set of oocyst genes.

**Limitations.** The oocyst link is partly circular, because spliced oocyst mRNAs helped define the gene set. These genes are already largely transcriptionally silent in asexual stages, so intron length may not regulate them.

- **Data:** Toxoplasma ME49 genome (D1); Oocyst and tachyzoite RNA-seq; Apicomplexan genome assemblies
- **Inputs:** The *T. gondii* ME49 genome GCA_000006565.2 and its RefSeq annotation GCF_000006565.2 (14 chromosomes). RNA-seq of oocysts (SRP382267) and tachyzoites (public runs). Genome assemblies of coccidia and related parasites, including GCF_002999335.1, GCF_000002765.6, GCF_000165345.1, GCA_015476325.1, and GCA_001179505.1, and *Margolisiella* splicing data (PRJNA1050236).
- **Method:** Annotated GT–AG introns were grouped by length with a custom program, and intron positions in different species were compared by alignment. Prior work was surveyed in a limited search of PubMed Central and bioRxiv (for a review of transcript maturation in apicomplexan parasites, see [7]).
- **Outputs:** Intron lengths, the proportion of short introns in each gene, detection of spliced mRNA by gene and stage, and the proportion of intron positions conserved in each species.

### E2. RNA-seq data show that these short introns are spliced in oocysts and sporozoites but almost never in replicating asexual stages.

Early, unsporulated oocysts spliced almost all short introns (1,501 of 1,540 in one sequencing run; Fig. 2). One run of sporozoites from a second laboratory gave a similar result (760 of 801 short introns). By contrast, other stages from cultures and the cat gut (days 3 and 5 of infection) retained all 47 short introns examined, although they spliced 224 of 225 matched longer introns (Fig. 2). A larger survey of asexual cultures placed their minimum intron length at about 80–90 nt. Among introns that oocysts splice, these cultures retained all 523 that were shorter than 75 nt but spliced all 91 that measured 90–99 nt (Figs. 1b, 2). This difference could have causes other than length, because the short introns lie mostly in a separate set of genes, which asexual stages barely express. However, all 24 short introns outside this set were retained, as were all 19 in highly expressed genes. Retention could still reflect the weak polypyrimidine tracts of short introns, yet even pyrimidine-rich short introns were retained (all 85), whereas most longer, pyrimidine-poor introns were spliced (33 of 48). This comparison favors length as the cause of retention.

![A bar chart with cell symbols shows that early oocysts splice 1,501 of 1,540 short introns and sporozoites 760 of 801, whereas asexual cultures splice 0 of 523 and other stages 0 of 47, although they splice 91 of 91 and 224 of 225 longer control introns.](figures/ev-stages-chart.svg)

**Fig. 2.** *Toxoplasma gondii* splices short introns (under 75 nucleotides) in oocysts and sporozoites but almost never in replicating asexual stages. Bars show the percentage of introns spliced, where “spliced” means that RNA-seq junction reads outnumber unspliced reads. Among short introns (top), early oocysts spliced 1,501 of 1,540 and sporozoites spliced 760 of 801 (one run each), whereas asexual cultures retained all 523 and other stages (cultures and cat gut at infection days 3 and 5) retained all 47. Among longer control introns (bottom), asexual cultures spliced all 91 measuring 90–99 nucleotides, and other stages spliced 224 of 225 matched introns.

**Limitations.** Sequence-specific repression or activation [8][9] could explain the stage difference, because length was not varied within one intron. Asexual stages spliced only 28 of 55 longer introns in oocyst genes, so gene context also matters.

- **Data:** Asexual stranded RNA-seq (D3); Oocyst and sporozoite RNA-seq (D2); Cat gut, read-through, depletions (D4)
- **Inputs:** Oocysts: SRP382267 (SRR19733948–953). Asexual cultures: 31 stranded runs from five studies (SRR23019770–788, SRR32037025–036, SRR14826967–993, SRR29263003–005, and SRR29805632). Further study (PRJNA928699): tachyzoite cultures in standard medium, SRR23254197–198, SRR23254202–203, SRR23254205–206, SRR23254210–211, SRR23254213–214, and SRR23254218–219; alkaline stress, SRR23254196, SRR23254199–201, SRR23254204, SRR23254207–209, SRR23254212, and SRR23254215–217. Half of the runs in each condition lack the differentiation regulator BFD2. Matched comparison: four stranded runs (SRR23019785, SRR36422190, SRR6493539, and SRR6493543). Cat-gut series: SRR6493537–549 and SRR6493551, including day-7 run SRR6493547. Sporozoites: DRR311001 (*T. gondii*) and SRR6762784 (*Hammondia hammondi*). Read-through after depletion of METTL3, WTAP, or YTH1 [10]: SRR14850985, SRR14850994, and SRR14851003. Study of the decay factors UPF1 and UPF2: SRR14868493–499 and SRR14868501 (auxin-treated UPF1 knockdown line, SRR14868497–499). Within-gene count: 24 asexual runs with no factor depleted (eight of tissue cysts, five of in vitro bradyzoites, and 11 of tachyzoite cultures; 14 counted on both strands). These runs were scanned for exact 24-nt sequences, with an intron scored at ten or more reads. Their accessions are SRR12096702, SRR12828336, SRR14850979, SRR17639035, SRR18790606, SRR20325592, SRR20325596–598, SRR20325600, SRR21020951, SRR22179462, SRR23019785, SRR24018786, SRR28421832, SRR30722198, SRR32037034, SRR32059731, SRR33123146, SRR34128571, SRR36212653, SRR6493554–555, and SRR9204755.
- **Method:** Raw reads were scanned with a custom program for exact 28-nt sequences spanning splice junctions and exon–intron boundaries. An intron was counted as spliced if junction reads outnumbered unspliced reads, and as retained otherwise. In the 31 asexual runs, an intron was scored only if it had at least ten junction reads, or ten reads in total with a threefold sense-strand excess among unspliced reads. It also had to be spliced, with at least five junction reads, in early (unsporulated or sporulating) oocysts. The six genes still expressed after sporulation were chosen post hoc from a second run of sporulated oocysts. Intron lengths for the previously studied oocyst genes *OWP1–3* [4] and *SporoSAG* [4][11] came from the annotation.
- **Outputs:** Junction and unspliced reads for each intron and stage, and the proportion of introns spliced at each length.

### E3. RNA-seq reads show that early oocysts also excise similarly short, intron-like sequences from exons of housekeeping genes at low rates, suggesting that the difference between stages depends on length.

In 433 housekeeping genes, splicing was measured at GT–AG spans, stretches of exon that begin and end like true introns. If an activator of selected introns caused the difference between stages, these spans should stay intact, whereas a lower minimum length should expose the short ones to excision. Oocysts did excise 146 of 6,707 short spans (48–72 nt), but other stages (five runs) excised only one such span (Fig. 3a). Excision was inefficient, with junction reads at a median of only 1.6% of gene read depth, and seven genes supplied half of these reads. The spans excised most often (55–64 nt) were similar in length to short introns, suggesting that oocysts become able to recognize such introns rather than merely losing a length limit. A second comparison, in 1,000 genes, controlled for composition by using short and long spans matched for GC and pyrimidine content. Tachyzoites, an asexual stage, excised 137 long spans but only one short span (*P* = 9 × 10⁻¹⁷). Early oocysts showed the opposite preference, excising 403 short spans and 80 long ones (Figs. 1c, 3b). This reversal supports a lower minimum intron length in early oocysts and argues against an activator of selected introns as the sole explanation.

![A GT–AG span is cut from an exon, and bars show that early oocysts excised 146 of 6,707 short spans against one in other stages, while in a matched comparison oocysts excised mainly short spans and tachyzoites almost only long ones.](figures/ev-spans-chart.svg)

**Fig. 3.** Early *Toxoplasma gondii* oocysts excise short intron-like spans, stretches of exon bounded by GT and AG. (a) In RNA-seq data from housekeeping genes, early oocysts excised 146 of 6,707 short spans, whereas other stages (control) excised 1. Excision in oocysts was inefficient, with junction reads at a median of 1.6% of gene read depth. (b) An exploratory analysis compares short spans with long spans (control) matched for GC and pyrimidine content. Early oocysts excised 403 short and 80 long spans, whereas asexual tachyzoites excised 1 short span and 137 long spans.

**Limitations.** A splicing-factor shortage could explain the stage difference, because early oocysts had almost no mRNA for several factors. In housekeeping genes, excision in oocysts exceeded other stages at longer spans too (about 14-fold, versus 400-fold at short spans).

- **Data:** Toxoplasma ME49 genome (D1); Splicing factor depletion RNA-seq; Oocyst RNA-seq
- **Inputs:** 433 ME49 housekeeping genes, and 1,000 well-covered genes that lack introns under 100 nt. Tachyzoites: 16 runs from SRR14826964–993 (study SRP324220) and SRR29805632. Early oocysts: SRR19733950–953. Sporulated oocysts: SRR19733948–949. Depletions: PRP4 kinase (SRR14826971–973), CDC5 (SRR29805629–630; SRR34712698 and SRR34712736), CLK (SRR14826977–979) and SPF30 (TGME49_286440, identified by sequence; SRR23924687–689).
- **Method:** Each span ran from a donor-like GT motif to a YAG in the same exon, and raw reads were scanned with a custom program for its exact junction sequence. A span in the housekeeping genes was counted as excised if it had at least five junction reads. In the exploratory comparison of 1,000 genes, one read of either strand sufficed, and short and long spans were matched for GC content, pyrimidines in the last 17 nt and the proportion of strong donors. The P value was computed by gene. A long intron was counted as mis-spliced if it was spliced mainly at a cryptic AG 50–99 nt from its 5′ splice site.
- **Outputs:** Junction reads at each span, the number of spans excised by length and stage, and observed and expected junction reads after factor depletion.

### E4. RNA-seq data from the related genus *Eimeria* show that its oocysts also splice short introns, whereas the earlier life stages examined mostly retain them.

For an independent test of the difference between stages, splicing was measured in five species of *Eimeria*, a genus that shares the class of short introns with *Toxoplasma*. In *E. tenella*, oocysts spliced 125 of 132 repeat-free short introns, whereas gametocytes (gamete precursors) retained all 31 examined in one run. Merozoites (the asexual gut stage) likewise retained all 101 introns under 72 nt, although they spliced most introns of 80–89 nt (86 of 98). The minimum intron length in merozoites lay in between, near 75 nt. As in *T. gondii*, the difference between stages extended to short intron-like GT–AG spans, which *E. tenella* excised from exons in oocysts but almost never in merozoites, sporozoites, or 132-hour gametocytes. Oocysts of the other four species also spliced short introns, whereas merozoites of *E. maxima* and gametocytes of *E. stiedae* and *E. necatrix* retained most or all of them. The agreement between the two genera argues against an artifact of the single *T. gondii* oocyst study.

**Limitations.** Short-intron splicing could begin before the oocyst forms. Two of three further *E. tenella* gametocyte samples spliced most short introns, although their higher levels of oocyst-specific mRNA suggest that the spliced reads came from oocysts.

- **Data:** Eimeria genomes; Eimeria stage RNA-seq
- **Inputs:** *E. tenella* genome assemblies GCF_000499545.2 and GCA_905310635.1, with RNA-seq of oocysts (SRR25533690, SRR25533701–702, PRJNA1429789, and PRJNA1378347), sporozoites (SRR25533682), merozoites (eight runs, including SRR25533696 and SRR22355094), and gametocytes (132-hour samples, SRR25533689 and SRR25533692; 144-hour samples, ERR754408–410). RNA-seq of *E. necatrix* (SRP319982, SRR5904928), *E. stiedae* (SRP303967; oocyst runs labeled as sporulated), *E. acervulina* (SRP324149; oocysts only), and *E. maxima* (SRP470238; merozoites, SRP128073). A larger set of 34 merozoite runs from five studies.
- **Method:** Raw reads were scanned with a custom program for exact splice junction and exon–intron boundary sequences, and an intron was counted as spliced if junction reads outnumbered unspliced reads. Each species was counted separately, with an upper limit for short introns of 65–76 nt, depending on the dataset. The main *E. tenella* counts excluded introns with repeats, whose lengths were checked in GCA_905310635.1, and the merozoite count excluded two runs that contain DNA (SRR25533693 and SRR25533695).
- **Outputs:** The number of introns or proportion of reads spliced, by species, stage, and length, and the number of exonic spans excised in each *E. tenella* run.

## Validation

_None._

## Follow-ups

*If Toxoplasma gondii lowers its minimum intron length for splicing in early oocysts…*

### Q1. Is one oocyst-specific splicing factor enough to lower the minimum intron length, even in asexual stages?

A whole developmental program might depend on a single addition to the spliceosome. Early oocysts occasionally cut intron-like pieces from exons and favor pieces of 55–64 nucleotides, hinting at a factor tuned to this length. This factor might act early in splicing, like the Srrm4 domain that lets vertebrate neurons recognize tiny exons [12], or later, like human Smu1 and RED, which help activate spliceosomes on short introns [2]. Identifying the factor could show which step determines how short an intron can be.

### Q2. Do short introns protect asexual stages from meiotic proteins such as the recombinase DMC1?

Genes needed for sex can be costly in other life stages, a conflict that gene structure might resolve. The fungus *Fusarium graminearum* avoids survival costs [13] by interrupting some such genes with stop codons that RNA editing corrects only during sex. In *T. gondii*, short introns may likewise disable stray transcripts of *DMC1*, whose *Arabidopsis* counterpart sensitizes plants to DNA damage [14] when expressed in somatic cells. Such protection could show that parasite and fungus reached the same safeguard by different routes.

## Data sources

### D1. Toxoplasma ME49 genome

*Toxoplasma gondii* ME49 assembly with RefSeq gene annotation, source of intron lengths and exonic spans

- [GCA_000006565.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_000006565.2/)
- [GCF_000006565.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000006565.2/)

### D2. Oocyst and sporozoite RNA-seq

*T. gondii* unsporulated, sporulating, and sporulated oocysts from one study, and sporozoites from a second lab

- [SRP382267](https://www.ncbi.nlm.nih.gov/sra/?term=SRP382267)
- [SRR19733948](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19733948)
- [SRR19733949](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19733949)
- [SRR19733950](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19733950)
- [SRR19733951](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19733951)
- [SRR19733952](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19733952)
- [SRR19733953](https://www.ncbi.nlm.nih.gov/sra/?term=SRR19733953)
- [DRR311001](https://www.ncbi.nlm.nih.gov/sra/?term=DRR311001)

### D3. Asexual stranded RNA-seq

*T. gondii* tachyzoite, engineered-culture, and knockdown runs used for the stranded length test

- [SRR23019770](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019770)
- [SRR23019771](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019771)
- [SRR23019772](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019772)
- [SRR23019775](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019775)
- [SRR23019776](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019776)
- [SRR23019777](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019777)
- [SRR23019778](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019778)
- [SRR23019783](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019783)
- [SRR23019785](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019785)
- [SRR23019786](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019786)
- [SRR23019787](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019787)
- [SRR23019788](https://www.ncbi.nlm.nih.gov/sra/?term=SRR23019788)
- [SRR32037025](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32037025)
- [SRR32037026](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32037026)
- [SRR32037027](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32037027)
- [SRR32037029](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32037029)
- [SRR32037030](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32037030)
- [SRR32037031](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32037031)
- [SRR32037033](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32037033)
- [SRR32037036](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32037036)
- [SRR14826967](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826967)
- [SRR14826968](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826968)
- [SRR14826969](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826969)
- [SRR14826970](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826970)
- [SRR14826981](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826981)
- [SRR14826992](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826992)
- [SRR14826993](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826993)
- [SRR29263003](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29263003)
- [SRR29263004](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29263004)
- [SRR29263005](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29263005)
- [SRR29805632](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29805632)

### D4. Cat gut, read-through, depletions

*T. gondii* cat-gut stages and tissue cysts, methylation-factor read-through, PRP4, CDC5, and CLK depletions, and MORC-knockdown and BFD1 cultures (SRP558101)

- [SRR6493537](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6493537)
- [SRR6493545](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6493545)
- [SRR6493546](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6493546)
- [SRR6493549](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6493549)
- [SRR6493551](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6493551)
- [SRR6493554](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6493554)
- [SRR14850985](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14850985)
- [SRR14850994](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14850994)
- [SRR14851003](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14851003)
- [SRR14826971](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826971)
- [SRR14826972](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826972)
- [SRR14826973](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826973)
- [SRR14826977](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826977)
- [SRR14826978](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826978)
- [SRR14826979](https://www.ncbi.nlm.nih.gov/sra/?term=SRR14826979)
- [SRR29805629](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29805629)
- [SRR29805630](https://www.ncbi.nlm.nih.gov/sra/?term=SRR29805630)
- [SRP558101](https://www.ncbi.nlm.nih.gov/sra/?term=SRP558101)

### D5. Eimeria genomes and RNA-seq

*Eimeria tenella* assemblies and stage series, with *E. necatrix*, *E. stiedae*, *E. acervulina*, and *E. maxima* RNA-seq

- [GCF_000499545.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000499545.2/)
- [GCA_905310635.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905310635.1/)
- [SRR25533690](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25533690)
- [SRR25533683](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25533683)
- [SRR25533682](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25533682)
- [SRR25533696](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25533696)
- [SRR25533689](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25533689)
- [SRR25533692](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25533692)
- [ERR754408](https://www.ebi.ac.uk/ena/browser/view/ERR754408)
- [SRP319982](https://www.ncbi.nlm.nih.gov/sra/?term=SRP319982)
- [SRR5904928](https://www.ncbi.nlm.nih.gov/sra/?term=SRR5904928)
- [SRP303967](https://www.ncbi.nlm.nih.gov/sra/?term=SRP303967)
- [SRP324149](https://www.ncbi.nlm.nih.gov/sra/?term=SRP324149)
- [SRP470238](https://www.ncbi.nlm.nih.gov/sra/?term=SRP470238)

## References

1. Pai et al. 2017, eLife. “The kinetics of pre-mRNA splicing in the *Drosophila* genome and the influence of gene architecture.” Genome-wide splicing kinetics in *Drosophila* S2 cells showed 40–50-nt introns were spliced, but more slowly (median 2.7 min), while 60–70-nt introns were spliced faster (1.7 min). [Link](https://doi.org/10.7554/elife.32537)
2. Keiper et al. 2019, Nature Communications. “Smu1 and RED are required for activation of spliceosomal B complexes assembled on short introns.” In HeLa cells and extracts, Smu1 and RED depletion caused retention of mostly short constitutive introns and blocked B-complex activation when 5′SS–branch site distance was about 56 nt. [Link](https://doi.org/10.1038/s41467-019-11293-8)
3. Fukumura et al. 2021, Nature Communications. “SPF45/RBM17-dependent, but not U2AF-dependent, splicing in a distinct subset of human short introns.” In human cells, SPF45 knockdown impaired splicing of many short introns whose truncated polypyrimidine tracts poorly bound U2AF65, with SPF45 instead binding SF3b155. [Link](https://doi.org/10.1038/s41467-021-24879-y)
4. Possenti et al. 2013, BMC Genomics. “Global proteomic analysis of the oocyst/sporozoite of *Toxoplasma gondii* reveals commitment to a host-independent lifestyle.” Proteomic analysis of *Toxoplasma gondii* oocysts found stage-specific proteins and noted tachyzoites retained introns in *OWP1-3* and *SporoSAG* transcripts, proposing splicing inhibition as stage control. [Link](https://doi.org/10.1186/1471-2164-14-183)
5. Álvarez García et al. 2021, Microorganisms. “Identification of Oocyst-Driven *Toxoplasma gondii* Infections in Humans and Animals through Stage-Specific Serology—Current Status and Future Perspectives.” This review noted that intron retention is widely observed in oocyst- and sporozoite-specific genes, not fully spliced in tachyzoites or bradyzoites. [Link](https://doi.org/10.3390/microorganisms9112346)
6. Gill et al. 2010, Molecular Biology and Evolution. “Splicing and Transcription Differ between Spore and Intracellular Life Stages in the Parasitic Microsporidia.” In the microsporidia *Encephalitozoon cuniculi* and *Antonospora locustae*, transcripts of the genes examined were spliced only in the intracellular stage, not in spores. [Link](https://doi.org/10.1093/molbev/msq050)
7. Suvorova & White 2014, Current Opinion in Microbiology. “Transcript maturation in apicomplexan parasites.” This review addressed transcript maturation in apicomplexan parasites. [Link](https://doi.org/10.1016/j.mib.2014.05.012)
8. Guan et al. 2024, Nature Communications. “An axonemal intron splicing program sustains *Plasmodium* male development.” In *Plasmodium yoelii*, male-specific RBPm1 activated splicing of 30 introns in 26 axonemal genes; tested targets spanned 193–353 bp and shared no length, GC, or motif features. [Link](https://doi.org/10.1038/s41467-024-49002-9)
9. Engebrecht et al. 1991, Cell. “Meiosis-specific RNA splicing in yeast.” In budding yeast, the intron of *MER2* is spliced efficiently only in meiosis, when the *MER1* gene is expressed. [Link](https://doi.org/10.1016/0092-8674%2891%2990047-3)
10. Holmes et al. 2021, PLoS Pathogens. “m6A RNA methylation facilitates pre-mRNA 3’-end formation and is essential for viability of *Toxoplasma gondii*.” Auxin depletion of METTL3, WTAP, or YTH1 in *Toxoplasma gondii* produced RNAseq data showing widespread 3′-end read-through, lengthened transcripts, and chimeric transcripts spanning adjacent genes. [Link](https://doi.org/10.1371/journal.ppat.1009335)
11. Warschkau et al. 2024, FEMS Microbes. “Proteomic identification of a *Toxoplasma gondii* sporozoite-specific antigen using HDAC3 inhibitor-treated tachyzoites as surrogate.” In *Toxoplasma gondii* tachyzoites, *SporoSAG* cDNA was amplified only after apicidin treatment, as a product smaller than the intron-containing genomic one. [Link](https://doi.org/10.1093/femsmc/xtae034)
12. Torres-Méndez et al. 2019, Nature Ecology & Evolution. “A novel protein domain in an ancestral splicing factor drove the evolution of neural microexons.” One protein domain, found in the vertebrate neuronal regulator Srrm4, was necessary and sufficient for microexon splicing and interacted with the earliest components required for exon recognition. [Link](https://doi.org/10.1038/s41559-019-0813-6)
13. Qi et al. 2024, Science Advances. “Adaptive advantages of restorative RNA editing in fungi for resolving survival-reproduction trade-offs.” In *Fusarium graminearum*, premature stop codons corrected by RNA editing during sexual reproduction were selectively favored over ancestral codons, and the editing eliminated survival costs of reproduction. [Link](https://doi.org/10.1126/sciadv.adk6130)
14. Ines et al. 2022, PLoS Genetics. “DMC1 attenuates RAD51-mediated recombination in Arabidopsis.” In *Arabidopsis*, ectopic expression of the meiosis-specific protein DMC1 in somatic cells made plants hypersensitive to DNA damage and impaired RAD51-dependent homologous recombination. [Link](https://doi.org/10.1371/journal.pgen.1010322)

## Related conjectures

- [1. Some stalked ciliates may assemble codons by splicing arrays of tens to hundreds of 1- and 2-nucleotide exons](../../03-splicing/001-exons-shorter-than-a-codon/conjecture.md)
- [122. Corals, some early-diverging fungi and social amoebae may use a third spliceosome to remove rare introns](../../03-splicing/122-a-candidate-third-spliceosome/conjecture.md)
- [175. Some spliceosomal introns in fungi and protists may contain the RNA that catalyzes their own splicing](../../03-splicing/175-u6-like-elements-inside-introns/conjecture.md)
- [100. Some double-stranded RNA viruses of plants may have introns that the host spliceosome removes](../../03-splicing/100-introns-in-plant-dsrna-viruses/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). The parasite *Toxoplasma gondii* may lower its minimum intron length for splicing in early oocysts (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/101

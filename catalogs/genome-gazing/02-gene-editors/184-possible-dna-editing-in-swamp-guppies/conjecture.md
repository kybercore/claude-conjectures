---
id: 184
title: "The swamp guppy may make heritable A-to-G edits in the DNA of its SINE retrotransposons"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "gene-editors"
topics: ["Invertebrates", "Vertebrates", "Genome rearrangement", "Chromosome biology", "Mobile elements", "Mobile genetic elements", "Mutation", "Retroelements", "Germline", "Deaminases", "Fishes", "Genome evolution", "Nucleic acid editing", "SINE retrotransposons", "strand-biased mutation", "adenosine deamination", "Swamp guppy and mollies; fire corals, a frog, a spider, a stick insect", "Animals", "Genes and RNA", "Evolution", "Genomes", "DNA reads", "RNA reads"]
related: [304, 87, 153, 97]
version: 1
released_at: "2026-12-17T16:20:50Z"
source: "https://conjectures.claude.com/genome-gazing/184"
---

# 184. The swamp guppy may make heritable A-to-G edits in the DNA of its SINE retrotransposons

## Teaser

Clustered A-to-G changes, familiar from RNA editing, occur in the DNA of some swamp guppy SINEs, mostly on the strand that can pair with their transcripts.

## Significance if true

Animals commonly edit adenines in RNA but are not known to do so in the DNA that their offspring inherit. If the conjecture is correct, the swamp guppy would be an exception, converting adenine to guanine in some of the short retrotransposons (SINEs) already inserted in its genome. A SINE’s RNA could guide the editing enzyme back to the DNA from which that RNA was transcribed. RNA made in one generation would then direct where some mutations appear in the next.

## Summary

ADAR enzymes, which make A-to-G edits in RNA, can also edit the DNA strand of RNA:DNA hybrids [1][2] and have been linked to somatic mutations [3], with editing of the template strand proposed in cancers [4][5]. Although inherited A-to-G hypermutation occurs in an alga [6], adenine editing in animal germline DNA has only been proposed [7][8]. Genome assemblies now reveal clusters of five or more A-to-G changes, termed tracts, in evolutionarily young SINEs of the swamp guppy, fire corals, and some other animals. In the swamp guppy, most tracts lie on the template strand, which can form a hybrid with the SINE’s transcript (Fig. 1a, b). Tracts occur in 203 of 5,106 young full-length SINE copies but in only 1 of 641 young truncated copies, which lack a complete promoter (Fig. 1c). Moreover, some tracts are confined to one allele, as expected if they arose after SINE insertion. The swamp guppy may thus edit some full-length SINEs already present in its germline DNA, leaving inherited A-to-G tracts on the template strand (Fig. 1a).

![A typical animal edits A to G in RNA and its offspring’s DNA is unchanged, whereas a proposed RNA-guided enzyme in the swamp guppy leaves a tract of Gs in SINE DNA that offspring may inherit, and bars show that tracts favor the template strand and are rare in copies lacking a complete promoter.](figures/figure.svg)

**Fig. 1.** Swamp guppies may make heritable A-to-G edits in some short retrotransposons (SINEs). (a) In typical animals, ADAR enzymes edit RNA, so offspring inherit no edits. In swamp guppies, a SINE’s RNA (yellow/gold) could pair with its template strand in germline DNA and guide an unidentified enzyme to leave a tract, a cluster of five or more A-to-G changes. Solid outlines mark observations, dashed outlines mark proposals, and base positions are illustrative. (b) Among young (near-consensus) swamp guppy SINE copies with an intact 5′ end, 178 have a tract on the template strand, whereas 9 have one on the opposite, sense strand (control). The tract region contains more template-strand than sense-strand adenines (45 vs. 23). (c) In a separate swamp guppy analysis, tracts occur in 203 of 5,106 young full-length copies (4.0%) but in only 1 of 641 young truncated copies (0.16%), which lack a complete promoter (green) and serve as the control. Other counts gave smaller contrasts (3.5–4.3% vs. 0.6–0.9%).

## Outcome

_None._

## Evidence

### E1. Genome assemblies of the swamp guppy reveal tracts of A-to-G changes on the template strand of young SINEs, but rarely in copies truncated at the promoter end.

SINEs of the swamp guppy (*Poecilia picta*) were searched for clustered mutations, a possible sign of editing [9], and a cluster of five or more A-to-G changes on the same strand was counted as a tract. If a SINE’s transcript guides editing, tracts should lie on the complementary (template) strand and should require the SINE’s internal promoter. Among young copies with an intact 5′ end, pooled over four SINE families of one assembly, 178 had a tract on the template strand, whereas only 9 had one on the sense strand (Fig. 2a). In a separate analysis, tracts occurred in 203 of 5,106 young full-length copies but in only 1 of 641 young truncated copies, which are missing at least part of the promoter (Fig. 2b). Other counts gave smaller contrasts (3.5–4.3% compared with 0.6–0.9% in three assemblies), and in those counts the truncated copies with a tract all belonged to the more diverged part of the young class. Alleles can reveal when tracts form, because a tract already present at insertion would be shared by every allele of the inserted copy. Template-strand tracts were instead confined to one allele at 113 loci, compared with 5 loci for sense-strand tracts. Likewise, of 2,460 SINE insertions shared with the related fish *Micropoecilia bifurca*, 43 had a tract of 8–24 changes specific to one species, whereas none did in a shuffled control. Both comparisons suggest that SINEs gain tracts after insertion.

![Under drawings of swamp guppy SINE DNA, bars show an A-to-G tract on the template strand in 178 copies against 9 on the sense strand, and a tract in 203 of 5,106 full-length copies against 1 of 641 truncated copies with an incomplete promoter.](figures/ev-guppy-chart.svg)

**Fig. 2.** In swamp guppies, young (near-consensus) SINE retrotransposons carry tracts, clusters of five or more A-to-G changes, mostly on the template strand. (a) Among copies with an intact 5′ end, 178 have a template-strand tract, whereas 9 have one on the opposite, sense strand (control). The tract region contains more template-strand than sense-strand adenines (45 vs. 23). (b) In a separate analysis, tracts occur in 203 of 5,106 full-length copies (4.0%) but in only 1 of 641 truncated copies (0.2%, control), which lack a complete promoter. Other counts gave smaller contrasts. Base positions are illustrative.

**Limitations.** Transcription-associated DNA damage [10][11] or gene conversion could mimic editing. New template-strand A-to-G changes in common guppies mostly arose singly (5 rare alleles had three or more, versus about 60 expected; eight-plus untested), suggesting tracts could accumulate gradually.

- **Data:** Poeciliid and fish assemblies (D1); Long and wild reads (D4)
- **Inputs:** The analyses drew on four assemblies of the swamp guppy (GCA_033032245.1, GCA_905332405.1, GCA_903067115.1, GCA_057379785.1), two of *M. bifurca* (GCA_052054765.1, GCA_903067075.1), and NCBI assemblies of mollies. Swamp guppy reads came from one male (PacBio HiFi, SRR36097914) and six wild fish (PRJNA528814). Five more individuals supplied sequences (ERR4077394 and four fish in PRJNA714257 that are labeled *P. parae* but match *P. picta*).
- **Method:** Insertions were paired between alleles or species by their flanking sequence, ancestral bases were inferred using related copies and an outgroup, and changes were then counted on each strand. Several custom programs were used, with different pairing rules, masks and definitions of a young copy. The comparison of full-length and truncated copies covered bases 90–200 of the SINE, and shuffles and odds ratios were matched for copy age. The test of tract gain after insertion was exploratory in the swamp guppy but was specified in advance for the five further pairs of genomes, as were the tests of promoter mutations, gene conversion and wild-fish reads.
- **Outputs:** The strand and position of each tract were recorded, along with the differences between paired insertions. Odds ratios were estimated for each type of promoter defect.

### E2. RNA-seq of swamp guppy tissues shows that the ovary transcribes SINEs and that the edits in SINE RNA match the DNA tracts poorly.

The swamp guppy ovary expressed the SINE’s own transcript, which spanned the region where A-to-G tracts mainly occur (Fig. 3a). This transcript could guide an enzyme to edit the DNA, as has been proposed for transposon RNAs [12], although none of 4,061 ovary fragments came from the 709 copies with tracts (copies with as many other changes were similarly scarce). Alternatively, tracts could arise by reverse transcription of edited RNA, because clusters of A-to-G edits are widespread in RNA from repeats [13]. Heavily edited SINE RNA was indeed found, mostly from copies that lie antisense to a surrounding gene (32 RNA fragments, versus 2 from sense-oriented copies) and can thus yield double-stranded RNA, the usual substrate of ADARs. If this edited RNA were the source of the tracts, antisense copies would be expected to carry at least three times as many tracts as sense-oriented copies, but they carried fewer (age-matched odds ratio 0.56, 95% CI 0.41–0.77). Moreover, per-site rates of change correlated only weakly between the tracts and the edited antisense RNA (r = 0.33–0.38, or 0.57 after correction for noise in an independent count of stranded libraries), but strongly between two sets of DNA tracts (r = 0.96; Fig. 3b). Together, these results argue against edited antisense RNA as the source of the swamp guppy’s tracts.

![A swamp guppy ovary yields a SINE RNA that spans the tract region, and two bars beside paired strands show that DNA tracts correlate strongly with other DNA tracts (r = 0.96) but weakly with edited antisense RNA (r = 0.33 to 0.38, or 0.57 after noise correction).](figures/ev-rna-chart.svg)

**Fig. 3.** Edited SINE retrotransposon RNA poorly matches swamp guppy DNA tracts (clusters of five or more A-to-G changes). (a) The ovary expresses SINE RNA spanning the main tract region. (b) Per-site A-to-G rates correlate strongly between two sets of tracts (control, Pearson *r* = 0.96) but weakly between tracts and edited RNA from SINEs lying antisense to genes (0.33–0.38, upper value plotted). The latter correlation reaches 0.57 after noise correction in an independent count (dot), or 0.75 when RNA of uncertain origin is added (not shown). Bands join shared sites, whose positions are illustrative.

**Limitations.** Edited RNA could still produce the tracts, for example through cDNA reinsertion at the original locus. The per-site correlation between tracts and edited antisense RNA rose to 0.75 when RNA of uncertain origin was added.

- **Data:** Swamp guppy RNA-seq (D5); ADAR cell data (D6)
- **Inputs:** Swamp guppy RNA-seq covered ovary (SRR21715854, SRR21715855, SRR21715856), testis (SRR21715857, SRR21715858, SRR21715859), head (SRR21715846, SRR21715847, SRR21715860), and liver (SRR21715850, SRR21715853), with stranded libraries from whole fish (SRP387611), muscle (SRR21753546), and ovarian follicles (SRP516951). Other public reads came from ADAR-expressing yeast (SRP384668, SRP687487), zebrafish RNA:DNA hybrid pull-downs (SRP335733, SRP253438), and ADAR-mutant mice (DRP005739, SRP200481) and flies (SRP082965).
- **Method:** Read pairs were mapped to SINE copies with custom programs, and the strand of the ovary transcript was inferred from unstranded libraries. Pearson correlation was used to compare RNA edits with tracts site by site, and the edited regions of the SINE were located separately, in 55 stranded libraries. An exploratory test of reinsertion counted rare variants within and outside tracts.
- **Outputs:** Heavily edited RNA fragments and tracts were compared between antisense and sense-oriented copies, and each site was assigned a rate of change in DNA and in RNA.

### E3. Haplotype assemblies of fire corals contain similar template-strand tracts, which often lie just downstream of a promoter motif.

Fire corals (*Millepora*), which are colonial hydrozoans, showed the same strand bias as the swamp guppy: in *M. dichotoma*, 37 young 5′-intact SINE copies had an A-to-G tract on the template strand, whereas 7 had one on the sense strand (Fig. 4a). Separate analyses linked the coral tracts to a promoter motif found in repetitive elements. Tracts were rarer where this motif was disrupted than where it was intact (odds ratios of 0.10 and 0.18 in two species). Moreover, of 108 tracts identified by comparing alleles, 56 lay just downstream of the motif, compared with 2–6 in controls (Fig. 4b). The tracts extended beyond the element that carries the motif, so their position could be set either by the downstream sequence or by distance from the promoter. These possibilities were tested at 14 loci where an indel had shifted the downstream sequence relative to the motif. At 7 of these loci, the tract maintained its usual distance from the motif, whereas 1 locus showed the opposite pattern. This indel test therefore provides partial evidence that coral tracts form at a set distance from the promoter.

![Two bar charts, each under a drawing of fire coral DNA, show that 37 SINE copies have an A-to-G tract on the template strand against 7 on the sense strand, and that 56 of 108 tracts lie just downstream of a promoter motif against 2 to 6 in controls.](figures/ev-corals-chart.svg)

**Fig. 4.** In fire corals, A-to-G tracts (clusters of five or more A-to-G changes) favor the template strand and often lie just downstream of a promoter motif. (a) Among young copies of SINE retrotransposons with an intact 5′ end in *Millepora dichotoma*, 37 have a tract on the template strand, whereas 7 have one on the opposite (sense) strand, which serves as the control. (b) Of 108 tracts identified separately by comparing alleles, 56 lie just downstream of the motif, compared with 2–6 in controls, for which the bar shows the highest count. Base positions in the diagrams are illustrative.

**Limitations.** A set distance from the promoter remains uncertain because one event could have produced both indel and tract. The promoter link is incomplete, as 24 of 66 tracts in one set lacked an upstream motif.

- **Data:** Fire coral assemblies (D2); Long and wild reads (D4)
- **Inputs:** Paired haplotype assemblies came from *Millepora dichotoma*, *M. alcicornis*, and *M. complanata* (GCA_965112555.1, GCA_965112385.1, GCA_965112645.1, GCA_965112675.1, GCA_964656905.1, GCA_964656815.1). Long reads (unamplified PacBio HiFi) came from *M. alcicornis* (ERR14048070, ERR14048071) and *M. complanata* (ERR14048086).
- **Method:** In *M. alcicornis* and *M. dichotoma*, elements with disrupted and intact motifs were compared after matching for repeat family, age, and local divergence. Custom programs measured how far each changed base lay from the motif. The analyses were exploratory, although the failed test of disrupted motifs had a threshold specified in advance.
- **Outputs:** Tracts were counted by species, strand, and motif state, and their distance from the motif was recorded for each allele.

### E4. Genome assemblies of other fishes and of some distantly related animals, including a spider, also contain more tracts than expected by chance.

A broader screen for A-to-G tracts covered young SINEs with tRNA-derived promoters in 2,279 genome assemblies. Ray-finned fishes as a group had 2,057 tracts, compared with 213 expected by chance (Fig. 5a), and amphibians, insects, and spiders also had an excess. In a stricter count that masked CpG and variable sites, the excess persisted in the frog *Mantella aurantiaca*, the stick insect *Dryococelus australis*, and the spider *Leviellus thorelli* (Fig. 5b). As in the swamp guppy, tracts in all three animals lay mostly on the template strand and favored adenines that follow another adenine. The overall preferences of these tracts for neighboring bases also correlated with those in the swamp guppy (r = 0.49–0.84, compared with about 0–0.20 for isolated changes). Part of the swamp guppy pattern thus recurs in an animal as distantly related as the spider.

![Paired bars above animal silhouettes, beside a small drawing of an A-to-G tract, show 2,057 tracts against 213 expected by chance in ray-finned fishes, and 61, 91 and 38 SINE copies with a tract against 2.3, 10 and 9 expected in a frog, a stick insect and a spider.](figures/ev-screen-chart.svg)

**Fig. 5.** Ray-finned fishes and some distantly related animals have more tracts (clusters of five or more A-to-G changes) in young SINE retrotransposons than expected from shuffling changes among copies. (a) In a broad screen, pooled ray-finned fishes have 2,057 tracts, compared with 213 expected (1,963 and 187 without the swamp guppy). (b) In a stricter count that masks CpG and variable sites, tracts occur in 61 SINE copies in a frog, 91 in a stick insect, and 38 in a spider, compared with 2.3, 10, and 9 expected, respectively. The excess in the frog and stick insect depends on how tracts are defined.

**Limitations.** Excess tracts alone do not establish DNA editing, because some could derive from RNA. The excess shrank in the frog and almost vanished in the stick insect when tracts with too many other mutations were excluded.

- **Data:** Poeciliid and fish assemblies (D1); Other animal assemblies (D3)
- **Inputs:** None of the 2,279 assemblies came from a mammal or bird. They included those of two morays, a pygmy seahorse, the platyfish, and *Poeciliopsis gracilis* (GCA_029721435.1, GCA_051994645.1, GCA_051943395.1, GCF_002775205.1, GCA_911649635.1), as well as those of the frog, the stick insect, two spiders, a cockroach, and the silkworm (GCA_048565335.1, GCA_029891345.1, GCA_965183905.1, GCA_051312355.1, GCA_053541225.1, GCF_030269925.1). The separate analysis used a sample of copies and added the frog’s second haplotype (GCA_048565345.1) and a swamp guppy assembly (GCA_057379785.1).
- **Method:** A custom program used tRNA-like promoters as seeds to find SINE copies in at most the first 1.0 or 1.3 Gb of each assembly. Changes in each copy were scored against its subfamily consensus and then shuffled to estimate the number of tracts expected by chance. The stricter count allowed transitions in the seeds, and a site was masked as variable if it differed in more than 5% of copies. Strand bias was scored separately, and preferences for neighboring bases (trinucleotides) were compared using Pearson correlation. To find deaminase genes, six assemblies were translated in all frames and searched with 34 domain profiles. The screen and the search for large tracts (ten or more changes) were exploratory.
- **Outputs:** Observed and expected tracts were totaled by species and group. Strand bias, preferences for neighboring bases, and deaminase genes were recorded by species.

## Validation

_None._

## Follow-ups

*If swamp guppies make heritable A-to-G edits in the DNA of some SINE retrotransposons…*

### Q1. Does editing disable active SINE copies or turn them into founders of new subfamilies?

Even rare edits could steer transposon evolution by striking the transcribed copies that seed new insertions. A defense that mutates repeats has inactivated a retrotransposon in most strains [14] of the fungus *Neurospora*, and mutations inside human *Alu* SINEs can alter their mobility [15]. Yet an eel SINE can be mobilized through its 3′ tail [16], so swamp guppy copies edited between promoter and tail might still multiply. An answer could reveal whether A-to-G editing of already inserted copies parallels the fungal defense or diversifies the host’s parasites.

### Q2. Could tRNA genes escape editing simply by being shorter than the SINEs derived from them?

A genome that mutates its transposons risks damaging the essential genes they resemble. Many SINEs took their promoters from tRNA genes, which in fruit flies are associated with RNA:DNA hybrids [17], the proposed substrate of SINE editing. In fire corals, A-to-G tracts may form at a set distance from the promoter, so edits could land beyond a short tRNA gene, where transcription tends to continue in humans [18]. Finding tracts just past tRNA genes might show that length alone separates transposon from host gene.

## Data sources

### D1. Poeciliid and fish assemblies

Genome assemblies of *Poecilia picta*, *Micropoecilia bifurca*, morays, pygmy seahorse, platyfish, and *Poeciliopsis gracilis*

- [GCA_033032245.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_033032245.1/)
- [GCA_905332405.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_905332405.1/)
- [GCA_903067115.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_903067115.1/)
- [GCA_057379785.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_057379785.1/)
- [GCA_052054765.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_052054765.1/)
- [GCA_903067075.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_903067075.1/)
- [GCA_029721435.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029721435.1/)
- [GCA_051994645.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051994645.1/)
- [GCA_051943395.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051943395.1/)
- [GCF_002775205.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_002775205.1/)
- [GCA_911649635.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_911649635.1/)

### D2. Fire coral assemblies

Two haplotype assemblies each of *Millepora dichotoma*, *M. alcicornis*, and *M. complanata*

- [GCA_965112555.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965112555.1/)
- [GCA_965112385.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965112385.1/)
- [GCA_965112645.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965112645.1/)
- [GCA_965112675.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965112675.1/)
- [GCA_964656905.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964656905.1/)
- [GCA_964656815.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964656815.1/)

### D3. Other animal assemblies

Assemblies of a frog, a stick insect, spiders, a cockroach, and the silk moth

- [GCA_048565335.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_048565335.1/)
- [GCA_048565345.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_048565345.1/)
- [GCA_029891345.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_029891345.1/)
- [GCA_965183905.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965183905.1/)
- [GCA_051312355.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051312355.1/)
- [GCA_053541225.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_053541225.1/)
- [GCF_030269925.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_030269925.1/)

### D4. Long and wild reads

PacBio HiFi reads of fire corals and one male swamp guppy; raw reads of six wild fish

- [ERR14048070](https://www.ebi.ac.uk/ena/browser/view/ERR14048070)
- [ERR14048071](https://www.ebi.ac.uk/ena/browser/view/ERR14048071)
- [ERR14048086](https://www.ebi.ac.uk/ena/browser/view/ERR14048086)
- [SRR36097914](https://www.ncbi.nlm.nih.gov/sra/?term=SRR36097914)
- [PRJNA528814](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA528814)

### D5. Swamp guppy RNA-seq

*Poecilia picta* RNA-seq from ovary, testis, head, and liver

- [SRR21715854](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715854)
- [SRR21715855](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715855)
- [SRR21715856](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715856)
- [SRR21715857](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715857)
- [SRR21715858](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715858)
- [SRR21715859](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715859)
- [SRR21715846](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715846)
- [SRR21715847](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715847)
- [SRR21715860](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715860)
- [SRR21715850](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715850)
- [SRR21715853](https://www.ncbi.nlm.nih.gov/sra/?term=SRR21715853)

### D6. ADAR cell data

Yeast expressing ADARs, zebrafish hybrid pull-downs, mouse ADAR mutants, and fly *Adar* mutants

- [SRP384668](https://www.ncbi.nlm.nih.gov/sra/?term=SRP384668)
- [SRP687487](https://www.ncbi.nlm.nih.gov/sra/?term=SRP687487)
- [SRP335733](https://www.ncbi.nlm.nih.gov/sra/?term=SRP335733)
- [SRP253438](https://www.ncbi.nlm.nih.gov/sra/?term=SRP253438)
- [DRP005739](https://www.ncbi.nlm.nih.gov/sra/?term=DRP005739)
- [SRP200481](https://www.ncbi.nlm.nih.gov/sra/?term=SRP200481)
- [SRP082965](https://www.ncbi.nlm.nih.gov/sra/?term=SRP082965)

## References

1. Zheng et al. 2017, Nucleic Acids Research. “DNA editing in DNA/RNA hybrids by adenosine deaminases that act on RNA.” Human ADARs deaminated 2'-deoxyadenosines in the DNA strand of DNA/RNA hybrids, including guide-RNA-targeted sites in M13 phage ssDNA, with sequence-dependent efficiency. [Link](https://doi.org/10.1093/nar/gkx050)
2. Tang et al. 2022, Nature. “Breakage of cytoplasmic chromosomes by pathological DNA base excision repair.” RNA–DNA hybrids in micronuclei were edited by ADARs, generating deoxyinosine that the glycosylase MPG converts into abasic sites, whose cleavage fragments the chromosomes. [Link](https://doi.org/10.1038/s41586-022-04767-1)
3. Tsuruoka et al. 2013, Journal of Biological Chemistry. “ADAR1 Protein Induces Adenosine-targeted DNA Mutations in Senescent Bcl6 Gene-deficient Cells.” Exogenous ADAR1 induced adenosine-to-guanosine DNA mutations in IgM B cells from ADAR1-transgenic mice and in wild-type mouse embryonic fibroblasts, with Bcl6 repressing ADAR1. [Link](https://pubmed.ncbi.nlm.nih.gov/23209284/)
4. Steele & Lindley 2025, International Journal of Molecular Sciences. “Deaminase-Driven Reverse Transcription Mutagenesis in Oncogenesis: Critical Analysis of Transcriptional Strand Asymmetries of Single Base Substitution Signatures.” Reanalyzing COSMIC strand asymmetries, it proposed that ADAR A-to-I deamination of transcribed-strand DNA at R-loops leaves hypoxanthine, generating excess T-to-C mutations on the nontranscribed strand. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11817618/)
5. Tasakis et al. 2020, bioRxiv. “ADAR1 can drive Multiple Myeloma progression by acting both as an RNA editor of specific transcripts and as a DNA mutator of their cognate genes.” In 23 myeloma patients, new DNA mutations emerged at loci surrounding A-to-I RNA editing sites, suggesting ADAR1 also acts as a DNA mutator of its cognate genes. [Link](https://doi.org/10.1101/2020.02.11.943845)
6. Mettrop et al. 2026, bioRxiv. “Hypermutability of integrated sequences of viral origin in a Chlorarachniophyte.” In mutation-accumulation lines of the alga *Bigelowiella natans*, two integrated viral regions gained heritable mutations, almost all A:T to G:C. [Link](https://doi.org/10.64898/2026.01.13.699255)
7. Livnat & Melamed 2023, Theory in Biosciences. “Evolutionary honing in and mutational replacement: how long-term directed mutational responses to specific environmental pressures are possible.” Proposed that evolving A-to-I RNA editing by ADARs drives heritable A→G DNA mutations at edited sites, possibly via ADAR directly mutating transcribed DNA. [Link](https://doi.org/10.1007/s12064-023-00387-z)
8. Lindley & Hall 2018, Mutation Research: Fundamental and Molecular Mechanisms of Mutagenesis. “APOBEC and ADAR deaminases may cause many single nucleotide polymorphisms curated in the OMIM database.” Analyzing 789 disease-associated OMIM SNPs, it found codon-position biased substitutions at deaminase motifs, including ADAR A-to-I sites, suggesting deamination may shape human germline variants. [Link](https://doi.org/10.1016/j.mrfmmm.2018.03.008)
9. Carmi et al. 2011, Nature Communications. “Large-scale DNA editing of retrotransposons accelerates mammalian genome evolution.” Across mammalian genomes and retrotransposon families, many retrotransposon copies carried long nonrandom G-to-A mutation clusters characteristic of APOBEC3 editing. [Link](https://doi.org/10.1038/ncomms1525)
10. Polak & Arndt 2008, Genome Research. “Transcription induces strand-specific mutations at the 5′ end of human genes.” Human germline substitution patterns showed excess C→T over G→A on the nontemplate strand within 1–2 kbp of gene 5′ ends, attributed hypothetically to transcription-exposed single-stranded DNA deamination. [Link](https://pubmed.ncbi.nlm.nih.gov/18463301/)
11. Thornlow et al. 2018, Proceedings of the National Academy of Sciences. “Transfer RNA genes experience exceptionally elevated mutation rates.” Estimated that broadly expressed tRNA loci mutate 7–10 times faster than the genome average; C→T and G→A were the most common low-frequency variants, consistent with transcription-associated mutagenesis. [Link](https://doi.org/10.1073/pnas.1801240115)
12. Zamai 2020, Cells. “Unveiling Human Non-Random Genome Editing Mechanisms Activated in Response to Chronic Environmental Changes: I. Where Might These Mechanisms Come from and What Might They Have Led To?” This hypothesis paper proposed that ADARs, guided by double-stranded transposon transcripts, might directly induce A-to-G DNA mutations in RNA–DNA hybrids, as seen in immunoglobulin hypermutation. [Link](https://doi.org/10.3390/cells9112362)
13. Porath et al. 2017, Genome Biology. “Massive A-to-I RNA editing is common across the Metazoa and correlates with dsRNA abundance.” Across 19 metazoans from coral to human, clustered A-to-G mismatches dominated hyper-edited reads, resided mostly in repeats forming putative dsRNA, and were absent from ADAR-lacking yeast and *Arabidopsis*. [Link](https://doi.org/10.1186/s13059-017-1315-y)
14. Kinsey et al. 1994, Genetics. “The Neurospora transposon Tad is sensitive to repeat-induced point mutation (RIP).” The *Neurospora crassa* retrotransposon *Tad* was susceptible to repeat-induced point mutation, and strains lacking active *Tad* carried related sequences with numerous mutations of that type. [Link](https://doi.org/10.1093/genetics/138.3.657)
15. Comeaux et al. 2009, Genome Research. “Diverse cis factors controlling Alu retrotransposition: What causes Alu elements to die?” Random mutations in the right monomer of human *Alu* elements, along with features of their 3′ ends, modulated how efficiently the elements retrotransposed. [Link](https://doi.org/10.1101/gr.089789.108)
16. Kajikawa and Okada 2002, Cell. “LINEs Mobilize SINEs in the Eel through a Shared 3′ Sequence.” In cultured human cells, the reverse transcriptase of an eel LINE retrotransposon recognized the LINE’s 3′ tail and the similar tail of an eel SINE. [Link](https://doi.org/10.1016/s0092-8674%2802%2901041-3)
17. Stanek et al. 2022, PLoS Genetics. “Sex-specific variation in R-loop formation in Drosophila melanogaster.” In *Drosophila melanogaster*, R-loops, which contain an RNA:DNA hybrid, were associated with tRNA genes, small nuclear RNA genes, and highly expressed genes, among other sites. [Link](https://doi.org/10.1371/journal.pgen.1010268)
18. Orioli et al. 2011, Nucleic Acids Research. “Widespread occurrence of non-canonical transcription termination by human RNA polymerase III.” Human RNA polymerase III tended to run into the DNA downstream of tRNA genes, as expected from extensive read-through of their termination signals. [Link](https://doi.org/10.1093/nar/gkr074)

## Related conjectures

- [304. RNA edits made by ADAR may be inherited as DNA changes in some human retrocopies](../../03-splicing/304-rna-edits-in-retrocopies/conjecture.md)
- [87. An RNA-editing enzyme may have directed heritable mitochondrial DNA mutations in abaca and related bananas](../../02-gene-editors/087-sequence-specific-mutations-in-banana/conjecture.md)
- [153. Hypermutation of untranscribed DNA may have depleted TA dinucleotides across two-fifths of a diatom genome](../../05-genome-rearrangement/153-ta-loss-in-a-diatom-genome/conjecture.md)
- [97. Nicks or labile bases in template-strand DNA may mark RNA editing sites in *Filamoeba* mitochondria](../../03-splicing/097-dna-breaks-and-rna-editing/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). The swamp guppy may make heritable A-to-G edits in the DNA of its SINE retrotransposons (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/184

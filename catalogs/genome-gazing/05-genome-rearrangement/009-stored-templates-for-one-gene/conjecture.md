---
id: 9
title: "A mouse gut bacterium may vary a surface protein by accurately copying dozens of stored templates"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genome-rearrangement"
topics: ["Bacteria", "Genome rearrangement", "Mobile elements", "Gut", "Mobile genetic elements", "Retroelements", "Recombination", "Microbiology", "Mobile DNA", "Gene conversion", "Gut bacteria", "Mouse-gut Erysipelotrichaceae isolate MGBC000147 and gut relatives", "Microbes", "Genes and RNA", "Evolution", "DNA reads", "Genomes", "RNA reads"]
related: [78, 128, 95, 12]
version: 7
released_at: "2026-12-17T16:18:45Z"
source: "https://conjectures.claude.com/genome-gazing/9"
---

# 9. A mouse gut bacterium may vary a surface protein by accurately copying dozens of stored templates

## Teaser

A single culture contained about 80 versions of one gene segment, each a near-exact copy of a different template stored elsewhere in the genome.

## Significance if true

Bacteria can vary a protein by overwriting part of its gene with a copy of a template stored elsewhere in the genome. Diversity-generating retroelements typically make such copies from a single template, and the variation comes from errors introduced by their reverse transcriptase. If the conjecture is correct, variation in a mouse-gut bacterium that encodes a related enzyme would come instead from a large store of different templates, each copied almost exactly. One genome would thus supply a bacterial population with many ready-made versions of a protein.

## Summary

Diversity-generating retroelements (DGRs) copy their template through an RNA intermediate [1] and introduce mutations mainly at adenines [2][3], although one DGR with six templates shows few adenine changes [4]. Some pathogens instead store many silent DNA cassettes [5] and use gene conversion to copy them directly into an expressed gene [6][7]. Reanalysis of the genome of a mouse-gut Erysipelotrichaceae isolate [8] now reveals features of both systems. The isolate encodes a DGR-type reverse transcriptase and also stores 137 templates for one segment (the slot) of a predicted surface-protein gene (Fig. 1a). In DNA reads from one culture, the slot occurs in about 80 versions, each matching a different template (Fig. 1b). Unlike typical DGR products, these versions are near-exact copies, with only 9 of 6,467 sequenced adenines changed. Gut metagenomes show similarly accurate copies in related bacteria. The isolate may thus diversify its predicted surface-protein gene by accurately copying from the stored templates (Fig. 1a).

![A diagram contrasts a typical diversity-generating retroelement (DGR), whose reverse transcriptase (RT) copies one template through RNA with adenine errors, with a mouse-gut bacterium whose 137 stored templates may be copied accurately into a slot in a predicted surface protein gene. The bacterium encodes a DGR-type RT whose role is untested. Bar charts show about 80 slot versions in one culture, versus essentially one per control storage site, and adenines rarely changed (0.14% in slot copies, 0.02% in stored templates).](figures/figure.svg)

**Fig. 1.** A mouse-gut bacterium may diversify one segment (the slot) of a predicted surface-protein gene by accurately copying from stored templates. (a) A typical diversity-generating retroelement (DGR) uses its reverse transcriptase (RT) to copy one template through RNA into a gene and mutates adenines (×). The bacterium instead stores 137 templates (distinguished by symbols) whose copies may overwrite the slot. The bacterium encodes a DGR-type RT whose role is untested. Solid lines mark observations, and dashed lines mark proposed steps and products. (b) In DNA reads from one culture, about 80 versions appeared in the slot, each matching a different stored template (of 137). Storage sites, where the templates reside, served as a control for library chimeras and almost never carried another site’s template (1 template at each of 97 sites, except in 4 of 19,903 reads). (c) In the same culture, sequenced adenines were rarely changed in slot copies (9 of 6,467, 0.14%), although more often than in the stored templates used as a control (45 of 192,795, 0.02%).

## Outcome

_None._

## Evidence

### E1. The genome assembly of a mouse-gut isolate contains 137 dispersed templates for one gene segment (the slot) and encodes a DGR-type reverse transcriptase.

In the assembly, the slot is identical over all 229 nucleotides to a template stored elsewhere in the genome. This template is one of 137 that lie in 60 clusters and share both ends with the slot. The shared ends are mostly just 10–18 nucleotides long, and the sequence between them varies. Despite this variation, 133 of the templates are open reading frames for the same segment of a predicted surface protein, and closely related templates show purifying selection (dN/dS 0.28–0.31). The templates therefore appear to encode ready-made versions of this segment. A candidate enzyme for copying the templates is the DGR-type reverse transcriptase, which is encoded beside its partner protein Avd and has an intact catalytic motif in the isolate and six sister species. In a *Bordetella* phage DGR, RNA downstream of the template folds back onto it and primes the corresponding enzyme [3]. At least 125 of the isolate’s 137 templates have a predicted downstream hairpin, compared with only 10–21% of control sequences. Along with the reverse transcriptase, these hairpins raise the possibility that the templates are copied through RNA.

**Limitations.** The default explanation remains gene conversion from DNA [6], not reverse transcription. Hairpin priming lacks clear support: stronger hairpins did not consistently mean more copying, one hairpinless template was copied, and few templates retain the enzyme-binding region.

- **Data:** Isolate genome assembly (D1); GTDB taxonomy; Frog and lizard guts (D5)
- **Inputs:** The genome assembly (GCA_910575705.1) of the mouse-gut Erysipelotrichaceae isolate MGBC000147 (1.85 Mb in 11 contigs, GTDB release 232). Gut DNA of frogs (PRJNA1132180) and lizards (PRJEB76898), which carry the six sister species. Published descriptions of the template [3] and target [9] of the *Bordetella* phage DGR.
- **Method:** Custom programs found the templates (about 220 nucleotides each) by searching for their two shared 10-nucleotide ends, and shuffled ends served as the control. Templates within 2 kb of each other were counted as one cluster. A hairpin was defined as a stem of five base pairs (G·U allowed) that directly followed a template and enclosed 35–65 nucleotides. For hairpins, the control sequences were shuffled or taken from upstream or elsewhere in the genome. Proteins were classified with Pfam, and genes in gut DNA were assigned to sister species by co-occurrence.
- **Outputs:** The position, length, shared ends, reading frame, and hairpin of each template. Distances between the templates and the reverse transcriptase gene. Protein families encoded in the genome.

### E2. DNA reads from one culture of the isolate contain about 80 versions of the slot, each a near-exact copy of a different template.

In a reanalysis of the culture’s sequencing run [8], reads from the slot collectively carried 77–80 of the 137 templates (in one count, 80 versions, 48 of them on three or more fragments; fragments that read an edge of the slot gave 64; Fig. 2a). Such diversity could reflect a mixture of diverged strains, which would also differ outside the slot. However, a scan of 93% of the genome found no point substitution at a frequency of 1.5% or more. This uniformity argues against a well-diverged strain making up more than a few percent of the culture. Library chimeras are likewise an unlikely explanation, because they would also affect the templates’ storage sites, where only 4 of 19,903 reads carried another site’s template (Fig. 2a). If templates were moved into the slot rather than copied, these sites would be left empty or refilled by reciprocal exchange. Separate counts detected no empty sites and far fewer refilled ones than exchange predicts, which points to copying. The copies were nearly exact, as 153 of 161 DNA fragments that crossed the slot’s 3′ end matched a template’s end perfectly (Fig. 2b). Even adenines, which typical DGRs mutate, were rarely changed (9 of 6,467; Fig. 1c). A second count without filtering by base quality gave 11 of 3,559, or 6 of 3,157 without one template. Together, these results suggest that the slot’s diversity arose by accurate copying from the stored templates.

![DNA reads drawn under a genome map and counted in bars carry one template at each storage site, in all but 4 of 19,903 reads, but 77–80 of 137 templates at the slot, and 153 of 161 slot fragments match a template’s end perfectly.](figures/ev-culture-chart.svg)

**Fig. 2.** DNA reads from one Erysipelotrichaceae culture contain about 80 versions of the slot, a segment of a predicted surface-protein gene. Each version nearly or exactly matches a different stored sequence (template, distinguished by symbols). (a) Slot reads collectively carry 77–80 of 137 templates (80 plotted). Storage sites, the templates’ own loci, control for library chimeras. The 97 sites examined carry one template each, except in 4 of 19,903 reads. The reads drawn are illustrative. (b) Of 161 DNA fragments crossing the slot’s 3′ end, 153 match a template’s end perfectly and 8 do not. The cross marks a mismatch.

**Limitations.** Coexisting versions do not establish ongoing switching, because they could predate the bacterium’s isolation. A variant-based test for single-cell ancestry was undecided under strict repeat masking and argued against a pure culture under looser masking.

- **Data:** Culture sequencing run (D2); Isolate genome assembly (D1); Mouse gut metagenomes (D3)
- **Inputs:** One DNA library (ENA run ERR2868779, median depth 339 reads) and the genome assembly (GCA_910575705.1) of isolate MGBC000147, both from a published culture collection [8]. Six mouse gut metagenomes for comparison (SRR40792058, ERR12718325, SRR24675146, and SRR24675148 to SRR24675150).
- **Method:** Custom programs counted the templates in all slot reads (683–778 fragments) and, as the chimera control, at 97 storage sites. Fragments across the slot’s 3′ end were matched to a template’s last 40 nucleotides, with one mismatch allowed. Separate programs with different rules counted adenine changes and tested for reciprocal exchange. The genome scan covered 1,715,785 unmasked positions, and each substitution required three reads (at least 95% identity) on each strand. The founder test counted positions with a variant at 5% frequency. Its genome-wide cutoffs (fewer than 25 positions for one founder, at least 50 for a mixture) were specified in advance, whereas the stricter masking was exploratory.
- **Outputs:** Fragments per slot version, genome-wide counts of point substitutions, frequencies of structural variants, the template in each storage-site read, and changed adenines in the slot and in stored templates.

### E3. Gut metagenomes reveal near-exact copies in relatives of the isolate and give some support to copying directly from DNA rather than through RNA.

In one gecko’s gut, a relative of the isolate also had many slot versions (26 templates among 56 slot reads). In a second count of 57 reads, these versions were near-exact copies, with mismatches as rare (5 in 4,284 nucleotides) as in the flanking DNA (6 in 4,038 nucleotides; Fig. 3a), and a frog-gut relative showed similar accuracy. Such copies could be made through RNA (by reverse transcription) or directly from DNA (by gene conversion or break repair). In the RNA route, a DGR-type enzyme could introduce adenine changes, and slots in mouse guts did carry a modest excess (at most 99 changes, compared with 61 expected). However, two other observations favor the DNA route. First, some slots included the intervening sequence between stored templates, which reverse transcription of a single template should leave out. Copying from DNA was expected to bring this sequence into at least 3% of slot reads, a level reached in three mouse guts and in the gecko, where about one slot in six contained the sequence (Fig. 3b). Second, nine gut phage species have similar template stores but lack a detectable reverse transcriptase. Five nevertheless carry alternative templates in their slots, although only two do so within one strain. Near-exact copies might thus arise without reverse transcription.

![Bars show mismatches as rare in the slot of a gecko-gut bacterium (5 in 4,284 nucleotides) as in flanking DNA (6 in 4,038), and intervening sequence, which copying through RNA should leave out, reaching the 3% of slot reads expected from DNA in one gecko gut (about 1 in 6) and three mouse guts but not found in nine other guts or the isolate’s culture.](figures/ev-guts-chart.svg)

**Fig. 3.** Copies of stored templates in the slot, a variable gene segment, are near-exact and might arise directly from DNA. (a) In a gecko-gut relative of the Erysipelotrichaceae isolate, slots carry 1.2 mismatches per 1,000 nucleotides, compared with 1.5 in flanking DNA, the control for background error. (b) Reverse transcription of one template should omit the intervening sequence between templates, whereas copying from DNA should bring it into at least 3% of slot reads. This sequence was found in one gecko gut (about 17%) and three mouse guts (at least 3%), but not in nine other guts or the isolate's culture.

**Limitations.** RNA-based copying remains possible because transcripts could span two templates and phages could borrow reverse transcriptase. In an unrelated bacterium, strains with this enzyme disrupted showed fewer new copies (10 versus 68 expected), possibly reflecting shared descent.

- **Data:** Amphibian and reptile guts (D4); Mouse gut metagenomes (D3); IMG/VR phage database
- **Inputs:** Gut DNA reads of a gecko (SRR40086453) and a toad (SRR40086423), both from project PRJNA1506909, and of frogs (PRJNA1506909 and PRJNA1132180). Mouse gut metagenomes, including the three with intervening sequence in the slot (SRR40417040 to SRR40417042), 53 for the adenine count and those of nine studies for *Coproplasma*. Sequences of the nine uncultured phage species (all from one branch, taken partly from IMG/VR 4.1) and of three further phages (SRR16767942, SRR7530098, ERR12023859, and ERR12022033). Assemblies of about 559,000 SRA runs (2025 and 2026).
- **Method:** Custom programs compared reads across the slot’s 3′ end with the templates assembled from each gut, and flanking DNA gave the error baseline. Slots with intervening sequence were reconstructed from fragments that spanned their junctions. The test in the isolate’s species compared slot diversity (the probability that two fragments differ) between mouse guts in which the reverse transcriptase gene was intact (36 studies) or out of frame (four studies). The test for intervening sequence was specified in advance, whereas the adenine count in 53 guts was exploratory.
- **Outputs:** Templates and mismatches per slot, the frequency of slots with intervening sequence, and observed and expected adenine changes in each set of guts.

### E4. Mouse-gut RNA reads from one study are nevertheless compatible with copying through RNA, because the reverse transcriptase is expressed and slot mRNA has a small excess of adenine changes.

Strand-specific bulk RNA-seq data from the cecal contents of six mice were reanalyzed for signs of copying through RNA in the isolate’s species. This route would require transcripts of the stored templates and of the reverse transcriptase gene, and both were detected (Fig. 4a). In addition, any errors made by a DGR-type enzyme would fall mainly at adenines, and slot mRNA showed this bias. Relative to its matching templates, the mRNA carried 9 changes at adenines, compared with 2 expected (Fig. 4b). By contrast, the other bases showed no excess (3 changes, compared with 4 expected). Both the transcripts and the adenine bias fit a role for the reverse transcriptase in making the copies.

![A diagram marks template RNA and reverse transcriptase RNA as detected on a proposed copying route into the slot, where the enzyme may miscopy adenines, and columns show 9 changes at adenines in slot mRNA against 2 expected, and 3 at other bases against 4 expected.](figures/ev-rna-chart.svg)

**Fig. 4.** Cecal RNA reads from six mice fit, but do not establish, copying through RNA into the slot, a variable segment of a predicted bacterial surface-protein gene. (a) Transcripts of the stored templates (symbols) and the reverse transcriptase gene were detected. In the proposed route (dashed), the enzyme copies template RNA into the slot and may miscopy adenines. (b) Relative to its matching templates, slot mRNA carries 9 changes at adenines compared with 2 expected, whereas it carries 3 changes at other bases (control) compared with 4 expected. Eight of the nine adenine changes came from one mouse.

**Limitations.** These reads do not establish an RNA intermediate, because each observation also fits copying from DNA. Highly transcribed templates were not detectably more common in the slot, contrary to what an RNA route might predict.

- **Data:** Mouse gut RNA (D6); Isolate genome assembly (D1)
- **Inputs:** Strand-specific RNA libraries of cecal contents from six mice (PRJNA612095). Further RNA libraries from the same study and from two other mouse studies (one of them PRJNA1131817). Template sequences from assembly GCA_910575705.1.
- **Method:** Custom programs compared slot mRNA with the matching templates and counted changes at adenines and at other bases. The division of the data for this count was exploratory. The frequency of each template in the slot was also tested for a correlation with its RNA level.
- **Outputs:** Observed and expected changes in slot mRNA for each base, and correlations between a template’s frequency in the slot and its RNA level.

## Validation

_None._

## Follow-ups

*If a mouse-gut bacterium varies a predicted surface protein by accurately copying from stored templates…*

### Q1. Does the reverse transcriptase create new templates by occasionally miscopying existing ones?

Accurate copying of whole templates only reuses existing variants, so long-term adaptation needs a source of new ones. The reverse transcriptase complex of a *Bordetella* phage miscopies adenines [3], and transplanted recognition sequences can direct its mutated copies to another gene [9]. The gut bacterium retains a related enzyme although the observed copies are nearly exact, so the enzyme may instead add occasional mutated templates to the store. Template pairs that differ mainly at adenines could reveal a system that creates variants rarely and reuses them often.

### Q2. Do different templates let cells of one strain attach to different surfaces in the gut?

Stored gene variants, which help some pathogens evade antibodies, could also determine where a bacterium lives. Selection favors amino acid diversity [10] among the stored antigen variants of *Borrelia burgdorferi* but appears to limit such diversity among closely related templates within the gut bacterium. Each template might preserve its own binding specificity, much as variants of one *Bordetella* phage protein target different bacterial receptors [11]. Versions of the predicted surface protein that bind mucus, dietary fiber, or other bacteria could show that one strain acts as many specialists.

## Data sources

### D1. Isolate genome assembly

Genome of mouse-gut Erysipelotrichaceae isolate MGBC000147, 11 contigs

- [GCA_910575705.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_910575705.1/)

### D2. Culture sequencing run

Short DNA reads of the isolate’s culture, one library

- [ERR2868779](https://www.ebi.ac.uk/ena/browser/view/ERR2868779)

### D3. Mouse gut metagenomes

Gut DNA reads of three mice carrying the isolate’s species

- [SRR40417040](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40417040)
- [SRR40417041](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40417041)
- [SRR40417042](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40417042)

### D4. Amphibian and reptile guts

Gut DNA of 25 amphibian and reptile species, including a gecko and toads

- [PRJNA1506909](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1506909)
- [SRR40086453](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40086453)
- [SRR40086423](https://www.ncbi.nlm.nih.gov/sra/?term=SRR40086423)

### D5. Frog and lizard guts

Gut DNA reads carrying six sister species

- [PRJNA1132180](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1132180)
- [PRJEB76898](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB76898)

### D6. Mouse gut RNA

Strand-specific RNA libraries of mouse cecal contents, one study

- [PRJNA612095](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA612095)

## References

1. Guo et al. 2008, Molecular Cell. “Diversity-Generating Retroelement Homing Regenerates Target Sequences for Repeated Rounds of Codon Rewriting and Protein Diversification.” In a *Bordetella* bacteriophage diversity-generating retroelement, homing proceeded through a TR-containing RNA intermediate and did not require RecA. [Link](https://doi.org/10.1016/j.molcel.2008.07.022)
2. Roux et al. 2021, Nature Communications. “Ecology and molecular targets of hypermutation in the global microbiome.” Across more than 30,000 metagenomic DGRs in six clades, template–variable repeat alignments overwhelmingly showed at least 75% of mismatches at template adenines, with only seven exceptional clusters. [Link](https://doi.org/10.1038/s41467-021-23402-7)
3. Handa et al. 2018, Nucleic Acids Research. “Template-assisted synthesis of adenine-mutagenized cDNA by a retroelement protein complex.” The *Bordetella* phage DGR reverse transcriptase–Avd complex mutagenized template adenines promiscuously in vitro, on DGR and non-DGR RNA, but polymerized processively only on DGR RNA. [Link](https://doi.org/10.1093/nar/gky620)
4. Yan et al. 2019, BMC Genomics. “Discovery and characterization of the evolution, variation and functions of diversity-generating retroelements using thousands of genomes and metagenomes.” A *Pseudomonas costantinii* BS2773 DGR had six templates and 91 TR-VR pairs, mostly non-adenine with few adenine substitutions, concentrated in one large adhesin gene. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC6642488/)
5. Zhang et al. 1997, Cell. “Antigenic Variation in Lyme Disease *Borreliae* by Promiscuous Recombination of VMP-like Sequence Cassettes.” Reported antigenic variation in Lyme disease borreliae arising through promiscuous recombination of VMP-like sequence cassettes. [Link](https://doi.org/10.1016/s0092-8674%2800%2980206-8)
6. Barbet et al. 2025, Pathogens. “Generation of Population-Level Diversity in *Anaplasma phagocytophilum* msp2/p44 Gene Repertoires Through Recombination.” *Anaplasma phagocytophilum* varied MSP2/P44 by gene conversion, copying central variable regions from about 100 silent pseudogenes into one expression site; silent repertoires also recombined among strains. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11946796/)
7. Lin et al. 2021, PLoS Neglected Tropical Diseases. “Longitudinal TprK profiling of in vivo and in vitro-propagated *Treponema pallidum subsp. pallidum* reveals accumulation of antigenic variants in absence of immune pressure.” *Treponema pallidum* varied *tprK* by gene conversion from 53 donor sites, joined over 4-nucleotide repeats, in culture as well as in animals. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC8480903/)
8. Beresford-Jones et al. 2022, Cell Host & Microbe. “The Mouse Gastrointestinal Bacteria Catalogue enables translation between the mouse and human gut microbiotas via functional mapping.” Sequenced 276 mouse gut bacterial isolates, depositing reads under PRJEB18589 and assemblies under PRJEB45232. [Link](https://doi.org/10.1016/j.chom.2021.12.003)
9. Guo et al. 2011, PLoS Genetics. “Target Site Recognition by a Diversity-Generating Retroelement.” In a *Bordetella* phage DGR, a hairpin or cruciform just downstream of the target was required for efficient copying, and other phage DGRs have similar structures. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3240598/)
10. Graves et al. 2013, PLoS Pathogens. “Natural Selection Promotes Antigenic Evolvability.” In each analyzed strain of the Lyme disease bacterium *Borrelia burgdorferi*, sequence data supported selection for amino acid diversity among unexpressed cassettes of the surface antigen VlsE. [Link](https://doi.org/10.1371/journal.ppat.1003766)
11. Liu et al. 2002, Science. “Reverse Transcriptase-Mediated Tropism Switching in Bordetella Bacteriophage.” A group of *Bordetella* phages switched tropism through template-dependent, reverse transcriptase-mediated substitutions in *mtd*, the gene that specified which host receptors they used. [Link](https://doi.org/10.1126/science.1067467)

## Related conjectures

- [78. Some giant phages may diversify a protein by copying stored DNA cassettes into its gene](../../05-genome-rearrangement/078-cassette-arrays-in-giant-phages/conjecture.md)
- [128. A reverse transcriptase in gut *Alistipes* bacteria may mutate surface-protein genes by recopying their 3′ ends](../../05-genome-rearrangement/128-hypervariable-bacterial-gene-ends/conjecture.md)
- [95. A diversity-generating retroelement in equid gut bacteria may rewrite entire peptide cores behind a conserved leader](../../05-genome-rearrangement/095-retroelement-randomized-peptides/conjecture.md)
- [12. A gut phage recombinase may shuffle nonidentical repeats within a gene](../../05-genome-rearrangement/012-shuffling-within-a-phage-gene/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). A mouse gut bacterium may vary a surface protein by accurately copying dozens of stored templates (Version 7). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/9

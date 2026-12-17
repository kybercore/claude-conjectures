---
id: 223
title: "A deaminase of oomycetes and diatoms may contain a relative of the prokaryotic CRISPR sensor CARF"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Protists and algae", "RNA-guided systems", "Gene evolution", "Protein structure", "Immunity and defense", "CRISPR", "Gene gain and loss", "Protein folds", "Deaminases", "Protists", "Algae", "Protein evolution", "Comparative genomics", "CARF domain", "cytidine deaminase", "stramenopiles", "Oomycetes, diatoms, and other protists", "Microbes", "Proteins", "Evolution", "Genomes", "Structures", "Protein databases"]
related: [155, 318, 279, 153]
version: 2
released_at: "2026-12-17T16:21:10Z"
source: "https://conjectures.claude.com/genome-gazing/223"
---

# 223. A deaminase of oomycetes and diatoms may contain a relative of the prokaryotic CRISPR sensor CARF

## Teaser

A piece of the CRISPR immune system could live on in organisms without CRISPR.

## Significance if true

When a type III CRISPR system detects a phage, it makes a nucleotide signal that activates enzymes by binding a sensor domain, often CARF. This domain is regarded as specific to bacteria and archaea. If the conjecture is correct, a candidate CARF fused to a deaminase would extend this range to oomycetes, diatoms, and some other eukaryotes. As in prokaryotes, the domain could bind a nucleotide and regulate its partner enzyme. A component of CRISPR immunity would persist even in organisms without CRISPR.

## Summary

Several protein domains have passed from prokaryotic immune systems into eukaryotes [1][2], but the CRISPR-associated Rossmann fold (CARF) is not thought to be among them. Extensive searches of eukaryotic sequences did not detect it [3], and later work yielded only isolated candidates [4][5]. Predicted structures now point to a further candidate, the N-terminal domain of a known family of cytidine-type deaminases [6] (Fig. 1a). This candidate was described in 2011 as an uncharacterized Rossmann-fold domain in the family’s chlorophyte and stramenopile members [7]. All 45 AlphaFold models of this domain best matched a solved CARF structure, whereas none of 47 controls with similar folds did (Fig. 1b). Pooled sequences of the domain supported this resemblance indirectly, by matching one CARF-like family. Unlike the previous candidates, the domain is not an isolated case but occurs in most of the oomycete and diatom genome assemblies examined. Although neither group has detectable native CRISPR genes, both may have kept a descendant of CARF as a ligand-gated switch for the deaminase (Fig. 1a, c).

![A prokaryotic CARF sensor that binds a CRISPR signal and switches on an enzyme is joined by a dashed arrow of possible descent to a CARF-like domain fused to a deaminase in oomycetes and diatoms, above bars showing that 45 of 45 models of the domain best match CARF, against 0 of 47 controls and 44 of 173 closer controls, and that the gene occurs in 188 of 191 oomycete and 76 of 85 diatom assemblies while CRISPR genes occur in 5 of 320, with one predicted structure superposed on a solved one.](figures/figure.svg)

**Fig. 1.** A domain fused to oomycete and diatom deaminases may descend from the prokaryotic sensor CARF (CRISPR-associated Rossmann fold), although convergence remains possible. (a) CARF in bacteria and archaea typically binds a phage-triggered CRISPR nucleotide signal and activates an enzyme, whereas the CARF-like domain has a similar predicted fold and may bind a different ligand and regulate its deaminase, encoded by the same gene. Solid elements have been observed, and dashed elements are proposed, predicted, or not found. (b) In Foldseek searches, a solved CARF structure is the best match for all 45 AlphaFold models of the domain and for none of 47 controls (other Rossmann-like domains). Among AlphaFold DB models, a CARF ranks first for 44 of 173 closer controls (the non-CARF models most resembling the domain or known CARFs). In one example, the core of AlphaFold DB model A0A3R6WR11 (orange) is superposed on a solved structure (gray, PDB 9C68 chain A), with a TM-score (structural similarity) of 0.60 normalized by the core’s 190-residue length. (c) Most oomycete (188/191) and diatom (76/85) genome assemblies examined encode the CARF-like domain (orange). Only 5 of 320 assemblies searched contain detectable CRISPR-associated genes, which could come from bacterial contamination.

## Outcome

_None._

## Evidence

### E1. AlphaFold models of the deaminase’s N-terminal domain best match CARF in searches of solved structures.

When 45 models of the domain were compared with solved structures using the search program Foldseek, the best match for every model was a CARF (Fig. 2a, b). Such matches might merely reflect the Rossmann-like core that CARF shares with many other proteins, but a CARF was not the best match for any of 47 controls from other Rossmann-like families. This contrast recurred in a separate set, in which 20 of 24 models but none of 25 controls best matched a CARF (Fig. 2b). The resemblance included CARF’s six-stranded β-sheet, which was present in all five full-length models examined, even in the two that were predicted without a solved CARF as a template. However, the two signature motifs of CARF were largely absent, and the modeled ligand pocket differed from that of most CARFs. In particular, the pocket lacked the residues that recognize adenine in cyclic oligoadenylate, a signal of type III CRISPR systems [8]. The domain therefore resembles CARF in its predicted fold but is unlikely to bind the same signal.

![A superposition shows that one example of the predicted domain core resembles a solved CARF domain. Paired columns show that a CARF is the best match for 45 of 45 and 20 of 24 models of the N-terminal domain, against 0 of 47 and 0 of 25 Rossmann-like controls.](figures/ev-structure-chart.svg)

**Fig. 2.** AlphaFold models of the deaminase’s N-terminal domain best match the CRISPR-associated Rossmann fold (CARF). (a) One example, an *Aphanomyces astaci* domain core (orange, AlphaFold DB A0A3R6WR11, residues 1–15 and 147–321, mean pLDDT 92), is superposed on a solved CARF (gray, PDB 9C68 chain A). Unaligned parts are pale. With 140 residues aligned, the TM-score is 0.60 by the model’s 190 residues and 0.69 by the reference’s 161. Non-CARF Rossmann-like folds score 0.48–0.57 against such a model (CARFs 0.54–0.63). (b) Foldseek searches of solved structures ranked CARF first for 45 of 45 and 20 of 24 models in two sets, but for none of the Rossmann-like controls, which come from other families with similar folds. A wider search (not shown) ranked CARF first for 44 of the 173 non-CARF models most resembling the domain or known CARFs. All five full-length models examined share CARF’s β-sheet, but their pocket lacks the residues that recognize adenine in CARF’s ligand, cyclic oligoadenylate.

**Limitations.** The predicted resemblance to CARF could reflect convergence rather than descent. A wider search also ranked CARF first for about a quarter of the non-CARF models that most resembled the domain or known CARFs.

- **Data:** AlphaFold DB models (D3); Protein Data Bank (D4); Pfam families (D5)
- **Inputs:** Two sets of AlphaFold DB models of the deaminase family (PF14421; 45 and 24 models), each with its controls. Full-length models from *Aphanomyces astaci* (A0A3R6WR11), *Albugo* (F0WBH1), *Nannochloropsis* (W7U454), *Hondaea* (A0A2R5GYM4), and *Skeletonema* (A0A7S2PTG1). Solved structures from Foldseek’s PDB100 for the first set and another library of PDB chains for the second. For the wider search, 66.7 million representative AlphaFold DB models.
- **Method:** The deaminase family was chosen from 493 candidate protein chains. Each model or control was searched against the solved structures with Foldseek, and matches to its own family were excluded. TM-scores were obtained with TM-align by superposing the core of the *Aphanomyces* domain on 11 CARF crystal structures and nine other Rossmann-like structures. The domain was not found assigned to CARF in deaminase classifications [6][7] or surveys of immune domains [1][8], but an earlier assignment in one related review [2], whose full text was not examined, is not excluded.
- **Outputs:** Ranked matches for each model or control, a TM-score for each pair of structures, and the pocket residues of each model.

### E2. Sequence profiles from six eukaryotic groups, including diatoms but not oomycetes, link the domain to CARF indirectly, through one CARF-like family.

Because similar folds can arise independently, sequences of the N-terminal domain were also compared with known protein families, and these comparisons revealed two indirect links to CARF. The first runs through the CARF-like family DUF20172, which is not labeled as CARF in Pfam but forms part of the CRISPR RNase Csm6 and strongly matches six known CARF families. A profile built from a deep alignment of DUF20172 was the best match for a pool of 287 putatively eukaryotic sequences of the domain. The profile-comparison program HHsearch gave this match a probability of 94.8%, compared with at most 40.4% for 26 control families (Fig. 3b). DUF20172 again ranked first for six of seven eukaryotic groups analyzed separately (Fig. 3a). The second link runs through homologs of the domain that were found in metagenomes and classified as bacterial. Their profile matched the CARF of Csm6 with a probability of 87.3–90.1%, compared with at most 6.1% for 211 control families. The same profile also matched the CARF of RtcR, a protein that acts outside CRISPR. Sequence similarity thus connects the domain to CARF, but only through DUF20172 or the bacterial homologs.

![Arrows from the N-terminal domains of diatoms and five other eukaryotic groups converge on DUF20172, which strongly matches six CARF families, while oomycetes favor 2H phosphoesterases, and bars show a match probability of 94.8% for pooled sequences against DUF20172, at most 40.4% against 26 control families and at most 17.3% against CARF directly.](figures/ev-profiles-chart.svg)

**Fig. 3.** Sequence profiles link the deaminase’s N-terminal domain to the CRISPR-associated Rossmann fold (CARF) indirectly, through the CARF-like family DUF20172, although this link weakened with other profiles. (a) Sequences from six of seven eukaryotic groups best match DUF20172, which strongly matches six CARF families, whereas oomycete sequences favor 2H phosphoesterases, which have a different fold. (b) HHsearch match probabilities for 287 pooled, putatively eukaryotic sequences are 94.8% against DUF20172 and at most 40.4% against 26 control families. Compared directly with CARF families, a profile of 52 of these sequences reaches at most 17.3%.

**Limitations.** Convergence remains possible, because the eukaryotic sequences did not directly match any known CARF family. Oomycete sequences favored proteins with a different fold, the 2H phosphoesterases, over the CARF-like family DUF20172.

- **Data:** Pfam families (D5); UniProt carrier proteins (D2); Protein Data Bank (D4)
- **Inputs:** 287 pooled N-terminal domains, a separate eukaryotic set, and 124 bacterial homologs from metagenomes. Domains from seven named groups (oomycetes, diatoms, other stramenopiles, Rhizaria, haptophytes, chlorophyte algae, and dinoflagellates). Deep-alignment and Pfam seed profiles of CARF families and DUF20172 (PF45653), with sets of 26 and 211 families as controls. Pfam 38.2 and 39.0, TrEMBL 2026_01, and PDB70.
- **Method:** Sequences were assigned to the eukaryotic pool or the bacterial set by profile fit. The eukaryotic pool, the seven groups, and the 26 control families were aligned with MAFFT, and the bacterial set with FAMSA 2.4.1, and HH-suite 3.3.0 was used to build and compare profiles. DUF20172 emerged from an exploratory comparison and was retested on new sequences. Each of the seven groups was searched against 53,308 profiles, and the better of its matches to two DUF20172 profiles was taken. To test descent, the domain was aligned to *Enterococcus italicus* Csm6 by sequence (hhalign) and by structure (TM-align), and the positions at which the two alignments agreed were counted. This test, its 70% threshold, and three thresholds for the link between the bacterial homologs and Csm6 were specified in advance.
- **Outputs:** An HHsearch probability for each pair of profiles in each library, and the fraction of positions at which the sequence and structural alignments agreed.

### E3. Genome assemblies place the domain in most of the oomycetes and diatoms examined, although neither group has detectable CRISPR genes of its own.

Genome searches found a gene encoding both the N-terminal domain and the deaminase in at least six eukaryotic lineages, but mostly in stramenopiles. Within this lineage, the gene was present in 188 of 191 oomycete assemblies and 76 of 85 diatom assemblies (Fig. 4a). By contrast, CRISPR-associated (Cas) genes appeared in only 5 of the 320 assemblies searched for them, and all five were rich in bacterial contigs that could have supplied these genes. Because bacterial contamination could also supply a CARF-like sequence, the origin of the domain–deaminase gene was tested in three ways. First, all 264 oomycete and diatom copies had their nearest homolog in the same group as the sequenced organism, rather than in bacteria (Fig. 4b). Second, 257 of these copies lay on contigs that matched the organism in G+C content. Third, in a separate genome census, 169 of 172 oomycete copies were flanked by genes that best matched oomycete genes (Fig. 4b). Together, these tests indicate that the gene is native to oomycetes and diatoms.

![Columns show the domain–deaminase gene in 188 of 191 oomycete and 76 of 85 diatom assemblies but Cas genes in only 5 of 320, all five rich in bacterial contigs, and bars show that all or nearly all gene copies pass the nearest-homolog, flanking-gene and G+C tests of native origin, whereas 26% of bacterial controls pass the G+C test.](figures/ev-genomes-chart.svg)

**Fig. 4.** The domain–deaminase gene, which encodes a Rossmann-fold domain fused to a deaminase, appears native to oomycetes and diatoms. (a) The gene occurs in 188 of 191 oomycete and 76 of 85 diatom assemblies, whereas CRISPR-associated genes occur in 5 of 320 assemblies. (b) All 264 copies have their nearest homolog in the organism’s own group, 169 of 172 oomycete copies from a separate census are flanked by oomycete genes, and 257 of 264 copies lie on contigs matching the organism’s G+C content. A larger run of the G+C test wrongly accepted 26% of bacterial sequences added as controls.

**Limitations.** Some gene copies could be contaminants, because two of three tests could miss bacterial DNA. Whether these apparently CRISPR-lacking organisms make an immune signal for the domain to sense is unknown; searches for signal synthases conflicted.

- **Data:** GenBank genome records (D1); UniProt carrier proteins (D2)
- **Inputs:** 191 oomycete and 85 diatom assemblies, 320 assemblies searched for Cas genes, and a census set of 1,893 protist, algal and early-diverging fungal genomes. *Micromonas* chromosome NC_013050.1, UniProt 2026_04 and further GenBank assemblies (September 2025 to December 2026).
- **Method:** Assemblies were searched with a profile of the gene, alongside positive control genes and a reversed profile as the negative control. The census searched genomes in six reading frames and assigned the gene to a species if the match lay at a native locus, had a best segment of 60 bits or more and covered at least 250 of 433 profile columns. Cas proteins were also sought in UniProt, with 114 Pfam families, and in the further assemblies, with 22 families. Synthases of the Cas10, CD-NTase, cGAS, and OAS types were sought with 17 Pfam families and four additional profiles.
- **Outputs:** Presence of the gene in each assembly, the nearest homolog of each copy, the number of genomes with the gene in each lineage, and matches to Cas proteins and synthases.

### E4. Protein sequences show that the fused deaminase retains its catalytic residues but does not appear to replace the standard dCMP deaminase.

Of 12 proteins examined from the deaminase family, 10 retained the zinc-binding and proton-shuttle residues of the active site, and the other two were fragments (Fig. 5a). The N-terminal domain would therefore have an apparently intact enzyme to regulate. A role for this enzyme in pyrimidine metabolism is suggested by a related *Trypanosoma brucei* protein, which lowers dCTP and raises dTTP when overexpressed [9]. If the fused deaminase had taken over such a role from the standard dCMP deaminase, carriers of the domain–deaminase gene would tend to lack the standard enzyme. Instead, most predicted proteomes from carriers contained dCMP deaminase (47 of 64), compared with fewer than half of matched proteomes from noncarriers (111 of 288; Fig. 5b). The fused deaminase thus usually occurs alongside dCMP deaminase, a pattern that argues against such a replacement.

![Ten of 12 deaminase family proteins retain the zinc-binding and proton-shuttle residues and two are fragments, and dCMP deaminase is present in 73% of proteomes with the fused deaminase against 39% of matched proteomes without it, the opposite of the direction expected if it had been replaced.](figures/ev-deaminases-chart.svg)

**Fig. 5.** The deaminase fused to the N-terminal domain retains its catalytic residues but does not appear to replace standard dCMP deaminase. (a) Of 12 deaminase family proteins, 10 retain the zinc-binding and proton-shuttle residues (x, any residue), and 2 are fragments. (b) Standard dCMP deaminase occurs in 47 of 64 predicted proteomes with the fused deaminase (73%), compared with 111 of 288 matched control proteomes, which lack the fused deaminase (39%). The solid arrow marks this difference, whereas the dashed arrow shows only the direction expected if the fused deaminase had replaced dCMP deaminase.

**Limitations.** The fused deaminase need not act in pyrimidine metabolism, because its natural substrate is unknown. Searches of proteomes and genomes left open whether it replaces a different standard enzyme, classical cytidine deaminase.

- **Data:** EukProt protein sets (D6); GenBank genome records (D1)
- **Inputs:** Twelve proteins of the deaminase family, 64 EukProt proteomes with the gene and 288 matched proteomes without it. Genome assemblies of oomycetes (188) and diatoms (sets of 85 and 84).
- **Method:** The 12 proteins were checked for the catalytic motifs [HC]xE and PCGxC. Homologs of dCMP deaminase and cytidine deaminase were sought in the proteomes and assemblies. The comparison of proteomes with and without the gene was specified in advance.
- **Outputs:** Catalytic motifs in each protein, and whether each proteome or assembly contains dCMP deaminase and cytidine deaminase.

## Validation

_None._

## Follow-ups

*If a domain fused to oomycete and diatom deaminases descends from the CRISPR-associated sensor CARF…*

### Q1. Does the domain sense broken tRNAs instead of the CRISPR signal?

A role in detecting damaged RNA could explain why organisms without CRISPR keep this sensor. The domain is unlikely to bind the CRISPR signal, and its bacterial homologs also resemble the non-CRISPR CARF of RtcR, a regulator of RNA repair. The CARF of *Salmonella* RtcR binds 5′ tRNA fragments ending in cyclic phosphate [10], and the oomycete *Phytophthora infestans* accumulates certain tRNA fragments [11] while infecting potato. Deaminase activation by such fragments might reveal a pathway that couples RNA damage to nucleotide metabolism.

### Q2. Does the deaminase protect diatoms from DNA and RNA viruses by depleting dCTP and CTP?

Many viruses need their host’s nucleotides, so one enzyme that drains them could provide broad immunity. Some bacteria resist phages by deaminating dCTP [12], a DNA precursor, and in vitro the human dCTP deaminase CDADC1 also acts on CTP [13], an RNA precursor. If activated during infection, the fused cytidine-type deaminase might drain both dCTP and CTP, starving DNA and RNA viruses like those that can kill the diatom *Chaetoceros tenuissimus* [14]. Such protection could reveal a phytoplankton defense that CARF keeps idle in healthy cells.

## Data sources

### D1. GenBank genome records

Protist and algal genome assemblies and a bacterial homolog searched for the gene and Cas genes

- [NC_013050.1](https://www.ncbi.nlm.nih.gov/nuccore/NC_013050.1)
- [TVR00901.1](https://www.ncbi.nlm.nih.gov/protein/TVR00901.1)

### D2. UniProt carrier proteins

Deaminase family members of *Aphanomyces*, *Albugo*, *Phaeodactylum*, *Micromonas*, and others

- [A0A3R6WR11](https://www.uniprot.org/uniprotkb/A0A3R6WR11)
- [F0WBH1](https://www.uniprot.org/uniprotkb/F0WBH1)
- [W7U454](https://www.uniprot.org/uniprotkb/W7U454)
- [A0A2R5GYM4](https://www.uniprot.org/uniprotkb/A0A2R5GYM4)
- [A0A7S2PTG1](https://www.uniprot.org/uniprotkb/A0A7S2PTG1)
- [A0A7S2ES86](https://www.uniprot.org/uniprotkb/A0A7S2ES86)
- [B7GB54](https://www.uniprot.org/uniprotkb/B7GB54)
- [D0N437](https://www.uniprot.org/uniprotkb/D0N437)
- [C1EFE8](https://www.uniprot.org/uniprotkb/C1EFE8)
- [C1N795](https://www.uniprot.org/uniprotkb/C1N795)

### D3. AlphaFold DB models

Predicted structures of carrier proteins used in fold comparisons

- [A0A3R6WR11](https://www.uniprot.org/uniprotkb/A0A3R6WR11)
- [F0WBH1](https://www.uniprot.org/uniprotkb/F0WBH1)

### D4. Protein Data Bank

Solved CARF and look-alike structures used as references

- [7PQA](https://www.rcsb.org/structure/7PQA)
- [6TUG](https://www.rcsb.org/structure/6TUG)
- [9C68](https://www.rcsb.org/structure/9C68)
- [6XL1](https://www.rcsb.org/structure/6XL1)
- [6O6V](https://www.rcsb.org/structure/6O6V)
- [7BDV](https://www.rcsb.org/structure/7BDV)
- [6W11](https://www.rcsb.org/structure/6W11)
- [6R7B](https://www.rcsb.org/structure/6R7B)
- [5L95](https://www.rcsb.org/structure/5L95)

### D5. Pfam families

The deaminase family and the CARF-like family DUF20172

- [PF14421](https://www.ebi.ac.uk/interpro/entry/pfam/PF14421/)
- [PF45653](https://www.ebi.ac.uk/interpro/entry/pfam/PF45653/)

### D6. EukProt protein sets

Eukaryotic protein sets searched for dCMP and cytidine deaminases

## References

1. Burroughs & Aravind 2020, Journal of Bacteriology. “Identification of Uncharacterized Components of Prokaryotic Immune Systems and Their Diverse Eukaryotic Reformulations.” Identified uncharacterized prokaryotic immune mechanisms using nucleotide and NAD+-derived signals, and traced animal immunity components to prokaryotic progenitors. [Link](https://doi.org/10.1128/jb.00365-20)
2. Aravind et al. 2024, Annual Review of Genetics. “The Prokaryotic Roots of Eukaryotic Immune Systems.” Reviewed how prokaryotic immune domains, including second-messenger, NAD+-degrading, STAND and GTPase NTPase, and cell-death domains, were laterally transferred into eukaryotic innate immunity. [Link](https://doi.org/10.1146/annurev-genet-111523-102448)
3. Makarova et al. 2014, Frontiers in Genetics. “CARF and WYL domains: ligand-binding regulators of prokaryotic defense systems.” Defined the CARF domain as a CRISPR-associated Rossmann-fold ligand-binding domain in prokaryotes and detected no CARF or WYL domains in eukaryotes despite extensive searches. [Link](https://doi.org/10.3389/fgene.2014.00102)
4. Clouthier et al. 2025, Viruses. “Genomic and Epidemiological Investigations Reveal Chromosomal Integration of the Acipenserid Herpesvirus 3 Genome in Lake Sturgeon *Acipenser fulvescens*.” In *Acipenser fulvescens* genomic contigs flanking integrated AciHV-3, an IS630-Tc1-Mariner transposon encoded a transposase carrying a Csa3-type CARF domain. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12031113/)
5. Vaysset et al. 2026, bioRxiv. “Homology to bacterial immunity enables systematic discovery of eukaryotic immune genes.” Scored protein domain families for association with bacterial immunity and counted their eukaryotic hits (Table S1). [Link](https://doi.org/10.64898/2026.12.01.770533)
6. Huang et al. 2023, Cell. “Discovery of deaminase functions by structure-based protein clustering.” Structure-based clustering of AlphaFold2-predicted deaminases revealed a DddA-like clade in which most members were not double-stranded DNA cytidine deaminases. [Link](https://doi.org/10.1016/j.cell.2023.05.041)
7. Iyer et al. 2011, Nucleic Acids Research. “Evolution of the deaminase fold and multiple origins of eukaryotic editing and mutagenic nucleic acid deaminases from bacterial toxin systems.” Classified the deaminase-like fold, identified many new nucleic acid deaminase clades mostly acting as bacterial toxin domains, and traced eukaryotic editing and mutagenic deaminases to them. [Link](https://doi.org/10.1093/nar/gkr691)
8. Makarova et al. 2020, Nucleic Acids Research. “Evolutionary and functional classification of the CARF domain superfamily, key sensors in prokaryotic antivirus defense.” A census of bacterial and archaeal CARF and SAVED domains defined 10 major CARF families, most built into type III CRISPR-Cas signaling, with sensor-only and ring-nuclease variants. [Link](https://doi.org/10.1093/nar/gkaa635)
9. Moro-Bulnes et al. 2025, Scientific Reports. “A cytidine deaminase-like protein modulates pyrimidine nucleotide homeostasis in *Trypanosoma brucei*.” Altering levels of *T. brucei* CDA-like, a protein with conserved deaminase and CCCH zinc-finger motifs, perturbed pyrimidine rNTP/dNTP pools, and overexpression caused DNA damage. [Link](https://doi.org/10.1038/s41598-025-00942-2)
10. Hughes et al. 2020, Cell Reports. “An RNA Repair Operon Regulated by Damaged tRNAs.” In *Salmonella*, tRNA fragments activated an RNA repair operon, and the divergent CARF of its regulator RtcR bound 5′ fragments ending in cyclic phosphate. [Link](https://doi.org/10.1016/j.celrep.2020.108527)
11. Åsman et al. 2014, BMC Microbiology. “Fragmentation of tRNA in Phytophthora infestans asexual life cycle stages and during host plant infection.” *Phytophthora infestans* contained abundant tRNA halves, and some tRNA fragments reached higher levels during infection of potato. [Link](https://doi.org/10.1186/s12866-014-0308-1)
12. Tal et al. 2022, Nature Microbiology. “Bacteria deplete deoxynucleotides to defend against bacteriophage infection.” Defensive bacterial deaminases converted dCTP into deoxyuracil nucleotides in response to phage infection, apparently starving the phage of a DNA building block. [Link](https://doi.org/10.1038/s41564-022-01158-0)
13. Slyvka et al. 2025, Proceedings of the National Academy of Sciences. “Activity and structure of human (d)CTP deaminase CDADC1.” Human CDADC1 deaminated both dCTP and CTP in vitro, with a roughly twofold preference for dCTP. [Link](https://doi.org/10.1073/pnas.2424245122)
14. Hongo and Tomaru 2025, Virus Research. “Transcriptomic insights into host transcriptional manipulation by ssDNA and ssRNA viruses in the marine planktonic diatom Chaetoceros tenuissimus.” The diatom *Chaetoceros tenuissimus* showed virus-specific transcriptional responses after inoculation with either a single-stranded DNA virus or a single-stranded RNA virus, both capable of killing it in vitro. [Link](https://doi.org/10.1016/j.virusres.2025.199605)

## Related conjectures

- [155. The nuclear genomes of dinoflagellates may encode a native family of prokaryotic-type Argonautes](../../02-gene-editors/155-an-extra-argonaute-in-dinoflagellates/conjecture.md)
- [318. A marine alga may naturally fuse a DNA deaminase and uracil-DNA glycosylase to zinc fingers](../../02-gene-editors/318-algal-gene-resembling-a-base-editor/conjecture.md)
- [279. The immunity-related GTPases of animals may descend from a protein family found in diverse bacteria](../../07-cellular-complexity/279-origin-of-immunity-related-gtpases/conjecture.md)
- [153. Hypermutation of untranscribed DNA may have depleted TA dinucleotides across two-fifths of a diatom genome](../../05-genome-rearrangement/153-ta-loss-in-a-diatom-genome/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). A deaminase of oomycetes and diatoms may contain a relative of the prokaryotic CRISPR sensor CARF (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/223

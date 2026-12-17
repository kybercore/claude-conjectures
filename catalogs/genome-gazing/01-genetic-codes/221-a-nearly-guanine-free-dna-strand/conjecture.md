---
id: 221
title: "Bacterial mobile elements with one nearly guanine-free strand may acquire a modified guanine from phages"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "genetic-codes"
topics: ["Bacteria", "Phages", "DNA modification", "Chromosome biology", "Mobile elements", "Marine", "Phages and archaeal viruses", "Mobile genetic elements", "Modified bases", "Plasmids", "Molecular evolution", "Marine microbiology", "Modified DNA bases", "Phage satellites", "Reduced amino acid alphabets", "Mobile DNA rings, likely of flavobacteria, and large phages", "Microbes", "Genes and RNA", "Proteins", "Evolution", "Genomes", "DNA reads", "Protein databases", "Structures"]
related: [90, 28, 255, 27]
version: 1
released_at: "2026-12-17T16:21:08Z"
source: "https://conjectures.claude.com/genome-gazing/221"
---

# 221. Bacterial mobile elements with one nearly guanine-free strand may acquire a modified guanine from phages

## Teaser

In the most extreme elements, a polymerase-like gene entirely lacks cytosine, guanine’s pairing partner, and so encodes only 15 of the 20 amino acids.

## Significance if true

Some phages protect their DNA from bacterial restriction enzymes by replacing guanine with a modified base. If the conjecture is correct, certain circular mobile elements in the infected cell would acquire this base too, at a cost to their replication or repair. They would limit this cost by keeping one strand almost free of guanine, even though this restricts the amino acids that some of their genes can encode. The chemical defense of one genome could thus reshape the sequence of another.

## Summary

Enzymes that modify phage DNA can also act on plasmids [1] and perhaps on satellites [2], two kinds of mobile element that phages can package [3][4]. Public metagenomes now reveal a mostly aquatic family of circular elements (rings) that are likely hosted by flavobacteria and have almost no guanine (G) on one strand, largely regardless of the direction of transcription (Fig. 1a). The other strand is correspondingly poor in cytosine, and at the extreme a polymerase-like gene has none and so encodes only 15 kinds of amino acid. In a less extreme ring from Arctic brine, nanopore sequencing read only 44% of guanines correctly, compared with 94–95% of other bases, suggesting that G is modified. G was also misread in large phages from this brine and in many free rings, but rarely in rings integrated into chromosomes (Fig. 1b, c). The rings may thus acquire a large phage’s modified G and keep one strand nearly G-free to ease replication or repair rather than transcription (Fig. 1a).

![A large phage’s proposed modified G would land on both strands of an ordinary DNA circle but mostly on one strand of a ring, whose nearly G-free strand may ease replication or repair, above bars showing that G is often misread in a ring and in large phages, and in end-joining reads rather than integrated rings.](figures/figure.svg)

**Fig. 1.** Circular mobile elements (rings), likely hosted by flavobacteria, may acquire an unidentified modified guanine (G) from large phages. (a) A nearly G-free strand (0.5–5.0% G) would carry little modified G, which may ease replication or repair relative to ordinary elements, if these were modified on both strands. Solid outlines mark observations, dashed outlines mark proposals, and G positions are illustrative. (b) Nanopore sequencing often misreads modified bases. In one Arctic brine ring, it misread 56% of guanines, compared with 5–6% of other bases (control). It also misread 62% of guanines in large phages from this brine, compared with 13% in other viruses (control, excluding one read with 65% of guanines misread). (c) Among estuary rings and their relatives, G was misread (generally at least 35% of guanines wrong) in 54 of 108 nanopore reads that join the ring ends (free rings among them), compared with 9 of 182 other reads that continue into flanking DNA (integrated rings, control).

## Outcome

_None._

## Evidence

### E1. Sequences in a virus database reveal a family of mobile DNA rings, likely hosted by flavobacteria, with almost no guanine (G) on the template strand.

A search of IMG/VR for sequences containing less than 5% of one base recovered a mostly aquatic family of 52 species-level groups. Thirteen of its sequences assembled as closed rings of 6–10 kb, whereas other copies were integrated in 30 genomes, nearly all from Flavobacteriales. Hi-C likewise linked rings to a flavobacterium, *Formosa*. As in some mitochondria [5][6], nearly all ring genes lie on a coding strand poor in cytosine (C), and the complementary template strand contains only 0.5–5.0% G (Fig. 2a). Substitutions were similarly biased, with the coding strand gaining C only about a quarter as often as the template (a ratio of 0.23 across 42 groups, compared with 1.27 in relatives of ordinary composition; Fig. 2b). However, rings did not lose C faster than their relatives, which argues against cytosine deamination as the cause. Another possible cause is transcription, which a G-poor template could aid because some modified forms of G hinder RNA polymerase (mainly at the promoter) [7]. The compositional bias would then switch strands at oppositely oriented genes, one of which occurs in 44 of 52 representative rings. When these genes were pooled, the bias instead continued across them, making transcription a less likely cause than replication or strand cleavage and repair. Finally, the rings were associated with the large phages proposed to supply a modified G. Close relatives of these phages occurred in 54 of 145 ring-containing samples, compared with 22.9 expected, a greater excess than for distantly related phages.

![Under a DNA ring enlarged from a flavobacterium, with one coding-strand C paired to a template G, a bar shows that guanine is only 0.5–5.0% of the template strand, and two columns show a coding-to-template ratio for gain of C of 0.23 in rings, whose template thus gains less G, against 1.27 in ordinary relatives.](figures/ev-strand-chart.svg)

**Fig. 2.** Mobile DNA rings, likely hosted by flavobacteria, have almost no guanine (G) on the template strand. (a) Template G pairs with cytosine (C) on the coding strand. Across 52 species-level groups, G makes up 0.5–5.0% of template bases, with the maximum plotted. (b) A substitution to C on the coding strand places G on the template. The coding-to-template ratio of substitutions to C is 0.23 in rings (42 groups), compared with 1.27 in ordinary relatives (related control elements of ordinary base composition). A ratio of 1 indicates no strand bias.

**Limitations.** A strand-specific mutation bias is the default explanation for the G-poor strand. The rings were not found to share a cell or a sequence with the large phages proposed to supply a modified G.

- **Data:** IMG/VR v4.1 (D1); GTDB and NCBI genomes; CRISPR spacer collections
- **Inputs:** The search covered 15.6 million IMG/VR v4.1 records of at least 1,500 nucleotides. Substitutions were counted in sequence trios of four groups and in ring-matching contigs from Logan assemblies of 1,473 SRA runs. Hosts were sought in GTDB and NCBI genomes (30 with rings and 4,701 of other taxa), 1.8 million CRISPR spacers, and one Hi-C run (SRR13002036). Further inputs were the 145 ring-containing samples and three runs from a survey of marine satellites [3] (SRR20299298, SRR20299299, SRR20299301).
- **Method:** Custom programs computed the base composition of each strand. The family, which encodes two serine recombinases, was drawn from the 640 records with one base below a chosen cutoff of 5%, and its relatives were collected with HMMER. Sequences with joined ends were counted as closed rings. In four groups, the direction of each substitution was inferred from trios of sequences. Across 42 groups, substitutions were counted at silent third positions and intergenic sites of contigs with at least 97% identity to a group representative, and the ratio shown uses differences fixed between sister groups. The expectation for oppositely oriented genes was specified in advance. Hi-C mates were mapped by exact 27-mer matches. Phages were counted as close relatives at an exploratory cutoff of 66% terminase identity. The association of phages with rings was assessed from co-occurrence (Mantel-Haenszel odds ratio) and from sequencing depth across sample series (rank correlation).
- **Outputs:** Strand composition of each group, ratios for gain and loss of C, genomes with an integrated copy, Hi-C link counts, and observed and expected co-occurrence of rings and phages.

### E2. Metagenome assemblies show that some copies of the rings’ polymerase-like gene have lost cytosine (C) entirely, yet are under purifying selection in the three lineages measured.

A search of public assemblies for the ring family’s polymerase-like gene recovered 131 C-free loci (81 distinct genes) in five lineages, and protein trees indicate at least two independent losses of C. Because every codon for Ala, Pro, Thr, His, and Gln contains C, the encoded proteins use only 15 kinds of amino acid across their 515–561 residues (Fig. 3b). Among proteins of at least 400 residues, the same reduced amino acid alphabet was not found in six viromes or, apart from low-complexity sequences, in UniRef90. Despite this unusual composition, the ring proteins still resemble polymerases. They belong to the TV-Pol family of predicted primase-polymerases [8], and ESMFold2 modeled one of them with an A-family polymerase fold (Fig. 3a) (mean confidence, pLDDT, of 80.7, compared with 33.9 for a shuffled sequence). This fold also occurs in known and putative primases of other mobile elements [9][10]. Moreover, within the three lineages measured, the C-free genes had a ratio of nonsynonymous to synonymous variation (pN/pS) of only 0.11–0.26, compared with a median of 1.26 when read out of frame (Fig. 3c). These low ratios indicate that selection maintains the proteins.

![A predicted polymerase-like protein structure partly superposes on Taq DNA polymerase I, with a TM-score of 0.56. A polymerase-like gene with A, G and T but no C encodes 15 kinds of amino acid and no Ala, Pro, Thr, His or Gln, and bars show pN/pS of 0.26, 0.11 and 0.15 for C-free genes of three lineages, far below the no-selection value of 1 and the 1.26 of the same genes read out of frame.](figures/ev-genes-chart.svg)

**Fig. 3.** Cytosine-free (C-free) polymerase-like genes of circular mobile elements show purifying selection in the three lineages measured. (a) One example protein’s ESMFold2 model (orange, IMG/VR sequence, residues 160–528, mean pLDDT 83) is superposed on Taq DNA polymerase I (gray, PDB 3KTQ, residues 424–831). With 293 residues aligned, TM-scores are 0.56 over the reference’s 408 residues and 0.61 over the model’s 369. Parts without an aligned partner within 5 Å are pale. Dots mark Taq’s two catalytic aspartates and their model counterparts. The fold does not distinguish DNA from RNA polymerases. (b) These genes encode only 15 kinds of amino acid because every codon for the other five contains C. (c) The ratio of nonsynonymous to synonymous variation (pN/pS), pooled over up to eight genes per lineage, is 0.26, 0.11, and 0.15 in lineages 1, 2, and 3, respectively, well below the value of 1 expected without selection. The control, 30 pairs of the same genes read out of frame, has a median pN/pS of 1.26.

**Limitations.** The reduced amino acid alphabet could be a by-product of strand-wide cytosine loss rather than a target of selection. Neither protein activity nor transcription has been shown, and matching metatranscriptome reads could come from single-stranded DNA.

- **Data:** IMG/VR v4.1 (D1); Metagenome assemblies (ENA, MGnify); UniRef90
- **Inputs:** The 52 group representatives from IMG/VR v4.1 included three linear records with C-free genes (3300017746_005907, 3300025276_005333, 3300039180_001724). Twelve query proteins retrieved 1,338 distinct matches from ENA, MGnify, SPIRE, NCBI, Logan, and JGI assemblies. The baselines were six Station ALOHA virome assemblies (PRJNA855972) and UniRef90 (October 2026). Reads deposited as RNA came from the North Sea (PRJEB52999, ERR9769234–ERR9769263), the North Pacific (PRJNA816919), and Hong Kong (PRJNA1198199).
- **Method:** In a nonexhaustive search, proteins that scored 200 bits or more against HMMER profiles of the family were grouped into lineages by single-linkage clustering at 80% identity (DIAMOND). A gene was examined for C only if its protein lacked all five amino acids that require this base, and loci were counted across projects that share reads. Protein trees were inferred with FastTree (LG model). To estimate pN/pS, a custom program pooled changes among A, G, and T in MAFFT codon alignments of up to eight genes per lineage. Intervals came from codon bootstraps, and the upper bound of 0.5 was specified in advance. Low-complexity sequences were recognized by their entropy and 3-mer diversity. One 528-residue protein was modeled with ESMFold2, and the models were searched against PDB and BFVD with Foldseek. Metatranscriptome read pairs that matched genes with few or no cytosines were scored for gene coverage and strand.
- **Outputs:** Numbers of C-free loci and distinct genes in each lineage, their placement on the trees, in-frame and out-of-frame pN/pS, counts of C-requiring residues, and confidence of the structure models.

### E3. Raw sequencing reads from one of these polymerase-like genes likewise contain almost no C, which argues against an artifact of assembly.

If the gene were C-free only in assemblies, the underlying reads would contain C (Fig. 4a). However, in 121 reads from sorted cells, drawn about equally from the two strands, C made up only 0.10% of the bases in the gene, far below the overall mismatch rate of about 2% (Fig. 4b). Reads of the gene from three other studies gave similar values, whereas C content was normal elsewhere in those runs. In addition, a single PacBio molecule contained an entire C-free reading frame of 527 codons. Even when PacBio molecules were collected by flanking sequence rather than by the gene itself, 14 of 41 from one lineage and its nearest neighboring lineage had a C-free gene (6 of 15 distinct genes), compared with 0 of 617 from other relatives. The sequencers themselves could have miscalled C, but ring sequences occur in runs from 12 Illumina and 2 PacBio instrument models. Moreover, miscalling C as G would give the coding strand 28.4% G between genes, whereas the most C-poor rings had a median of 17.5%. Miscalling would also break the reading frame, because replacing every C in 13 related genes did not leave any of them open beyond 255 codons. A systematic sequencing error is therefore a poor explanation for the missing C.

![Under a C-free assembled gene, dashed reads with the C that an artifact predicts contrast with the nearly C-free reads seen, and bars show 0.08 to 0.12% C in reads from sorted cells and three other studies, against an overall mismatch rate of about 2%.](figures/ev-reads-chart.svg)

**Fig. 4.** Raw reads of a polymerase-like gene from a ring (circular mobile element) contain almost no cytosine (C), arguing against an assembly artifact. (a) An artifact would leave C in reads (dashed, positions illustrative), whereas observed reads contain almost none. (b) In reads recruited by exact matches to the gene, C makes up 0.10% of bases from sorted cells and 0.12% (39 of 33,854), 0.09% (29 of 30,783), and 0.08% (13 of 16,288) from three other studies. The control is the overall mismatch rate (about 2%), the share of bases in sorted-cell reads that differ from the assembly.

**Limitations.** Recruiting reads by exact matches to the C-free gene could miss C-containing reads. Whether rings with C-free genes actually carry a modified G is untested by these counts and could not be assessed in nanopore reads.

- **Data:** SRA sequencing runs; IMG/VR v4.1 (D1)
- **Inputs:** Reads came from one amplified batch of sorted cells (SRR27602035), one run of another lineage (SRR32407451) and four runs of other studies (ERR4674071, ERR3589588, ERR4918863, ERR11733768), one of which failed its control. PacBio reads came from one Revio run (ERR14749951) and from HiFi runs of the North Sea (PRJEB52999) and California (PRJNA1220791, PRJNA1220805). The tests for systematic error used 237 SRA runs from 82 projects, 13 group representatives with under 2% C, and 13 related genes with 4–15% C.
- **Method:** Exact matches to the C-free gene were used to recruit reads from the sorted cells and the three other studies. PacBio HiFi molecules were instead recruited by a 24-base match in each flank, within 2 kb of the gene and with T and C treated as equivalent. Custom programs tallied C by position and by read direction. Instrument models were recorded for the runs found by a k-mer search with nine rings. The intergenic composition expected if C were miscalled as G was predicted from a *Polaribacter* genome. To simulate miscalling in related genes, every C was replaced with T, G, or A, and the reading frames that stayed open were measured.
- **Outputs:** C content of reads at the gene (by study and strand), single molecules with a C-free reading frame, the instrument used for each run, and intergenic composition of each ring.

### E4. Nanopore reads of unamplified DNA suggest that many free rings and co-occurring large phages carry a modified G, whereas most chromosomal copies of the rings do not.

Nanopore sequencing often misreads modified bases, and in one ring from Arctic brine it read only 44% of guanines correctly (Fig. 1b), compared with 94–95% of other bases. If rings acquire a modified G during phage infection, this base should occur in free rings, whose ends are joined, but not in chromosomal copies. Accordingly, among pooled estuary rings and their relatives, G was misread in half of the end-joining reads (54 of 108), but rarely in other reads that continued into flanking DNA (9 of 182; Fig. 5a). One chromosomal copy with a C-free gene was also read normally, suggesting that the errors do not arise from the sequence itself. In virus particles from the North Pacific, relatives of the rings formed concatemers, as marine satellites do [3], so misreading could be detected as disagreement between repeats. The repeats disagreed mainly at G in 17 of 22 such concatemers, compared with 42 of 11,228 concatemers overall. Finally, large phages from the brine are a candidate source of the modified G, as only 38% of their guanines were read correctly, compared with 87% in 38 reads of other viruses (a 39th, with 65% of its guanines misread, was excluded; Fig. 5b). The large phages also matched the brine ring’s error profile across sequence contexts more closely than ordinary DNA did. A related *Flavobacterium* phage, immuto_2-6A, replaces every G with a 7-deazaguanine [11], and 85 of 104 related phage genomes carry genes for making such bases. These genes were not found in rings, which may therefore obtain a modified G from a helper phage.

![Two column charts, above symbols of a free ring, a chromosomal copy, a large phage and another virus, show that G was misread in half of end-joining reads (free rings among them) against 5% of reads continuing into flanking DNA (chromosomal copies), and that 62% of guanines were misread in large phages against 13% in other viruses.](figures/ev-nanopore-chart.svg)

**Fig. 5.** Nanopore errors suggest that many end-joining reads of rings (circular mobile elements) and large phages carry a modified guanine (G). (a) Among estuary rings and their relatives, G was misread (generally at least 35% of guanines wrong) in 50% of reads that join the ring ends, including free rings, compared with 5% of other reads that continue into flanking DNA, indicating chromosomal copies (control). (b) In Arctic brine, 62% of guanines were misread in large phages, compared with 13% in other viruses (control). This control excludes one read with 65% of its guanines misread.

**Limitations.** Misreading identifies neither the base nor its source, which could be a host enzyme. The brine phages’ relatives were mostly read normally in three studies with misread free rings, arguing against such phages as the source.

- **Data:** Arctic brine nanopore runs (D2); Estuary nanopore runs (D3); Station ALOHA particle runs (D4)
- **Inputs:** Nanopore runs came from Arctic sea-ice brine [12] (PRJNA1227241, ring reference ERR2762146_29423), the San Francisco estuary (PRJNA998863, PRJNA1435553, reference 3300018036_002496) and Station ALOHA particles (PRJNA855972, PRJNA529454). The pooled estuary set included relatives with up to 22% C. Phage sequences, including immuto_2-6A (NC_055915), came from IMG/VR v4.1 and INPHARED. Rings of different C content were compared using 902 reads from 66 runs of unamplified DNA. The separate test of phages with and without 7-deazaguanine pathway genes searched 16 further studies and scored reads in six (PRJEB96019, PRJNA946664, PRJNA1211653, PRJNA751542, PRJNA1347440, PRJNA1256200).
- **Method:** Reads were recruited by exact k-mer matches and aligned with minimap2, and custom programs tallied the base calls. A read was generally counted as misread if at least 35% of its guanines were wrong. The brine ring was found by selecting G-poor reads, but the set of 58 reads and its controls were collected by matches without G. Concatemers were required to have repeats of at least 3 kb. Phage accuracy came from 7,941 brine reads aligned to another strain’s genome record of about 130 kb, and errors at G were compared between rings and phages across sequence contexts. Pathway genes were sought with DIAMOND and Pfam in phage genomes (*queC* with *folE* or *queD*) and, by comparison with cultured phages, in ring reading frames. Rings of different C content were compared by phylogenetically independent contrasts. The threshold for these contrasts, the prediction for free rings, the criterion for rejecting the link to related phages and the separate test in 16 further studies were specified in advance. The split of reads by pathway genes over ten studies was exploratory.
- **Outputs:** Accuracy at each base (by molecule, strand and ring form), counts of reads with misread G, errors at G by sequence context, agreement between concatemer repeats, and pathway genes in each genome.

## Validation

_None._

## Follow-ups

*If mobile DNA rings with one nearly guanine-free strand acquire modified guanine from large phages…*

### Q1. Does the guanine-poor strand let rings colonize bacteria whose defenses attack the phage’s modified guanine?

Mobile DNA that survives defenses fatal to its carrier phage could bring genes into phage-resistant bacteria. Expressed in *Escherichia coli*, the defense enzyme Brig1 excises phage T4’s modified cytosines [13], and any counterpart for modified guanine would damage both phage strands but mainly one ring strand. The less damaged strand might restore the ring, much as *E. coli* rejects a uracil-containing strand [14] of phage M13 but uses its complement. An answer could show whether concentrating guanine on one strand helps evade bacterial immunity.

### Q2. Did the rings’ polymerase-like proteins adapt convergently to losing five kinds of amino acid?

By making guanine costly, phages may have run a natural experiment on which amino acids proteins need. A guanine-free template strand cannot encode alanine, proline, threonine, histidine, or glutamine, and the polymerase-like gene apparently reached this extreme at least twice. A laboratory-simplified *Escherichia coli* enzyme worked without histidine or glutamine [15], and a mammalian enzyme that repeatedly lost selenocysteine acquired convergent changes in its catalytic domain [16]. Similar convergence in rings, beyond the replaced residues, could show how proteins adapt to a smaller alphabet.

## Data sources

### D1. IMG/VR v4.1

Virus-like sequences containing the ring family, its references, and three 528-codon genes without C

- [3300017746_005907](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300017746)
- [3300025276_005333](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300025276)
- [3300039180_001724](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300039180)
- [3300018036_002496](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300018036)
- [3300000128_000384](https://img.jgi.doe.gov/cgi-bin/m/main.cgi?section=TaxonDetail&page=taxonDetail&taxon_oid=3300000128)

### D2. Arctic brine nanopore runs

Native nanopore reads of sea-ice brine, with a Tara Oceans assembly as ring reference

- [PRJNA1227241](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1227241)
- [ERR2762146](https://www.ebi.ac.uk/ena/browser/view/ERR2762146)

### D3. Estuary nanopore runs

Native nanopore reads of San Francisco estuary and sea water (the 11 estuary runs come from one sample and form seven read sets)

- [PRJNA998863](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA998863)
- [PRJNA1435553](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1435553)

### D4. Station ALOHA particle runs

Nanopore reads, Illumina reads (SRR20299298, SRR20299299), and assemblies of virus, tailed-phage, and vesicle fractions of the North Pacific

- [PRJNA855972](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA855972)
- [PRJNA529454](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA529454)
- [SRR20299298](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20299298)
- [SRR20299299](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20299299)
- [SRR20299301](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20299301)
- [SRR20299303](https://www.ncbi.nlm.nih.gov/sra/?term=SRR20299303)

### D5. Raw reads at gene

Short and long reads covering the polymerase-like gene without C

- [SRR27602035](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27602035)
- [ERR4674071](https://www.ebi.ac.uk/ena/browser/view/ERR4674071)
- [ERR3589588](https://www.ebi.ac.uk/ena/browser/view/ERR3589588)
- [ERR4918863](https://www.ebi.ac.uk/ena/browser/view/ERR4918863)
- [ERR11733768](https://www.ebi.ac.uk/ena/browser/view/ERR11733768)
- [ERR13319378](https://www.ebi.ac.uk/ena/browser/view/ERR13319378)
- [SRR32407451](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32407451)
- [ERR14749951](https://www.ebi.ac.uk/ena/browser/view/ERR14749951)
- [PRJEB52999](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB52999)
- [PRJNA1220791](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1220791)
- [PRJNA1220805](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1220805)

### D6. Metatranscriptome runs

Reads filed as RNA, searched for transcripts of the polymerase-like gene without C

- [PRJEB52999](https://www.ncbi.nlm.nih.gov/bioproject/PRJEB52999)
- [PRJNA816919](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA816919)
- [PRJNA1198199](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1198199)

### D7. Genomes and chromosome pieces

*Flavobacterium* phage immuto_2-6A, strain LSUCC0859, a Flavobacteriaceae piece, a *Polaribacter* genome, and *Formosa* sp. Hel3_A1_48

- [NC_055915](https://www.ncbi.nlm.nih.gov/nuccore/NC_055915)
- [GCA_022239325.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_022239325.1/)
- [GCA_963925945.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_963925945.1/)
- [GCA_943846595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_943846595.1/)
- [GCF_001735715.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001735715.1/)

### D8. Structures shown

Experimental structures and predicted models drawn in the figures

- [3KTQ](https://www.rcsb.org/structure/3KTQ)

## References

1. Hutinet et al. 2019, Nature Communications. “7-Deazaguanine modifications protect phage DNA from host restriction systems.” Expressing phage 9g *dpdA* (with *gat-queC*) in *Escherichia coli* inserted 7-deazaguanines into plasmid DNA, conferring EcoRI resistance; phage CAjan lacking *dpdA* carried no modifications. [Link](https://doi.org/10.1038/s41467-019-13384-y)
2. Dziewit and Radlinska 2016, PLoS ONE. “Two Inducible Prophages of an Antarctic *Pseudomonas* sp. ANT_H14 Use the Same Capsid for Packaging Their Genomes – Characterization of a Novel Phage Helper-Satellite System.” DNA of a putative satellite of an Antarctic *Pseudomonas* phage resisted the restriction digestion that the helper’s methyltransferase blocks. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4936722/)
3. Eppley et al. 2022, Proceedings of the National Academy of Sciences. “Marine viral particles reveal an expansive repertoire of phage-parasitizing mobile elements.” Found diverse marine phage satellites packaged as concatemeric repeats inside seawater phage particles and integrated in genomes of dominant co-occurring bacterioplankton species. [Link](https://doi.org/10.1073/pnas.2212722119)
4. Kreuzer and Alberts 1985, Proceedings of the National Academy of Sciences. “A defective phage system reveals bacteriophage T4 replication origins that coincide with recombination hot spots.” Used plasmid transduction by phage T4 to study T4 replication origins cloned in the *Escherichia coli* plasmid pBR322. [Link](https://doi.org/10.1073/pnas.82.10.3345)
5. Jacob et al. 2009, BMC Research Notes. “A unique genetic code change in the mitochondrial genome of the parasitic nematode *Radopholus similis*.” Sequencing the *Radopholus similis* mitochondrial genome showed all genes transcribed from a single strand that was strongly C-poor (4.4% C, 52.9% T). [Link](https://doi.org/10.1186/1756-0500-2-192)
6. Perseke et al. 2011, BMC Evolutionary Biology. “The enigmatic mitochondrial genome of Rhabdopleura compacta (Pterobranchia) reveals insights into selection of an efficient tRNA system and supports monophyly of Ambulacraria.” The pterobranch *Rhabdopleura compacta* mitogenome showed a strongly GT-rich main-coding strand (negative AT-skew, positive GC-skew), reversed relative to most deuterostomes, possibly through inverted replication direction. [Link](https://doi.org/10.1186/1471-2148-11-134)
7. Raindlová et al. 2016, Nucleic Acids Research. “Influence of major-groove chemical modifications of DNA on transcription by bacterial RNA polymerases.” Measured effects of modified bases on transcription by bacterial RNA polymerases. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC4838386/)
8. Iyer et al. 2008, Biology Direct. “A new family of polymerases related to superfamily A DNA polymerases and T7-like DNA-dependent RNA polymerases.” Sequence-profile and contextual analyses defined the TV-Pol polymerase family in mobile elements and viruses, including flavobacterial members such as *Polaribacter* and *Psychroflexus*, predicting primase-polymerase activity. [Link](https://doi.org/10.1186/1745-6150-3-39)
9. Bebel et al. 2020, eLife. “A novel DNA primase-helicase pair encoded by SCCmec elements.” Biochemical assays showed the SCCmec-encoded A-family polymerase CCPol extended primers, and with its partner MP synthesized DNA primers de novo on ssDNA templates. [Link](https://doi.org/10.7554/elife.55478)
10. Rice 2023, Frontiers in Molecular Biosciences. “Mobile genetic element-encoded putative DNA primases composed of A-family polymerase—SSB pairs.” Structure prediction and database searches found putative A-family polymerase–OB-fold SSB primases, related to the *S. aureus* SCCmec primase, widespread on Bacillota mobile elements alongside helicases and recombinases. [Link](https://doi.org/10.3389/fmolb.2023.1113960)
11. Cui et al. 2023, Nucleic Acids Research. “Four additional natural 7-deazaguanine derivatives in phages and how to make them.” Identified eight phage 7-deazaguanine DNA modifications, four new, inserted by DpdA transglycosylases, including a DpdA3 subfamily permitting complete guanine replacement, plus biosynthetic helper enzymes. [Link](https://doi.org/10.1093/nar/gkad657)
12. Kanaan and Deming 2025, The ISME Journal. “Multiple roles of DNA methylation in sea-ice bacterial communities and associated viruses.” Nanopore sequencing of Arctic sea-ice brines identified bacterial and viral methylation motifs (5mC, 6mA, and 4mC); the source of the brine reads. [Link](https://doi.org/10.1093/ismejo/wraf198)
13. Hossain et al. 2024, Nature. “DNA glycosylases provide antiviral defence in prokaryotes.” Brig1, a DNA glycosylase from a soil DNA library expressed in *Escherichia coli*, excised glucosylated hydroxymethylcytosine from the phage T4 genome and inhibited viral replication. [Link](https://doi.org/10.1038/s41586-024-07329-9)
14. Kunkel 1985, Proceedings of the National Academy of Sciences. “Rapid and efficient site-specific mutagenesis without phenotypic selection.” A uracil-containing M13 DNA strand was biologically inactive in wild-type (*ung*+) *Escherichia coli*, so mutations carried by its uracil-free complementary strand were strongly favored. [Link](https://doi.org/10.1073/pnas.82.2.488)
15. Akanuma et al. 2002, Proceedings of the National Academy of Sciences. “Combinatorial mutagenesis to restrict amino acid usage in an enzyme to a reduced set.” A simplified *Escherichia coli* orotate phosphoribosyltransferase functioned in vivo without seven kinds of amino acid, including histidine and glutamine, but still contained alanine, proline, and threonine. [Link](https://doi.org/10.1073/pnas.222243999)
16. Rees et al. 2024, Genome Biology and Evolution. “Ancient Loss of Catalytic Selenocysteine Spurred Convergent Adaptation in a Mammalian Oxidoreductase.” Glutathione peroxidase 6 independently exchanged selenocysteine for cysteine in several mammalian lineages, lost its classic activity, and acquired additional, convergent changes in its catalytic domain. [Link](https://doi.org/10.1093/gbe/evae041)

## Related conjectures

- [90. Some gut phages may use codon choice to space chemical marks along one DNA strand](../../01-genetic-codes/090-strand-specific-phage-dna-modification/conjecture.md)
- [28. A landfill virus, and perhaps its clade, may replace most DNA adenine with an unidentified modified adenine](../../01-genetic-codes/028-signs-of-modified-adenine-in-viral-dna/conjecture.md)
- [255. Several branches of gut Gubaphages may carry a dense cytosine modification that largely spares GCA](../../01-genetic-codes/255-modified-cytosine-in-gut-phages/conjecture.md)
- [27. A wastewater phage may replace both adenine and thymine in its DNA with modified bases](../../01-genetic-codes/027-doubly-modified-phage-dna/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). Bacterial mobile elements with one nearly guanine-free strand may acquire a modified guanine from phages (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/221

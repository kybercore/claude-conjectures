---
id: 145
title: "Pentatricopeptide-like repeats may couple RNA recognition to cyclic nucleotide signaling in some bacteria and archaea"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Bacteria", "Archaea", "DNA/RNA binding", "Immunity and defense", "Signaling and physiology", "Protein structure", "Gene evolution", "DNA-binding and RNA-binding proteins", "Gene gain and loss", "Repeat proteins", "Signaling", "Protein folds", "Microbiology", "Protein evolution", "antiphage defense", "pentatricopeptide repeats", "cyclic nucleotide signaling", "Bacteria and archaea, incl. Cryosericum", "Microbes", "Proteins", "Genes and RNA", "Protein databases", "Structures", "Genomes"]
related: [23, 56, 51, 223]
version: 3
released_at: "2026-12-17T16:20:27Z"
source: "https://conjectures.claude.com/genome-gazing/145"
---

# 145. Pentatricopeptide-like repeats may couple RNA recognition to cyclic nucleotide signaling in some bacteria and archaea

## Teaser

Metagenomes encode predicted cyclases fused to repeats like those that plant proteins use to read RNA base by base.

## Significance if true

In plants, pentatricopeptide repeat (PPR) proteins read RNA directly, one base per repeat. In some bacteria and archaea, similar repeats are fused to a predicted cyclase, a type of enzyme that makes cyclic nucleotide signals. If the conjecture is correct, the repeats would allow a specific RNA to control this enzyme, creating a sensor that a few lineages could use against phages. A single protein would thus convert an RNA sequence into a signal without needing a guide RNA.

## Summary

One antiphage cyclase is already known to sense a structured phage RNA through a positively charged surface [1]. Plant pentatricopeptide repeats (PPRs) instead recognize RNA by its sequence, with each repeat specifying a base through combinations of Asn, Asp, Ser, and Thr at two code positions [2]. Metagenome sequences now reveal a prokaryotic protein family whose N-terminal domain is predicted to fold as a nucleotide cyclase. In 72 of 105 representative members, this domain is fused to an array of PPR-like repeats (Fig. 1a). Bacterial arrays of this type, with or without the domain, tend to retain the four base-specifying residues. Of 28 code positions that varied between near-identical repeats, 27 (96%) used only these residues, compared with about 46% of matched control positions in tetratricopeptide repeats (Fig. 1b). The PPR-like repeats may thus read a specific RNA base by base, allowing that RNA to control cyclic nucleotide signaling by the fused domain (Fig. 1a).

![A plant PPR protein reads RNA one base per repeat, a known antiphage cyclase senses a structured phage RNA, and a protein of some bacteria and archaea joins similar repeats to a cyclase-like domain, with its RNA and cyclic nucleotide signal dashed as proposed, above bars showing that the repeats tend to keep the plant code residues and that the domain's predicted fold resembles class III cyclases, with one predicted structure superposed on a solved one.](figures/figure.svg)

**Fig. 1.** Prokaryotic repeats resembling pentatricopeptide repeats (PPRs) may let a specific RNA control cyclic nucleotide signaling. (a) Each plant PPR specifies one base through two residues (code positions), and a known antiphage cyclase senses structured phage RNA. Below, in some bacteria and archaea, PPR-like repeats, which vary in number, are fused to an N-terminal cyclase-like domain (drawn C to N) in 72 of 105 family members. Dashed elements are proposed, and no RNA target was found. (b) In bacterial arrays with or without the cyclase-like domain, 27 of 28 variable code positions (96%) use only the base-specifying residues Asn, Asp, Ser, or Thr, compared with about 46% of matched tetratricopeptide repeat positions (control). Variable positions are those differing between near-identical repeats. (c) The predicted fold of one cyclase-like domain is closer to 14 chains (13 entries) of solved class III cyclase structures (TM-scores 0.67–0.76, where 1 indicates identical structures) than to GGDEF and Cas10 domains (control, 0.52 each). One example shows the model (orange, AlphaFold DB A0A7W1BZL2, residues 10–215) superposed on the best-matching cyclase (gray, PDB 2W01 chain A), with a TM-score of 0.76 normalized by the model’s length.

## Outcome

_None._

## Evidence

### E1. Metagenome sequences reveal a cyclase-like domain fused to PPR-like repeats, and such repeats tend to retain the residues that plant PPRs use to read RNA.

A search of about 1.9 billion metagenome protein clusters recovered 105 representatives of a prokaryotic family with an N-terminal cyclase-like domain. In 72 of them, this domain was fused to a typically short array of helical repeats (two other methods each detected 67 fusions; Fig. 1a). The repeats resembled PPRs rather than tetratricopeptide repeats (TPRs) in sequence and predicted structure. To test whether the plant PPR code [2] applies, near-identical repeats were compared in bacterial arrays, with or without the domain. Under this code, two code positions in each repeat specify a base and should vary mainly among Asn, Asp, Ser, and Thr, whereas drift would also introduce other residues. Of 28 variable code positions, 27 (96%) stayed within these four residues, compared with about 46% of matched TPR positions (Fig. 1b). In cyclase fusions alone (12 lineages), with repeats delimited by a profile blind to both code positions, 20 of 22 variable code positions stayed within these four residues (Fig. 2). That proportion exceeds the 58% expected if residues were drawn at random from those found at the code positions (*P* = 0.0007). This restriction fits a plant-like code. A second test measured how often the code positions vary, rather than which residues they use. It compared near-identical repeats within the family’s arrays, at positions with identical flanking codons. Differences were common at the first code position (16 of 60 comparisons) and the second (17 of 42). By contrast, they were rare at other positions (63 of 1,566) and at fourfold-degenerate sites. Where the other positions contained one of the four residues, they differed in 28 of 321 comparisons, compared with 33 of 99 at code positions that contained one of the four. This pattern points to selection at the code positions in arrays with near-identical repeats.

![Under a drawing of the cyclase-like domain fused to PPR-like repeats and of plant PPRs on RNA, two bars show that 20 of 22 variable code positions in cyclase fusions keep to Asn, Asp, Ser or Thr, against 58% expected at random.](figures/ev-repeats-chart.svg)

**Fig. 2.** Prokaryotic repeats resembling pentatricopeptide repeats (PPRs) tend to retain plant RNA-reading residues. At top, a cyclase-like domain is fused to PPR-like repeats (number illustrative), whose RNA binding is untested. Each plant PPR specifies a base through Asn, Asp, Ser, or Thr at two code positions. Below, bars show the percentage of variable code positions (those differing between near-identical repeats) limited to these residues. In cyclase fusions from 12 lineages, 20 of 22 positions (91%) stayed within these four residues, compared with 58% expected from random draws of the residues found at code positions.

**Limitations.** RNA binding is untested, and the repeats could instead bind a protein, a role also attributed to PPRs [3]. The four-residue restriction might reflect structural constraint or shared descent, or be inflated by a search profile biased toward Asn/Asp.

- **Data:** Metagenome protein clusters; Pfam-A 38.2
- **Inputs:** The search used 1,939,242,578 metagenome proteins, one for each cluster at 50% identity. The comparison with TPRs used about 14 groups of bacterial arrays, and the G+C test used 165 groups of arrays, with or without the cyclase-like domain. The tests for selection used 697 family genes (122 clusters), with plant PPR genes from five Brassicaceae RefSeq assemblies for comparison (GCF_000001735.4, GCF_000004255.2, GCF_000309985.2, GCF_000375325.1, GCF_000478725.1).
- **Method:** Family members were found with a sequence profile of the cyclase-like domain. Their repeats were compared with Pfam profiles and solved structures of PPRs and TPRs, and four arrays were searched against 2.3 million AlphaFold models. To test for selection, repeats were delimited with a profile that did not favor any residue at either code position. Each repeat was paired with its most similar partner in the array (at least 80% identical outside the code positions), and a position was scored if the three codons on each side were identical. Between genomes, each gene was paired with its nearest relative. The G+C test and the thresholds for the TPR and between-genome comparisons were specified in advance. The within-array test for selection was exploratory.
- **Outputs:** Each protein was scored for the presence and repeat type of an array, and each variable position was scored for restriction to the four base-specifying residues.

### E2. Structure prediction suggests that the domain fused to the repeats adopts the fold of a class III nucleotide cyclase.

The fold of the cyclase-like domain was assigned from a predicted structural model of one family member (Fig. 3). Of this model’s 100 nearest structural neighbors, 99 contained a class III cyclase domain. Among solved structures, the model was likewise closer to adenylyl, guanylyl, and antiphage Pycsar cyclases (TM-scores 0.67–0.76) than to GGDEF or Cas10 domains (0.52 each; Fig. 1c). Automated annotation also recognizes a cyclase domain, alongside PPRs, in two archaeal members. However, no report of PPRs fused to a class III cyclase was found. Earlier studies instead describe cyclases [4][5][6][7] or PPRs [8] paired with other domains, and one *Arabidopsis* PPR protein is reported to have cyclase activity but lacks a class III domain [9]. Apart from the fusion, the prokaryotic family is distinguished by its catalytic site, in which Arg replaces the Asn that normally stabilizes the transition state. This replacement occurs in 102 of the 105 representatives but in only 1 of 256 typical cyclases. The altered site is largely conserved, with 81 representatives sharing the same residues at the six catalytic positions. Overall, the domain appears to combine the class III fold with an atypical catalytic site.

![A predicted cyclase-like domain and the solved guanylyl cyclase Cya2 are shown separately and superposed, revealing similar folds.](figures/ev-fold-structure.svg)

**Fig. 3.** One family member’s predicted cyclase-like domain resembles a class III cyclase. The model (orange, AlphaFold DB A0A7W1BZL2, residues 10–215, mean pLDDT 86) is superposed on the solved guanylyl cyclase Cya2 (gray, PDB 2W01 chain A), with 184 residues aligned. The TM-score is 0.76 over the model’s 206 residues and 0.78 over the reference’s 201. Unaligned parts are pale. This reference is one example, the best match among 14 cyclase chains scoring 0.67–0.76.

**Limitations.** A cyclase-like fold does not establish cyclic nucleotide synthesis, because the domain could be inactive. In the order Aquicultorales, all six family members with a complete domain lack one or both metal-binding catalytic aspartates.

- **Data:** UniProt; UniParc; Solved cyclase structures; GTDB release 232
- **Inputs:** The sequence comparisons used the 105 family representatives and a set of typical cyclases, and the Aquicultorales members came from GTDB release 232. The solved structures included ten adenylyl or guanylyl cyclase chains, four Pycsar (PycC) cyclases, a GGDEF domain, and Cas10/Cmr2. Members examined individually included the modeled protein (UniProt A0A7W1BZL2), the *Cryosericum* protein (A0A398DD84) and the two archaeal proteins (A0A7G9Z1B8, A0A8B3S473).
- **Method:** Structural similarity was measured by TM-score and, with a custom program, by DALI score. Domain sequences were scored against Pfam-A 38.2 at its gathering thresholds. Family profiles were compared by hhalign with class III profiles built from sampled domains and with Pfam seed profiles. Catalytic-site residues were read from alignments, and automated annotations were taken from InterPro and Gene3D.
- **Outputs:** The comparisons gave TM-scores and DALI Z-scores for each pair of structures, and profile scores and catalytic-site residues for each protein.

### E3. Gene neighborhoods place the fusion beside a putative antiphage effector gene in two lineages, but do not establish a family-wide association with defense.

The DNA flanking 96 family members was scanned for genes encoding proteins like PycTM, a membrane effector of the Pycsar antiphage system. Because Pycsar effectors are activated by cyclic nucleotides [10], such a neighbor would suggest that the cyclase-like domain acts in defense. A PycTM-type gene lay next to the fusion gene in the bacterium *Cryosericum* and in a second lineage (Fig. 4a), but a scan of 188 more family genes did not find another case. To test for a broader association, other defense genes were counted near 61 fusion loci with enough flanking sequence. Twelve of these loci (20%) had a defense gene within 5 kb, compared with 8% of random genes (12% in a larger sample of 339 random genes) and 41–45% of known defense systems (Fig. 4b). In a comparison between lineages, nearby defense genes were rare in the family’s largest clade (1 of 22 loci) but more common in the other lineages (11 of 39). Any role in defense could therefore be limited to a few lineages.

![Under the known Pycsar pair of cyclase and effector, gene maps show a PycTM-type gene beside the fusion in Cryosericum and an uncertain second lineage, and in no further lineage among 188 more family genes. Columns show a defense gene within 5 kb of 12 of 61 fusion loci, not conclusively above random genes and below known defense systems.](figures/ev-neighbours-chart.svg)

**Fig. 4.** Gene neighborhoods do not establish a family-wide link between defense and the fusion, which joins a cyclase-like domain to pentatricopeptide-like repeats. (a) In *Cryosericum* and, less certainly, a second lineage, the fusion gene adjoins a gene encoding a protein resembling the antiphage effector PycTM. Gene size, order, and strand are not shown. (b) Defense genes, excluding cyclase and PycTM genes, lie within 5 kb of 20% of fusion loci, compared with 8% of random genes from the same contigs or genomes (control), 12% of a larger random sample, and 41–45% of loci from three known defense systems.

**Limitations.** A PycTM-type neighbor does not establish the repeat array’s defense role, because PycTM commonly accompanies other cyclases. Half the *Cryosericum* repeats lack base-specifying residues, so RNA recognition has weaker support in the PycTM-linked cases.

- **Data:** Genomic contigs; SRA runs (D6); Defense system loci
- **Inputs:** Of the 96 members in the first PycTM scan, 74 had at least 540 flanking nucleotides on one or both sides. The loci included *Cryosericum* contig QXIW01000036 and a 5,093-nucleotide contig from run SRR32938007. Annotated effectors were counted within two genes of the fusion, at 110 loci with 1.5 kb on each side. Defense genes were counted at 61 loci for the 5-kb window and 38 for the 10-kb window.
- **Method:** Open reading frames were scanned for PycTM (PF18967); the PycTM-type cases were identified before this scan, so it was not independent of them. Defense genes from 502 families, excluding cyclases and PycTM, were detected at Pfam gathering thresholds. One locus was taken from each 90%-identity cluster among 724 family proteins, and 36 of the 61 loci were assigned by cluster and length rather than by direct search. Mantel–Haenszel odds ratios were stratified by data source, with each lineage counted once. The 5-kb test was specified in advance and required an odds ratio of at least 1.8, with a lower confidence bound above 1.1. The comparison with the larger random sample was exploratory. The comparison between the largest clade and other lineages was exploratory.
- **Outputs:** The scans listed the effector and defense genes near each locus, and gave odds ratios with 95% confidence intervals for each window and comparison set.

### E4. Phage genomes yield only chance-level matches to the RNA target predicted for the longest array of PPR-like repeats.

To look for a binding site in phage RNA, the plant PPR code [2] was applied to the longest array. The code assigned a nucleotide to 21 of the array’s 27 repeats, giving a predicted target sequence. Across 50,697 phage genomes, this target did not match more sites than did shuffled versions of the sequence. The same was true in the genome of the host, the bacterium that encodes the array. Because an RNA genome would be the most direct ligand, RNA phages (2,042 records) were searched separately. In this search, a site with just two mismatches would have been distinguishable from chance. However, the best site had four mismatches, and two-thirds of the shuffled versions matched at least as well. The searches thus did not yield a candidate ligand for the array, leaving recognition of phage RNA unsupported.

**Limitations.** This negative result rests on one array, whose target could have been missed because the DNA phages infecting its host remain unsequenced. Even among the DNA phages searched, only near-perfect matches were detectable.

- **Data:** INPHARED phage genomes; RNA phage genomes; Metatranscriptomes
- **Inputs:** The query was the predicted target of one 27-repeat array. The searches covered the host genome, 50,697 phage genome records from INPHARED and 2,042 RNA phage records, including 619 from activated-sludge and digester metatranscriptomes.
- **Method:** The residues at the two code positions of each repeat were converted to a nucleotide with the published PPR code [2]. Residue pairs without a measured specificity were left unassigned. The predicted target and its shuffled versions were searched against both strands of DNA phage genomes and the sense strand of RNA phage genomes.
- **Outputs:** For the predicted target and its shuffled versions, the searches gave the matching sites in each phage set and the number of mismatches at the best site.

## Validation

_None._

## Follow-ups

*If PPR-like repeats let a specific RNA control cyclic nucleotide signaling in some prokaryotes…*

### Q1. Does recombination between repeats give a bacterial population a changing repertoire of RNA sensors?

Reading RNA one base per repeat could make a sensor unusually easy for evolution to retarget. Some PPR-like arrays contain near-identical repeats with different base-specifying residues, so shuffling the repeats could change the sequence that is read. Recombination appears to diversify certain rice PPR proteins [11], and in the fungus *Podospora anserina*, some nonself recognition genes evolve by rearranging their repeats [12]. Finding many variants in one population could mean that these sensors diversify in advance, like antibodies, instead of being acquired from invaders, like CRISPR guides.

### Q2. Do the repeats protect a fragment of their target RNA, so that signaling outlasts the transcript?

A sensor that preserved its own trigger would give a cell a simple form of memory. One RNA-activated CRISPR cyclase, from the archaeon *Sulfolobus solfataricus*, switches off when the RNA is cut and released [13]. By contrast, a maize PPR protein shields bound RNA from exonucleases [14] in vitro, so a long prokaryotic array might retain a fragment that keeps the fused cyclase active. An answer could show whether the repeats control when signaling ends as well as when it starts.

## Data sources

### D1. UniProt family members

*Cryosericum* cyclase-repeat protein, its PycTM-type neighbor, and members with both parts annotated

- [A0A398DD84](https://www.uniprot.org/uniprotkb/A0A398DD84)
- [A0A398DHC5](https://www.uniprot.org/uniprotkb/A0A398DHC5)
- [A0A7W1BZL2](https://www.uniprot.org/uniprotkb/A0A7W1BZL2)
- [A0A7G9Z1B8](https://www.uniprot.org/uniprotkb/A0A7G9Z1B8)
- [A0A8B3S473](https://www.uniprot.org/uniprotkb/A0A8B3S473)

### D2. *Cryosericum* contig and proteins

RefSeq contig and GenBank proteins of the *Cryosericum hinesii* locus

- [NZ_QXIW01000036.1](https://www.ncbi.nlm.nih.gov/nuccore/NZ_QXIW01000036.1)
- [RIE11589.1](https://www.ncbi.nlm.nih.gov/protein/RIE11589.1)
- [RIE11588.1](https://www.ncbi.nlm.nih.gov/protein/RIE11588.1)

### D3. *Portibacter marinus* protein

758-residue family member from a cultured marine bacterium

- [UPI001F2585DF](https://www.uniprot.org/uniparc/UPI001F2585DF)

### D4. Archaeal member record

GenBank record of an archaeal family member

- [MT631560](https://www.ncbi.nlm.nih.gov/nuccore/MT631560)
- [QNO54052.1](https://www.ncbi.nlm.nih.gov/protein/QNO54052.1)

### D5. PycTM Pfam family

Pfam family used to label PycTM-type effector genes

- [PF18967](https://www.ebi.ac.uk/interpro/entry/pfam/PF18967/)

### D6. SRA runs

Sequencing runs behind assembled contigs of six lineages, including the second PycTM neighbor

- [SRR32938007](https://www.ncbi.nlm.nih.gov/sra/?term=SRR32938007)
- [SRR34334325](https://www.ncbi.nlm.nih.gov/sra/?term=SRR34334325)
- [SRR24677609](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24677609)
- [SRR25508616](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25508616)
- [SRR25280091](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25280091)
- [SRR33956860](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33956860)

### D7. Structures shown

Experimental structures and predicted models drawn in the figures

- [2W01](https://www.rcsb.org/structure/2W01)

## References

1. Banh et al. 2023, Nature. “Bacterial cGAS senses a viral RNA to initiate immunity.” Staphylococcal phages produced a structured terminase-gene RNA (cabRNA) that bound a positively charged surface of the CBASS cyclase CdnE03 and activated cGAMP synthesis. [Link](https://doi.org/10.1038/s41586-023-06743-9)
2. Barkan et al. 2012, PLoS Genetics. “A Combinatorial Amino Acid Code for RNA Recognition by Pentatricopeptide Repeat Proteins.” Alignments of PPR proteins with their RNA sites, confirmed by recoding maize PPR10, showed that amino acids at positions 6 and 1′ of each repeat specify one nucleotide. [Link](https://doi.org/10.1371/journal.pgen.1002910)
3. Muralidharan et al. 2026, Molecular Cell. “Molecular basis for anti-jumbo phage immunity by AVAST type 5.” Domain prediction assigned pentatricopeptide repeats, often implicated in protein binding, to PaAvs5-3, and the jumbo phage protein JADA activated PaAvs5 homologs from three clades. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12931631/)
4. Tal et al. 2021, Cell. “Cyclic CMP and cyclic UMP mediate bacterial immunity against phages.” Identified a family of bacterial pyrimidine cyclases that made cCMP and cUMP upon phage infection, activating immune effectors that executed an antiviral response. [Link](https://doi.org/10.1016/j.cell.2021.09.031)
5. Chakravarti et al. 2026, bioRxiv. “Cyclase-generated 3’,5’-cGMP activates PucsarTIR antiphage defense through a stepwise zig-zag aligned filament assembly.” Identified Pucsar, a Pycsar-related antiphage family whose cyclases make 3',5'-cGMP linked to TIR and transmembrane effectors; cGMP drives PucTIR filament assembly and NADase activity. [Link](https://doi.org/10.64898/2026.08.12.744502)
6. An et al. 2013, The EMBO Journal. “A cyclic GMP‐dependent signalling pathway regulates bacterial phytopathogenesis.” A bacterial guanylate cyclase carried a class III cyclase domain and tetratricopeptide repeats. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC3770947/)
7. Shenoy and Visweswariah 2004, FEBS Letters. “Class III nucleotide cyclases in bacteria and archaebacteria: lineage‐specific expansion of adenylyl cyclases and a dearth of guanylyl cyclases.” A survey of bacterial and archaeal genomes found 193 class III cyclase genes in 29 species, with diverse domains fused to the cyclase domain. [Link](https://doi.org/10.1016/s0014-5793%2804%2900128-0)
8. Kanevskaya et al. 2025, Nature Communications. “Argonaute-HNH filaments triggered by invader DNA confer bacterial immunity.” HNH nucleases of the clade that includes SPARHA immune systems were associated with RNA-binding PPR domains. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC12738770/)
9. Ruzvidzo et al. 2013, book chapter. “Recombinant Expression and Functional Testing of Candidate Adenylate Cyclase Domains.” Adenylate cyclase activity was reported for the *Arabidopsis* PPR protein AtPPR-AC (At1g62590), which has no class III cyclase domain. [Link](https://doi.org/10.1007/978-1-62703-441-8_2)
10. Hobbs et al. 2022, Nature. “Phage anti-CBASS and anti-Pycsar nucleases subvert bacterial immunity.” Phage Apyc1 degraded cCMP and cUMP, which abolished cUMP-dependent activation of the Pycsar TIR NADase effector and rescued phage T5 from Pycsar defense in *Escherichia coli*. [Link](https://doi.org/10.1038/s41586-022-04716-y)
11. Melonek et al. 2016, Scientific Reports. “Evolutionary plasticity of restorer-of-fertility-like proteins in rice.” Sequences from 13 rice (*Oryza*) genomes and *Brachypodium distachyon* gave evidence that homologous recombination generated a large repertoire of RNA sequence recognition motifs in restorer-of-fertility-like PPR proteins. [Link](https://doi.org/10.1038/srep35152)
12. Chevanne et al. 2010, BMC Evolutionary Biology. “WD-repeat instability and diversification of the Podospora anserina hnwd non-self recognition gene family.” Most of 143 spontaneous *Podospora anserina* mutants of *het-R* or *het-E* with altered recognition specificity carried deletions, duplications, or other rearrangements in their WD-repeat arrays. [Link](https://doi.org/10.1186/1471-2148-10-134)
13. Athukoralage et al. 2020, eLife. “The dynamic interplay of host and viral enzymes in type III CRISPR-mediated cyclic nucleotide signalling.” RNA cleavage and dissociation had been shown to switch off the cyclase activity of the *Sulfolobus solfataricus* type III-D CRISPR complex, which made cyclic tetra-adenylate. [Link](https://doi.org/10.7554/elife.55852)
14. Prikryl et al. 2010, Proceedings of the National Academy of Sciences. “Mechanism of RNA stabilization and translational activation by a pentatricopeptide repeat protein.” Recombinant maize PPR10, bound to its native site in a chloroplast RNA, blocked exoribonucleases from both directions in vitro. [Link](https://doi.org/10.1073/pnas.1012076108)

## Related conjectures

- [23. Some repeat proteins of *Wolbachia* and insects may recognize insect rRNA genes one base per repeat](../../02-gene-editors/023-wolbachia-family-repeat-code/conjecture.md)
- [56. Some bacterial proteins may recognize phage genes using tandem repeats that each match three codons](../../02-gene-editors/056-protein-repeats-that-match-phage-genes/conjecture.md)
- [51. Some phage GIY-YIG nucleases may recognize DNA through a code of two bases per protein repeat](../../02-gene-editors/051-phage-nuclease-repeat-code/conjecture.md)
- [223. A deaminase of oomycetes and diatoms may contain a relative of the prokaryotic CRISPR sensor CARF](../../07-cellular-complexity/223-a-possible-carf-relative-in-eukaryotes/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Pentatricopeptide-like repeats may couple RNA recognition to cyclic nucleotide signaling in some bacteria and archaea (Version 3). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/145

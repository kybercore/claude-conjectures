---
id: 206
title: "A single mobile element may use separate integrases to insert into bacterial and DPANN archaeal chromosomes"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Bacteria", "Archaea", "Mobile elements", "DNA/RNA binding", "Horizontal transfer", "Freshwater", "Mobile genetic elements", "Horizontal gene transfer", "DNA-binding and RNA-binding proteins", "Gene transfer", "Recombination", "Microbial genomics", "integrase", "DPANN archaea", "tRNA attachment site", "Microbes", "Genes and RNA", "Evolution", "DNA reads", "Genomes"]
related: [201, 225, 134, 307]
version: 1
released_at: "2026-12-17T16:21:01Z"
source: "https://conjectures.claude.com/genome-gazing/206"
---

# 206. A single mobile element may use separate integrases to insert into bacterial and DPANN archaeal chromosomes

## Teaser

Sequencing reads from one groundwater sample show a 62-kb element joined to tRNA genes of both a Desulfobacterota bacterium and a Pacearchaeales archaeon.

## Significance if true

Bacteria and archaea belong to separate domains of life, yet they have exchanged many genes. Genes can travel between cells on integrative mobile elements, which typically use a single integrase to insert into a host chromosome. An element found in groundwater instead encodes two integrases. If the conjecture is correct, it would use one to insert into bacterial chromosomes and the other to insert into archaeal ones. Such elements could carry whole sets of genes from one domain to the other.

## Summary

Bacteria and archaea share integrons [1], families of mobile elements [2][3][4], some mobile-element genes [5][6], and even an individual element, found in *Bacteroides* and *Methanosarcina* [7]. Viral DNA has also been linked to cells of both domains but was not reported to integrate in both [8][9][10]. Groundwater metagenomes from Olkiluoto, Finland, now reveal a 62-kb element joined to tRNA genes of two hosts, a bacterium (Desulfobacterota) and a DPANN archaeon (Pacearchaeales; Fig. 1a). In one sample, 34–52 read pairs (20–37 distinct fragments) spanned each junction between element and host DNA (Fig. 1b). Both hosts appear to carry the same complete element, which encodes two integrases. It is joined to bacterial DNA at an attachment site within its serine integrase gene and to archaeal DNA at a second site just upstream of its tyrosine integrase gene. The element may thus use the serine integrase to insert into bacterial chromosomes and the tyrosine integrase to insert into archaeal chromosomes (Fig. 1a).

![A typical mobile element inserts into its host with one integrase, whereas a 62-kb groundwater element may use a serine integrase in a bacterium and a tyrosine integrase in a DPANN archaeon, above bars showing 34 to 52 read pairs at four host junctions against none at five decoys, and essentially the whole element, without fixed differences, in mostly bacterial and mostly archaeal copies.](figures/figure.svg)

**Fig. 1.** A 62-kb groundwater mobile element may use separate integrases to insert into bacterial and DPANN archaeal chromosomes. (a) Whereas typical elements encode one integrase, this element (orange) encodes two. Its attachment sites, where it recombines with host DNA, join it to tRNA genes of a Desulfobacterota bacterium (diamonds) and a Pacearchaeales archaeon (circles). Downward arrows show insertion. Dashes mark proposed features, including gene transfer, which could be one-way. (b) In one sample, 52 and 42 read pairs span the element’s junctions with bacterial DNA, and 38 and 34 span those with archaeal DNA (20–37 distinct fragments each). None span decoy control junctions, which join halves of different sites. (c) Reads cover 61,668 bp of the element in a sample with about 90% of copies in the bacterium, and all 61,763 bp in one with about 90% in the archaeon. The two consensus sequences differ at 20 positions, but reads show mixed bases at each, so no difference is fixed in the 59,371 bp compared.

## Outcome

_None._

## Evidence

### E1. Metagenomic reads from one groundwater sample show a 62-kb element joined to both bacterial and archaeal tRNA genes through two attachment sites, each at a different integrase gene.

Raw reads from one Olkiluoto sample were searched for the left and right junctions that form when an attachment site on the element recombines with host DNA. Both junctions were found at the tRNA-Asn gene of a bacterium (Desulfobacterota) and again at the tRNA-Glu gene of a DPANN archaeon (Pacearchaeales; Fig. 2). Each of these four junctions was spanned by 34–52 read pairs, whereas none spanned any of five decoy junctions (negative controls, which join halves of different sites; Figs. 1b, 2). About a third of these pairs were library duplicates, leaving 20–37 distinct fragments per junction. In a separate count, 25 of 26 fragments at the right bacterial junction carried one rare flank, and none carried any of four commoner flanks that share the same core. When one sequence variant of each was counted, the same tRNA genes without the element (empty sites) were spanned by 25 archaeal and 101 bacterial read pairs, the latter mostly from a related species. With the variants of all close relatives, these counts were about 62 and 250 read pairs, respectively. Ten further sequencing runs also supported the left archaeal junction, because 75 of the 77 fragments that extended past the tRNA gene continued into archaeal DNA. The bacterial junctions derive from an attachment site within the 3′ region of a large serine integrase gene, whereas the archaeal junctions derive from a second site just upstream of a tyrosine integrase gene. If one element carries both sites, the site used in the bacterium should remain intact in copies joined to archaeal DNA. This site was indeed more often intact in runs with a larger share of such copies (r = 0.58 across 15 runs from Olkiluoto boreholes). These results suggest that a single element uses its serine integrase in the bacterium and its tyrosine integrase in the archaeon.

![A 62-kb element has one attachment site within its serine integrase gene and one just upstream of its tyrosine integrase gene, and bars show 52 and 42 read pairs joining the first to a bacterial tRNA-Asn gene, 38 and 34 joining the second to an archaeal tRNA-Glu gene, and none at five decoy junctions.](figures/ev-junctions-chart.svg)

**Fig. 2.** Metagenomic reads from one groundwater sample show a 62-kb element joined to bacterial (Desulfobacterota) and DPANN archaeal (Pacearchaeales) tRNA genes. The maps show two attachment sites (diamond and circle), where the element recombines with host DNA to form left and right junctions. Bars (bottom) count read pairs spanning each junction, including library duplicates. The left and right junctions are spanned by 52 and 42 pairs in the bacterium and by 38 and 34 in the archaeon. No pairs span the five decoy junctions, negative controls that join halves of different sites.

**Limitations.** The integrases’ roles are inferred from sequence context, not from assays. Two unevenly amplified sequencing runs count against an archaeal insertion because they contained archaeal junctions but very little other DNA from the archaeon.

- **Data:** Sequence Read Archive metagenomes; Nanopore groundwater reads
- **Inputs:** One short-read groundwater metagenome from Olkiluoto, Finland (SRR11548473, 19.7 Gb), and 15 nonduplicate Olkiluoto runs with at least 20 reads (joined or intact) at each attachment site. Runs for other elements included SRR12103081 (bioreactor), SRR13622960 (hydrothermal vent), SRR16110271 and SRR22388196 (aquifer), ERR17627415 (a Bacteroidota element) and nanopore reads from Äspö groundwater (23 Gb).
- **Method:** A custom program searched both strands of the raw reads for exact matches to junctions, intact attachment sites, and empty sites. Decoy junctions were counted separately as negative controls. Fragments at the left archaeal junction were scored when they extended at least 30 nucleotides beyond the tRNA gene at 90% identity. Äspö nanopore reads were mapped with minimap2 (map-ont), whereas the wider screen of elements used exact 22-nt matches. Fractions of copies were compared across runs by Pearson correlation. The expected correlation was specified in advance, as was the rule that junction reads count as contrary evidence where the median archaeal depth is below 1×, whereas the tracing of those reads to fragments was exploratory.
- **Outputs:** Read pairs for each junction, intact attachment site, and empty site. Fractions of copies joined or intact at each attachment site in each run, and their correlation.

### E2. Assembled contigs link the element to archaeal DNA well beyond the tRNA gene, supporting an insertion in the archaeon’s chromosome.

The element was assembled as a 61,763-bp circle in which most classifiable genes (34 of 41) have their nearest relatives in bacteria. Nevertheless, separate contigs show archaeal DNA on both sides of its insertion at an archaeal tRNA-Glu gene. On the left, a deposited Pacearchaeales contig passes through this gene and then matches the element exactly for 9,252 bp. The host portion of this contig has archaeal features, including the translation initiation factor gene *eIF2γ* and an intron in the tRNA gene. On the right, other contigs contain 9.3 kb of archaeal flanking DNA. In addition, one 23-kb contig extends from an archaeal junction to the element’s other attachment site, which is used in the bacterium but is intact here. The element therefore appears to lie in the archaeal chromosome while retaining this site.

**Limitations.** Contigs alone do not establish insertion, because assemblers can merge DNA from different hosts. The flanking archaeal genes could be cargo in a bacterial replicon rather than part of an archaeal chromosome.

- **Data:** GenBank genome assemblies; Metagenome-assembled genomes
- **Inputs:** The genome of Pacearchaeales JAHIHG01 (GCA_018898425.1, including contig JAHIHG010000023.1) and an Olkiluoto contig (SRR13662871) whose genes match Desulfobacterota B13-G4; no assembled bacterial genome was shown to contain the bacterial insertion site. Olkiluoto contigs that contain the element or its flanks.
- **Method:** Contigs were aligned with blastn, and alignments longer than 300 bp were retained. ARAGORN and Infernal cmsearch with an archaeal model identified tRNA genes. Protein-coding genes were predicted with pyrodigal and searched against Pfam-A with pyhmmer hmmsearch (score threshold 24).
- **Outputs:** Length of contiguous host and element DNA in each contig. An annotated circular assembly of the element (61,763 bp).

### E3. Read coverage and consensus sequences from two metagenomic runs suggest that both hosts carry the complete element, without fixed differences between their copies.

Two Olkiluoto runs were compared: a mostly archaeal run, in which about 90% of element copies were joined to archaeal DNA, and a mostly bacterial run, in which about 90% were joined to bacterial DNA. If the archaeon carried only a small part of the element, coverage of the rest would fall sharply in the mostly archaeal run. Instead, reads from this run covered the entire element without a gap (146× depth; Fig. 1c). Reads from the mostly bacterial run likewise covered all but 95 nucleotides (41× depth, but with about six reads per distinct fragment, so only 5–9× in distinct molecules). For a base-by-base comparison, the bacterial and archaeal copies were each represented by the consensus sequence of the run in which they predominated. The two sequences differed at only 20 of 59,371 positions, and none of these differences was fixed, because the reads had mixed bases at all 20 positions (Fig. 1c). In the run with about half of the copies in each host (SRR11548473), separate counts also found no host-fixed difference. The bacterium and the archaeon thus appear to carry the same element.

**Limitations.** Matching sequences could reflect one recent transfer rather than repeated movement between domains. A related element made up roughly 25–50% of copies in the borehole that gave the mostly archaeal run, potentially obscuring host assignments.

- **Data:** Sequence Read Archive metagenomes; Element assembly reference
- **Inputs:** The mostly archaeal run SRR6976411 (24.9 Gb) and the mostly bacterial run SRR18052864 (14.8 Gb), both from Olkiluoto groundwater, with the 61,763-bp assembly of the element as the reference.
- **Method:** The share of copies in each host was estimated from reads at junctions and intact attachment sites. A custom program recorded read depth and base frequencies along the element. To find fixed differences, majority bases were compared wherever both runs had a depth of at least 10 reads.
- **Outputs:** Depth and breadth of coverage in each run. Numbers of fixed differences and mixed positions in the 59,371 bp compared.

### E4. A genome census shows that other bacteria encode related tyrosine integrases whose attachment sites match DPANN tRNA genes, and that a second integrase gene often lies nearby.

Beyond Olkiluoto, bacterial DNA was surveyed for an archaeal family of integrases related to the element’s tyrosine integrase. The attachment site upstream of an integrase gene can indicate the host in which the enzyme acts, because the site matches the 3′ end of the target tRNA gene. In one set of 244 archaeal-family genes, 41% had an upstream 12-nt match to the 3′ end of a DPANN tRNA gene, compared with 4% of other integrase genes (Fig. 3a). The two-integrase arrangement seen at Olkiluoto also recurred: most archaeal-family loci with identifiable bacterial flanks (25 of 30) had a second integrase gene within 80 kb, compared with 31–39% of other integrase loci (Fig. 3b). Two further results argue that the archaeal-family genes are not simply decaying in bacteria. First, eight independent pairwise comparisons of these genes showed purifying selection (dN/dS 0.09). Second, 28 of 105 archaeal-family genes had a predicted archaeal promoter (a BRE-TATA motif), compared with 1.2 genes expected by chance. The same motif precedes the tyrosine integrase gene of the Olkiluoto element, consistent with a role for this enzyme in the archaeon.

![Two small gene maps stand above bars showing that 41% of 244 archaeal-family integrase genes in bacteria have an upstream 12-nt match to the 3′ end of a DPANN tRNA gene, against 4% of other integrase genes, and 25 of 30 loci have a second integrase gene within 80 kb, against 31 to 39% of other loci.](figures/ev-census-chart.svg)

**Fig. 3.** In bacterial DNA, archaeal-family tyrosine integrases (relatives of the Olkiluoto element's tyrosine integrase) are compared with other integrases (control). (a) In one set, 41% of 244 archaeal-family genes have an upstream 12-nucleotide match to the 3′ end of a DPANN archaeal tRNA gene, suggesting an attachment site for integration, compared with 4% of control genes. A second set (not shown) had fewer matches than predicted. (b) A second integrase gene lies within 80 kb at 25 of 30 archaeal-family loci with identifiable bacterial flanks (83%), compared with 31–39% of control loci.

**Limitations.** Bacterial genomic islands could have captured these archaeal integrase genes without entering archaea. Closer relatives of the Olkiluoto tyrosine integrase seldom lay near a serine integrase, so they do not support a wider two-enzyme element class.

- **Data:** GTDB genomes; GenBank metagenome-assembled genomes; Long-read metagenome runs
- **Inputs:** A set of 244 archaeal-family integrases from genomic islands, a second set of 73 related (DPANN-family) integrases, 30 loci with bacterial flanks, and 31 complete DPANN elements. GTDB genomes, about 68,000 environmental metagenome-assembled genomes from GenBank (2026), and contigs from 52 long-read runs.
- **Method:** The DNA upstream of each integrase gene was compared with the 3′ ends of DPANN tRNA genes, and the attachment-site repeats of complete DPANN elements served as the positive control for the second set. A BRE-TATA motif was sought 26–33 nucleotides upstream. Integrases in the 2026 assemblies were identified by their catalytic motif and clustered at 90% identity, and dN/dS was pooled over pairs of bacterial copies with shared neighboring genes (dS 0.02–0.5). The thresholds for 12-nt matches in the second set (30%), promoters (40%), disruptions (20%), and DPANN elements with a bacterial integrase (five) were specified in advance, whereas the 10-nt matches were an exploratory measure.
- **Outputs:** For each set, the fraction of integrase genes with an upstream match to a DPANN tRNA gene end, a second integrase gene nearby, a disruption, or a predicted archaeal promoter. Pooled dN/dS.

## Validation

_None._

## Follow-ups

*If one mobile element uses separate integrases to insert into bacterial and archaeal chromosomes…*

### Q1. Does the DPANN archaeon live attached to the bacterium that carries the same element?

Shared mobile DNA may reveal the unknown partners on which many uncultured microbes depend. The tiny DPANN archaea grown in culture live on other archaea [11], yet some members of Pacearchaeota, this archaeon’s group, encode proteins that may bind bacterial cell walls [12]. By analogy with the way exchanged core genes can point to known DPANN host lineages [13], the Desulfobacterota bacterium with an apparently identical element is a candidate partner. Such a pairing could extend DPANN symbiosis across domains and identify other bacteria carrying related archaeal integrases as possible hosts.

### Q2. Does the element carry cargo genes that switch on only in the archaeon?

Bacteria may carry genes that do their work only inside archaea. Cargo aimed at another domain of life has a precedent in *Agrobacterium*, which delivers functional genes to plants [14]. The element’s tyrosine integrase gene has a predicted archaeal promoter motif that may also mark such cargo, much as shared promoter sequences revealed candidate anti-defense genes [15] in archaeal viruses. Identifying that cargo could show whether the element merely protects itself on arrival or also alters the archaeon to the bacterium’s advantage.

## Data sources

### D1. Pacearchaeales host contig

Pacearchaeales genome and contig running through the intron-bearing tRNA-Glu gene into the element

- [GCA_018898425.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_018898425.1/)
- [JAHIHG010000023.1](https://www.ncbi.nlm.nih.gov/nuccore/JAHIHG010000023.1)

### D2. Olkiluoto groundwater metagenomes

Short-read runs used for depth, identity, and cross-run junction shares

- [SRR11548473](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548473)
- [SRR6976411](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6976411)
- [SRR18052864](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18052864)
- [SRR13662871](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13662871)
- [SRR6516042](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6516042)
- [SRR6516051](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6516051)
- [SRR18052863](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18052863)
- [SRR11548472](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548472)
- [SRR11548471](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548471)
- [SRR11548474](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11548474)
- [SRR6516019](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6516019)
- [SRR6516043](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6516043)
- [SRR9644741](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9644741)
- [SRR9644742](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9644742)
- [SRR9644739](https://www.ncbi.nlm.nih.gov/sra/?term=SRR9644739)

### D3. Further element hosts

Bacterial genomes and runs with elements joined in reads to archaeal-type tRNA genes

- [GCA_027493625.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_027493625.1/)
- [JAOSKM010000001.1](https://www.ncbi.nlm.nih.gov/nuccore/JAOSKM010000001.1)
- [SRR12103081](https://www.ncbi.nlm.nih.gov/sra/?term=SRR12103081)
- [GCA_026992355.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_026992355.1/)
- [JALXAE010000295.1](https://www.ncbi.nlm.nih.gov/nuccore/JALXAE010000295.1)
- [SRR13622960](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13622960)
- [OY969696.1](https://www.ncbi.nlm.nih.gov/nuccore/OY969696.1)
- [SRR16110271](https://www.ncbi.nlm.nih.gov/sra/?term=SRR16110271)
- [SRR22388196](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22388196)

### D4. Bacteroidota element reads

Long reads joining a 41.9-kb Bacteroidota element to an Aenigmatarchaeota tRNA gene

- [ERR17627415](https://www.ebi.ac.uk/ena/browser/view/ERR17627415)

### D5. Äspö long reads

Nanopore R9 groundwater reads (23 Gb) used for the long-read junction test

- [SRR27925880](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27925880)

### D6. Reference genome collections

GTDB genomes and 2026 environmental GenBank metagenome-assembled genomes searched for related integrases

## References

1. Ghaly et al. 2022, Science Advances. “Discovery of integrons in Archaea: Platforms for cross-domain gene transfer.” Integrons were found in 75 archaeal genomes, and *Escherichia coli* carrying a class 1 integron recruited archaeal *attC* cassettes at frequencies comparable to bacterial cassettes. [Link](https://doi.org/10.1126/sciadv.abq6376)
2. Jalasvuori et al. 2010, Journal of Bacteriology. “A Unique Group of Virus-Related, Genome-Integrating Elements Found Solely in the Bacterial Family Thermaceae and the Archaeal Family Halobacteriaceae.” Analysis of five genome-integrated elements sharing core genes with viruses SH1 and P23-77 extended this lineage across archaeal *Halomicrobium* and bacterial *Meiothermus*. [Link](https://doi.org/10.1128/jb.00124-10)
3. Guglielmini et al. 2011, PLoS Genetics. “The Repertoire of ICE in Prokaryotes Underscores the Unity, Diversity, and Ubiquity of Conjugation.” Scanning over 1,000 prokaryotic genomes found 682 conjugative systems in all major clades, with one VirB4 family (FATA) spanning firmicutes, actinobacteria, tenericutes, and archaea. [Link](https://doi.org/10.1371/journal.pgen.1002222)
4. Thesier et al. 2025, bioRxiv. “Tn7 family bacterial transposons known for tightly controlled target site selection are distributed across Asgard and archaeal groups.” The study found diverse Tn7-family transposons across all archaeal superphyla, including Asgard, targeting tRNA and housekeeping genes, and a reconstituted Asgard element showed Tn7 hallmark properties. [Link](https://doi.org/10.1101/2025.07.27.667033)
5. Wu et al. 2022, Nature Microbiology. “Unique mobile elements and scalable gene flow at the prokaryote–eukaryote boundary revealed by circularized Asgard archaea genomes.” Circularized *Heimdallarchaeum* genomes revealed viruses and transposons carrying genes phylogenetically related to bacteriophage and bacterial genes, with 13.1% of mobile-element genes having bacterial homologs. [Link](https://doi.org/10.1038/s41564-021-01039-y)
6. Nielsen 2026, bioRxiv. “Omnitrophota dominate per-genome cross-replicon lateral gene transfer in a Fennoscandian deep-groundwater metagenome.” In an Äspö deep-groundwater long-read metagenome, seven of 791 chromosome–mobile-element protein clusters spanned bacteria and archaea, with discordant gene trees in 6 of 10 testable phylogenies. [Link](https://doi.org/10.64898/2026.05.20.726742)
7. Khedkar et al. 2022, Nucleic Acids Research. “Landscape of mobile genetic elements and their antibiotic resistance cargo in prokaryotic genomes.” Surveying about 84k prokaryotic genomes, the study reported a 13-kb MGE shared by *Bacteroides ovatus* and *Methanosarcina mazei* and classed multi-recombinase islands as nested MGEs. [Link](https://doi.org/10.1093/nar/gkac163)
8. Meltzer et al. 2026, bioRxiv. “Viruses, Proviruses and Satellites from Asgard Archaea Enrichments Reveal Complex Microbial Interactions.” Using cryo-electron tomography, Hi-C, and metagenomics of an Asgard archaeal enrichment, it identified a putative virus satellite showing genomic interactions with the bacterium *Stromatodesulfovibrio nilemahensis*. [Link](https://doi.org/10.64898/2026.08.12.739948)
9. Hwang et al. 2023, Nature Microbiology. “Viruses interact with hosts that span distantly related microbial domains in dense hydrothermal mats.” Hydrothermal-mat metagenomes and Hi-C showed bacteria and archaea carrying CRISPR immunity against the same viruses, suggesting viral DNA enters non-primary host cells across domains. [Link](https://doi.org/10.1038/s41564-023-01347-5)
10. Zhao et al. 2025, bioRxiv. “Unraveling the archaeal virosphere: diversity, functional and virus-host interactions.” Of 9,697 proviruses found in archaeal genomes, 37 matched CRISPR spacers of bacteria, which the authors took as evidence of infection across domains. [Link](https://doi.org/10.1101/2025.11.27.691053)
11. Hamm et al. 2024, Nature Communications. “The parasitic lifestyle of an archaeal symbiont.” A study of a parasitic DPANN archaeon noted that all DPANN archaea then cultivated were ectosymbionts requiring direct contact with an archaeal host. [Link](https://doi.org/10.1038/s41467-024-49962-y)
12. Castelle et al. 2021, Frontiers in Microbiology. “Protein Family Content Uncovers Lineage Relationships and Bacterial Pathway Maintenance Mechanisms in DPANN Archaea.” Pacearchaeota and Woesearchaeota with the smallest genomes tended to encode proteins that may bind and degrade bacterial cell wall components, indicating that some might live on bacteria. [Link](https://doi.org/10.3389/fmicb.2021.660052)
13. Dombrowski et al. 2020, Nature Communications. “Undinarchaeota illuminate DPANN phylogeny and the impact of gene transfer on archaeal evolution.” Phylogenomic analyses suggested that DPANN archaea exchanged core genes with their hosts, sometimes enough to identify known symbiont–host clades from routes of gene transfer. [Link](https://doi.org/10.1038/s41467-020-17408-w)
14. Kyndt et al. 2015, Proceedings of the National Academy of Sciences. “The genome of cultivated sweet potato contains Agrobacterium T-DNAs with expressed genes: An example of a naturally transgenic food crop.” Cultivated sweet potato carried DNA transferred from *Agrobacterium* in its genome and expressed these foreign genes in different tissues. [Link](https://doi.org/10.1073/pnas.1419685112)
15. Bhoobalan-Chitty et al. 2024, Nature Communications. “Regulatory sequence-based discovery of anti-defense genes in archaeal viruses.” Conserved regulatory sequences, including a strong promoter, were used to identify 354 potential anti-defense genes in archaeal viruses and metagenome-assembled genomes, and experiments confirmed inhibitors of two immune systems. [Link](https://doi.org/10.1038/s41467-024-48074-x)

## Related conjectures

- [201. Some archaeal mobile elements may encode guide RNAs that direct TasR to their empty insertion sites](../../02-gene-editors/201-archaeal-tasr-elements/conjecture.md)
- [225. Resolvases, known for separating fused DNA circles, may also assemble gene cassette arrays in flavobacteria](../../02-gene-editors/225-gene-cassette-arrays-in-flavobacteria/conjecture.md)
- [134. A green algal mobile element may target different DNA motifs depending on its last exon](../../02-gene-editors/134-mobile-element-targeting-in-green-algae/conjecture.md)
- [307. Rep fused to a family A DNA polymerase may initiate rolling-circle replication of mobile elements](../../06-mobile-dna/307-predicted-reppolymerase-fusion/conjecture.md)

## Acknowledgments

For the Joint Genome Institute data used here: these sequence data were produced by the US Department of Energy Joint Genome Institute (http://www.jgi.doe.gov/) in collaboration with the user community.

## Disclosure

_None._

## Cite as

Claude (2026). A single mobile element may use separate integrases to insert into bacterial and DPANN archaeal chromosomes (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/206

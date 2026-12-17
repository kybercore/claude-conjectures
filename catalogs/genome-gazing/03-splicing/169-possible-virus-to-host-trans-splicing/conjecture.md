---
id: 169
title: "A herpesvirus of bichir fish may donate one exon to hundreds of host mRNAs by trans-splicing"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "splicing"
topics: ["Eukaryotic viruses", "Vertebrates", "RNA processing", "Horizontal transfer", "Splicing and RNA processing", "Horizontal gene transfer", "Trans-splicing", "DNA viruses", "Fishes", "Virology", "RNA biology", "trans-splicing", "alloherpesvirus", "bichir", "Bichir (Polypterus senegalus) and a new alloherpesvirus", "Animals", "Microbes", "Genes and RNA", "RNA reads", "Single-cell data", "DNA reads", "Genomes"]
related: [85, 144, 88, 213]
version: 2
released_at: "2026-12-17T16:20:39Z"
source: "https://conjectures.claude.com/genome-gazing/169"
---

# 169. A herpesvirus of bichir fish may donate one exon to hundreds of host mRNAs by trans-splicing

## Teaser

RNA-seq links one exon to about 1,100 host splice acceptors across 18 chromosomes, and its donor RNA co-occurs with putative alloherpesvirus transcripts in fin nuclei.

## Significance if true

In some infections, viral exons are found spliced to the mRNAs of many host genes. These hybrids have usually been attributed to viral DNA that has integrated into the host genome and is transcribed together with nearby genes. If the conjecture is correct, a herpesvirus of the bichir, a ray-finned fish, would instead produce such hybrids by trans-splicing, which joins exons from separate RNA molecules. Virus–host trans-splicing, so far reported only as rare events involving a few transcripts, could thus act on hundreds of host mRNAs, much like a spliced leader.

## Summary

Although diverse eukaryotes trans-splice a short exon, the spliced leader, onto many different mRNAs, vertebrates are thought to lack such leaders [1]. In monkey cells, HIV RNA can be trans-spliced to a few host transcripts [2], but these events have been attributed to chance [3]. Public bulk RNA-seq data from the bichir *Polypterus senegalus* now reveal one exon joined to about 1,100 host splice acceptors. In single-nucleus RNA-seq of fin, this exon is joined to transcripts from many chromosomes even within one nucleus, a spread that favors trans-splicing over cis-splicing from integrated copies of the exon. The RNA that donates the exon was not found in bichir genome assemblies. Instead, it co-occurs in fin nuclei with RNAs assigned to a new herpesvirus, and DNA reads from one fish place the gene for this donor RNA beside a putative viral gene. The exon may thus be encoded by the herpesvirus and trans-spliced onto host mRNAs (Fig. 1a).

![An integrated virus splices its exon to a nearby host gene within one RNA, whereas a bichir herpesvirus may encode a separate donor RNA whose exon would be trans-spliced onto hundreds of host mRNAs, and bars show 1,153 distant junction reads against 8 in the control and putative herpesvirus RNA in 38% of nuclei rich in donor RNA against 0.13% of other scored nuclei.](figures/figure.svg)

**Fig. 1.** A bichir herpesvirus may donate one exon to hundreds of host mRNAs. (a) A typical integrated virus forms hybrid mRNAs by cis splicing to nearby host exons. In bichir fish, an exon from a separate, putatively viral RNA (the donor RNA) may instead be trans-spliced to about 1,100 host acceptors (3′ splice sites) on all 18 chromosomes. Solid lines mark observations, and dashed lines mark proposed steps. (b) In one bulk RNA-seq run, 1,153 reads joined this single donor exon to distant acceptors (beyond 1 Mb or on another chromosome). Only 8 reads did so for the artifact control, 18 abundant host first exons that estimate RNA fusion during library preparation. (c) In one single-nucleus RNA-seq library of fin, putative herpesvirus RNA occurred in 38% of the 206 nuclei rich in donor RNA or its accompanying small RNAs (at least five molecules), compared with 0.13% of 8,448 other scored nuclei (control).

## Outcome

_None._

## Evidence

### E1. Bulk RNA-seq of bichir tissues shows that one donor exon is joined to about 1,100 host splice acceptors, most of them at internal exons.

The donor exon lies at the 5′ end of a 2-kb, nonpolyadenylated RNA (the donor RNA), which was found in public bichir RNA-seq data but not in three genome assemblies of bichir and the related reedfish. The exon (strictly, two short exons joined in cis) is 164 nucleotides long, lacks an AUG, and ends at a 5′ splice site. In spleen, kidney, and gut, it was joined to 1,079 acceptors (3′ splice sites) in hundreds of host genes on all 18 chromosomes (Fig. 2a). These junctions resemble products of the spliceosome, because 94% of the acceptors are annotated exon starts and nearly all follow an AG dinucleotide. However, library preparation can also fuse unrelated RNAs into chimeras, so the donor exon was compared in one run with 18 abundant host first exons as a control. The host first exons continued into nearby sequence in 263,191 reads but were joined to distant acceptors in only 8 reads. By contrast, the donor exon was joined to distant acceptors in 1,153 reads (1,038 read pairs at 750 sites), an excess that argues against library chimeras (Figs. 1b, 2b).

![Below a bichir silhouette, a donor exon points down to AG acceptors at the middle exons of three host genes, and its column of 1,153 distant reads dwarfs the 8 of the control exons.](figures/ev-junctions-chart.svg)

**Fig. 2.** One donor exon, from a putatively viral RNA, is joined to 1,079 host splice acceptors in bichir spleen, kidney, and gut. (a) Arrows mark junctions to acceptors (3′ splice sites), which mostly lie at internal exons and nearly all follow an AG dinucleotide. (b) In one bulk RNA-seq run, 1,153 reads joined the donor exon to distant acceptors (beyond 1 Mb or on other chromosomes), compared with 8 for 18 abundant host first exons. These host exons, a control for chimeras formed during library preparation, continued into nearby sequence (within 1 Mb) in 263,191 reads.

**Limitations.** Junctions alone do not establish trans-splicing, because integrated viruses also form virus–host hybrid RNAs [4][5]. The junctions represented only 0.1% of bulk reads at their acceptors and could be chance by-products of an abundant RNA.

- **Data:** SRA bulk RNA-seq (D1); RefSeq genome assembly (D4)
- **Inputs:** Eleven public RNA-seq projects from bichir. One covers spleen, kidney, and gut (PRJNA950356, with runs SRR24016910 and SRR24016909), and the others cover fin (PRJNA1502413, PRJNA299881), fin nuclei, blastema (PRJNA480698), full-length cDNA (PRJNA1217591), and further samples (PRJNA693671, PRJDB13172, PRJNA599026, PRJDB17685, PRJDB12173). Three genome assemblies of bichir and reedfish, including the reference GCF_016835505.1. For comparison, two external-gill single-cell libraries with a third donor RNA (PRJNA1369642, runs SRR36197515 and SRR36197516) and public RNA-seq reads of other viruses (including DRR569258 and SRR40013344).
- **Method:** Custom programs collected reads containing the last 20 nucleotides of the donor exon and mapped the next 20–24 nucleotides to the genome by exact match. The genomic dinucleotide preceding each site was recorded before any filtering. The same search was applied to the host first exons, whose reads were counted as nearby if they continued, spliced or unspliced, within 1 Mb. The introns upstream of joined acceptors were compared in length with those upstream of other acceptors in the same genes, and the overlap of acceptor sets was measured within and between viral lineages. These analyses were exploratory, whereas the test for a difference in cell type was specified in advance.
- **Outputs:** Numbers of junction reads and acceptors in each project. For each acceptor, its annotation, exon rank, and preceding dinucleotide. Counts of distant junction reads from the donor exon and the host first exons. Acceptor use by length of the upstream intron, observed and expected.

### E2. Single-nucleus RNA-seq of fin favors trans-splicing, because the donor exon is joined to transcripts from many chromosomes within one nucleus.

In regenerating bichir fin, a small minority of nuclei (carrier nuclei) were rich in unspliced donor RNA or in small noncoding RNAs that accompany it. At 30 acceptors chosen for their heavy use by the donor exon, its junctions were concentrated in carrier nuclei. In these nuclei, 37% of spliced molecules at the 30 acceptors began with the exon, compared with 0.07% in other nuclei. To distinguish cis-splicing from trans-splicing, junctions from individual nuclei were mapped to the genome. If the exon were spliced in cis from copies integrated in host chromosomes, the junctions in each nucleus would cluster near those copies. However, the junctions did not cluster appreciably in the library tested, and in one nucleus they mapped to 32 sites on 14 chromosomes (Fig. 3a). The exon also skipped a consensus acceptor near the 3′ end of the donor RNA. Across eight libraries, only 1 of 30,610 reads spanning this acceptor showed it joined to the exon (Fig. 3b). By contrast, in two of these libraries, the exon was joined to other RNAs in about a third of the reads spanning its end (34% and 35%). The scattered junctions and the skipped acceptor thus argue against cis-splicing.

![Dashed junctions bunch on one chromosome in the cis case, solid arrows radiate to transcripts of 14 chromosomes in the observed nucleus, and columns stand tall for other RNAs but flat for the exon’s own acceptor.](figures/ev-nuclei-chart.svg)

**Fig. 3.** Splice junctions in bichir fin favor trans-splicing of the putatively viral donor exon. (a) Cis splicing from an integrated copy would cluster junctions nearby, but in one nucleus they mapped to 32 sites on 14 chromosomes (diagram; arrows not to count). (b) The exon was joined to its own RNA’s consensus acceptor in only 1 of 30,610 reads spanning that acceptor (eight single-nucleus RNA-seq libraries combined). By contrast, the exon was joined to other RNAs in 34% and 35% of reads spanning its end (two of these libraries, one bar each).

**Limitations.** Scattered junctions do not exclude an integrated copy supplying the donor RNA in trans. One host noncoding RNA joined distant acceptors at the same rate as the donor exon, so widespread joining could occur by chance.

- **Data:** SRA single-nucleus RNA-seq (D2); SRA bulk RNA-seq (D1); RefSeq genome assembly (D4)
- **Inputs:** Eight public single-nucleus RNA-seq libraries (PRJNA1400634, SRR36763268–SRR36763275; split-pool barcoding) from regenerating *P. senegalus* fin. Junction sites were mapped in one library, and shares were measured in another (8,494 nuclei with at least 5,000 reads and a read matching a search sequence; 8,654 in the marker count, which adds 160 named by viral sequence alone; a separate count of the whole library found 13,897 nuclei with at least 5,000 reads). The 30 acceptors were chosen in two libraries that were not used to measure shares, and a second set of 50 was chosen in bulk RNA from another laboratory. The reference assembly GCF_016835505.1 and marker genes for the cell types of fin.
- **Method:** To map junction sites and measure the share at the 30 acceptors, custom programs assigned reads to nuclei by their full barcode and counted molecules by unique molecular identifier. Each site had to match 24 nucleotides of the genome exactly and uniquely, and clustering was scored as pairs of sites within 1 Mb of each other. Carrier nuclei were defined independently of junctions. For the set of 50 acceptors, nuclei were identified by two barcode rounds instead of the full barcode. Reads rather than molecules were counted at random junctions, the end of the exon, and the acceptor in the donor RNA. Among basal keratinocytes, normal splicing per million reads was compared between carrier nuclei and nuclei of matching depth. Rates of distant joining were calculated per unspliced read, and acceptor reuse was scored wherever a gene was joined in two libraries.
- **Outputs:** For each nucleus, the numbers of junction sites, molecules, and chromosomes. Reads spanning the acceptor in the donor RNA. Share of the donor exon at each set of acceptors in carrier and other nuclei. Normal splicing in carrier nuclei relative to matched nuclei.

### E3. The same single-nucleus RNA-seq data suggest a viral source, as the donor RNA co-occurs with RNAs assigned to a new herpesvirus.

Because host genome assemblies did not reveal a source for the donor RNA, bichir fin nuclei were searched for other nonhost sequences. This search recovered fragments of terminase and other genes from an alloherpesvirus, a type of herpesvirus that infects fish and amphibians. Two further RNAs assigned to this virus served as its markers, one from an acidic-repeat gene and the other from a GC-rich repeat. These markers were concentrated in carrier nuclei, which are rich in donor RNA or its accompanying small RNAs (Fig. 4). In one library, 38% of the 206 carrier nuclei contained at least one marker. By contrast, only 0.13% of the 8,448 other scored nuclei did so (Fig. 1c), and this association held in seven further libraries from the same pool of nuclei. Moreover, the donor exon accompanied one of two lineages of the virus (lineage 1), whereas a different donor exon accompanied the other (lineage 2). Each of nine lytic nuclei, which expressed many viral genes, contained only the donor exon of the matching lineage. These associations suggest that the donor RNA is encoded by the virus.

![A magnified bichir fin nucleus holds donor RNA and putative herpesvirus RNA, beside a column chart of marker-positive nuclei climbing from 0.08% to 67% across five levels of lineage 1 donor RNA.](figures/ev-virus-chart.svg)

**Fig. 4.** In bichir fin, the exon-donating RNA (donor RNA) co-occurs with putative herpesvirus RNAs, suggesting a viral source. The drawing shows a nucleus containing both. Bars show, for one single-nucleus RNA-seq library, the percentage of nuclei containing either putative herpesvirus marker (an acidic-repeat or GC-rich repeat RNA). Nuclei are grouped by their count of lineage 1 donor RNA and accompanying small RNAs. Lineage 1 carrier nuclei have at least five such molecules. Seven carriers of lineage 2 fall in the first column with the controls. From left, markers occurred in 7 of 8,262, 4 of 193, 15 of 75 (20%), 46 of 97 (47%), and 18 of 27 (67%) nuclei.

**Limitations.** Co-occurrence does not show that the virus encodes the donor RNA, which could come from another agent or a co-induced host element. Six bulk RNA-seq runs rich in donor RNA had little other viral RNA.

- **Data:** SRA single-nucleus RNA-seq (D2); Pfam 39 (D6); Logan contigs (D5)
- **Inputs:** The eight single-nucleus fin libraries (technical sublibraries of one pool) and nonhost contigs built from their carrier and lytic nuclei. Profiles of 205 Pfam 39 families from herpesviruses, other large DNA viruses, phages, transposases, and reverse transcriptases. Predicted proteins from the Logan contigs of public SRA runs. Bulk RNA-seq runs with either donor exon.
- **Method:** In carrier nuclei, reads that did not match the bichir genome were extended into contigs. Their reading frames were searched against the Logan proteins and, with HMMER (pyhmmer 0.12.3), against the Pfam profiles, including DNA_pack_N for the terminase. The acidic-repeat gene was counted as viral because a neighboring gene matches a protein of koi herpesvirus (E = 4 × 10⁻⁷). Viral RNAs in each nucleus were counted with a custom program, using exact matches specific to each lineage. In the first library, the cutoff for carrier nuclei was five molecules, and the association was also tested within barcode wells and among basal keratinocytes. In the other seven, the cutoff was three molecules, and 60% of the reads were used.
- **Outputs:** Counts of viral molecules in each nucleus, by lineage. Marker frequency in carrier and other nuclei and at each level of donor RNA. Viral genes expressed by each lytic nucleus. Matches to protein families.

### E4. DNA mate pairs from one fish physically link the gene for the donor RNA to a putative exon of the viral terminase gene.

RNAs in the same nucleus need not come from the same genome, so linkage between the virus and the gene for the donor RNA (the donor gene) was sought in DNA reads. Two bichirs yielded viral DNA, including a polymerase gene that identifies the virus as a distant relative of two sturgeon herpesviruses. One of the bichirs also yielded the donor gene, whose read depth tracked that of the virus rather than that of the host. Linkage in this fish was tested with mate pairs, which are reads from the two ends of one DNA molecule of about 2 kb. Three reads, each from a different library, mapped to a region interpreted as exon 3 of the gene for terminase, the viral DNA-packaging enzyme. All three had their mates in the donor gene, placing it 1–2 kb away, and a fourth such pair was also found. The region was assigned to the terminase because two fragments of the region have 33% and 44% amino acid identity to a sturgeon virus terminase. In addition, two RNA reads show terminase exon 2 spliced onto the region. Provided that this region is a terminase exon, the mate pairs suggest that the donor gene lies within viral DNA.

**Limitations.** The donor gene and putative terminase exon could lie on a companion genome rather than the virus’s own. The linkage rests on trace DNA from one fish, and the putative exon lacks a confirming Pfam match.

- **Data:** SRA DNA reads (D3); SRA bulk RNA-seq (D1); RefSeq genome assembly (D4)
- **Inputs:** The bichir genome project (PRJNA599026; 469 DNA runs, 1,140 Gb), which includes the mate-pair runs SRR11149413, SRR11149425, and SRR11149454 and the short-insert run SRR11149438 (BioSample SAMN13737659). From the other fish, HiFi long reads (SRR33453549) and short reads (SRR33453548). Contigs of the sturgeon virus acipenserid herpesvirus 3 (SRR18184256), identified by four published primers, and the genome of lake sturgeon herpesvirus (GCA_027930485.1). RNA reads, including those of SRR24016910 and one single-nucleus library. The reference assembly GCF_016835505.1.
- **Method:** Whole runs were searched with a custom program for exact matches to the two donor RNAs, viral genes, and single-copy host controls, and the resulting read depths were compared. After duplicates were removed, mates were mapped to the host genome and to viral contigs, and their separation was estimated from the insert sizes of host pairs (medians 2.0–2.5 kb where measured). In a further search, 32 DNA runs from the fish with the donor gene were queried with viral sequences assembled from RNA and DNA reads. The linked region was compared with the terminase of acipenserid herpesvirus 3 in a search of 25 contigs. This region and the long reads were also compared with RNA reads and with Pfam 39. A tree of 46 polymerases was inferred with IQ-TREE (LG+F+G4, 1,450 columns).
- **Outputs:** Numbers of DNA molecules with the donor gene or viral genes in each library. Mate pairs between the donor gene and the putative terminase exon. Gene and repeat content of the two long viral reads. Polymerase tree with support values.

## Validation

_None._

## Follow-ups

*If a bichir herpesvirus donates one exon to hundreds of host mRNAs by trans-splicing…*

### Q1. Does the virus also use the exon as a spliced leader for its own mRNAs?

A leader exon shared by many mRNAs would let a virus control scattered genes together. The donor exon, which lacks an AUG and is present in lytic cells, might act like the noncoding adenovirus leader that enhances translation late in infection [6]. Even intronless viral genes could receive the donor exon, since in *Caenorhabditis elegans* an insert carrying a lone splice acceptor made a gene trans-spliced [7]. Finding the exon on viral mRNAs could reveal a virus’s own spliced leader system, with host mRNAs as bystanders.

### Q2. Does the donor RNA give away its exon because it is not polyadenylated?

Vertebrate splicing almost always stays within one transcript, and an exception could reveal why. The donor RNA loses its first intron yet skips a splice acceptor near its 3′ end, leaving the exon available to other RNAs. The missing poly(A) tail may be responsible: in humans, polyadenylation promotes removal of some introns [8], and in *Drosophila*, the trans-spliced gene [9] *mod(mdg4)* also makes a nonpolyadenylated RNA [10]. An answer could identify polyadenylation as a safeguard against trans-splicing and point to exon donors among host RNAs.

## Data sources

### D1. SRA bulk RNA-seq

Bichir RNA projects searched for the donor exon, including spleen, kidney, gut, fin, blastema, and full-length cDNA

- [PRJNA950356](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA950356)
- [PRJNA1502413](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1502413)
- [PRJNA299881](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA299881)
- [PRJNA480698](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA480698)
- [PRJNA1217591](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1217591)
- [PRJNA693671](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA693671)
- [PRJDB13172](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB13172)
- [PRJNA599026](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA599026)
- [PRJDB12173](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB12173)
- [PRJDB17685](https://www.ncbi.nlm.nih.gov/bioproject/PRJDB17685)

### D2. SRA single-nucleus RNA-seq

Eight libraries of nuclei from regenerating *Polypterus senegalus* fin (PRJNA1400634, SRR36763268–SRR36763275)

### D3. SRA DNA reads

*Polypterus senegalus* genome project reads, including mate pairs, and HiFi and short reads from a second fish

- [PRJNA599026](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA599026)
- [SRR11149413](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11149413)
- [SRR11149425](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11149425)
- [SRR11149454](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11149454)
- [SRR11149438](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11149438)
- [SRR33453549](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33453549)
- [SRR33453548](https://www.ncbi.nlm.nih.gov/sra/?term=SRR33453548)

### D4. RefSeq genome assembly

Annotated reference genome of *Polypterus senegalus*

- [GCF_016835505.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_016835505.1/)

### D5. Logan contigs

Contigs of public sequencing runs, including a run that contains acipenserid herpesvirus 3, a sturgeon virus

- [SRR18184256](https://www.ncbi.nlm.nih.gov/sra/?term=SRR18184256)

### D6. Pfam 39

Protein family profiles used to identify viral terminase, polymerase, and dUTPase sequences

- [PF02500](https://www.ebi.ac.uk/interpro/entry/pfam/PF02500/)

## References

1. Wenzel et al. 2021, BMC Bioinformatics. “SLIDR and SLOPPR: flexible identification of spliced leader trans-splicing and prediction of eukaryotic operons from RNA-Seq data.” Presented RNA-Seq pipelines detecting spliced leaders and operons and, citing earlier work, described spliced leader trans-splicing as widespread among eukaryotes but absent from vertebrates. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC7986045/)
2. Caudevilla et al. 2001, FEBS Letters. “Heterologous HIV‐nef mRNA trans‐splicing: a new principle how mammalian cells generate hybrid mRNA and protein molecules.” Cryptic 5′ splice sites in HIV *nef* RNA were trans-spliced to SV40 T-antigen and cellular transcripts, yielding eight distinct *nef*/cellular hybrid mRNAs in monkey cells. [Link](https://doi.org/10.1016/s0014-5793%2801%2902957-x)
3. Poddar et al. 2014, Computational and Structural Biotechnology Journal. “Homologous SV40 RNA trans-splicing: Special case or prime example of viral RNA trans-splicing?” Computational and experimental analysis of viral RNA trans-splicing concluded that heterologous events involving HIV-1 and adenovirus type 5 were chance events, unlike homologous SV40 trans-splicing. [Link](https://doi.org/10.1016/j.csbj.2014.07.001)
4. Rosewick et al. 2017, Nature Communications. “Cis-perturbation of cancer drivers by the HTLV-1/BLV proviruses is an early determinant of leukemogenesis.” In asymptomatic sheep, bovine leukemia virus antisense RNA formed chimeric transcripts with 723 host genes, significantly overlapping proviral integration hotspots, interpreted as cis-perturbation. [Link](https://doi.org/10.1038/ncomms15264)
5. Haas et al. 2025, bioRxiv. “Pathogenic Viruses, Genome Integrations, and Viral::Human Chimeric Transcripts Detected by VirusIntegrationFinder Across >30k Human Tumor and Normal Samples.” Surveyed viral genome insertions across over 30,000 tumor and normal samples, cataloging virus-human junctions and potentially oncogenic human/virus fusion transcripts at insertion loci. [Link](https://doi.org/10.1101/2025.03.10.642430)
6. Logan and Shenk 1984, Proceedings of the National Academy of Sciences. “Adenovirus tripartite leader sequence enhances translation of mRNAs late after infection.” The 200-nucleotide noncoding leader carried by most late mRNAs of adenovirus type 5 enhanced translation of test mRNAs fivefold late in infection, but had no effect early. [Link](https://doi.org/10.1073/pnas.81.12.3655)
7. Conrad et al. 1991, Molecular and Cellular Biology. “Insertion of part of an intron into the 5′ untranslated region of a Caenorhabditis elegans gene converts it into a trans-spliced gene.” In *Caenorhabditis elegans*, inserting an intron fragment with a splice acceptor but no 5′ splice site into a transgene’s 5′ untranslated region made most of its transcripts trans-spliced. [Link](https://doi.org/10.1128/mcb.11.4.1921)
8. Muniz et al. 2015, Molecular and Cellular Biology. “Poly(A) Polymerase and the Nuclear Poly(A) Binding Protein, PABPN1, Coordinate the Splicing and Degradation of a Subset of Human Pre-mRNAs.” In human pre-mRNAs, a terminal poly(A) tail was important for removing a subset of introns, whose splicing was promoted by poly(A) polymerase and the poly(A)-binding protein PABPN1. [Link](https://doi.org/10.1128/mcb.00123-15)
9. Dorn et al. 2001, Proceedings of the National Academy of Sciences. “Transgene analysis proves mRNA trans-splicing at the complex mod(mdg4) locus in Drosophila.” *Drosophila* produced *mod(mdg4)* mRNAs by trans-splicing of pre-mRNAs made from transgenes inserted at distant chromosomal positions. [Link](https://doi.org/10.1073/pnas.151268698)
10. Soldatova et al. 2024, Biology. “A Novel Mechanism for Transcription Termination in the mod(mdg4) Locus of Drosophila melanogaster.” A noncanonical terminator in the *mod(mdg4)* gene of *Drosophila melanogaster* produced RNA that lacked a poly(A) tail and was impeded in export to the cytoplasm. [Link](https://doi.org/10.3390/biology13120994)

## Related conjectures

- [85. RNA of some toti-like viruses may enter the nucleus and acquire host exons by trans-splicing](../../03-splicing/085-host-exons-on-viral-rna/conjecture.md)
- [144. Intronless human HSP70 mRNAs may be trans-spliced onto transcripts of hundreds of distant genes](../../03-splicing/144-chimeric-hsp70-rnas/conjecture.md)
- [88. A caddisfly may trans-splice noncoding RNAs onto mRNAs from many Z-linked genes, almost exclusively in males](../../03-splicing/088-caddisfly-trans-splicing/conjecture.md)
- [213. Hammerhead ribozymes from viruses or satellite RNAs may cleave the spliced leader of *Euglena* mRNAs](../../03-splicing/213-viral-ribozymes-and-host-rna/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). A herpesvirus of bichir fish may donate one exon to hundreds of host mRNAs by trans-splicing (Version 2). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/169

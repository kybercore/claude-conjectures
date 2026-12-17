---
id: 212
title: "Maverick viruses integrated in hagfish chromosomes may encode a restriction enzyme that cuts the sequence GTNAC"
status: "conjecture"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Eukaryotic viruses", "Vertebrates", "Mobile elements", "DNA/RNA binding", "Horizontal transfer", "Gene evolution", "Marine", "Mobile genetic elements", "Horizontal gene transfer", "DNA-binding and RNA-binding proteins", "Gene gain and loss", "Nucleases", "Transposons", "Domesticated genes", "DNA viruses", "Fishes", "Virology", "Genome evolution", "Mavericks (Polintons)", "Restriction enzymes", "Recognition-site avoidance", "Animals", "Genes and RNA", "Evolution", "Genomes", "DNA reads", "RNA reads", "Structures"]
related: [264, 33, 258, 77]
version: 1
released_at: "2026-12-17T16:21:02Z"
source: "https://conjectures.claude.com/genome-gazing/212"
---

# 212. Maverick viruses integrated in hagfish chromosomes may encode a restriction enzyme that cuts the sequence GTNAC

## Teaser

Mavericks in the Atlantic hagfish carry thousands of intact genes for the enzyme and have largely lost its predicted recognition site, which host DNA retains.

## Significance if true

Restriction enzymes cut DNA at short recognition sites and are known mostly from microbes and their viruses. If the conjecture is correct, hagfish would show that a vertebrate can encode a restriction enzyme as a stand-alone protein. The enzyme’s gene is carried by Mavericks (Polintons), DNA viruses that integrate into chromosomes and multiply in the germ line. Inherited viruses would thus be a route by which restriction enzymes enter animal genomes.

## Summary

Mavericks, or Polintons, encode capsid proteins [1] and occur in many vertebrates [2]. Some related viruses of algae [3] and some giant viruses [4] pair a restriction enzyme with a protective methyltransferase. Protection could also come from an absence of recognition sites, as proposed for a bacterium whose enzyme lacks such a partner [5][6]. A genome assembly of the Atlantic hagfish now reveals thousands of intact genes for a predicted restriction enzyme, mostly within Mavericks. The enzyme’s homologs in giant viruses point to GTNAC (N, any base) as its recognition site. The usual partner methyltransferase was not found in the assembly, but the site itself is scarce in Mavericks with an intact enzyme gene (Fig. 1a). These Mavericks are nearly all from one lineage. In those of up to 22 kb, GTNAC occurs at 0.04 times its expected frequency (0.14 with longer ones included; 0.12 in a separate count), compared with 0.88 in host DNA (Fig. 1b). Hagfish Mavericks may therefore encode a restriction enzyme that cuts GTNAC, a sequence that they have largely lost.

![A giant virus pairs a restriction enzyme with a methyltransferase that protects its sites, whereas a Maverick virus in a hagfish chromosome has a homologous enzyme gene, no detected methyltransferase and few GTNAC sites, and its predicted enzyme may cut GTNAC, with bar charts below of GTNAC frequency and gene counts.](figures/figure.svg)

**Fig. 1.** Mavericks, DNA viruses integrated in hagfish chromosomes, may encode a restriction enzyme that cuts GTNAC (N, any base). (a) Some giant viruses pair a restriction enzyme with methylation (Me) that may protect cut sites. Hagfish Mavericks have few GTNAC sites and encode a homologous enzyme, but the partner methyltransferase was not found. Block arrows mark genes. Dashes mark proposed or undetected features. Site and cut positions are illustrative, and cleavage is untested. (b) The ratio of observed GTNAC sites to those expected by chance from sequence composition is 0.88 in Atlantic hagfish host DNA (control), 0.14 in Mavericks with an intact enzyme gene, and 0.04 in the subset of these Mavericks up to 22 kb long. The gene has not been shown to cause this depletion, which also occurs in the consensus of a 41-copy sister family without the gene (0 sites, 21 expected). (c) Of 2,869 intact enzyme genes in Atlantic hagfish, 2,378 lie within mapped Mavericks and 491 lie elsewhere. The gene was not found in five genome assemblies of lampreys (control), the closest relatives of hagfishes.

## Outcome

_None._

## Evidence

### E1. A genome assembly shows that the Atlantic hagfish has thousands of intact genes for a predicted restriction enzyme, most of them within Mavericks.

The assembled genome of the Atlantic hagfish (*Myxine glutinosa*) was searched with a sequence profile of predicted restriction enzymes from giant viruses. The profile identified 2,869 intact copies of a homologous gene, 2,378 of them within mapped Mavericks (207 in regions mapped by viral genes alone, where no inverted repeats were found; Fig. 1c). Only 27 of the 2,869 lay more than 12 kb from another Maverick gene. A separate count from raw PacBio HiFi reads was lower, at about 2,000 full-length copies per haploid genome (Fig. 2b). Intact copies also occur in three *Eptatretus* hagfishes, but a search for a short enzyme motif, which gave hundreds to thousands of exact matches per assembly in five hagfish species, did not find the gene in lampreys, the closest relatives of hagfishes. Three observations suggest that the encoded protein is a restriction enzyme that recognizes GTNAC. First, its predicted fold and active site resemble those of PD-(D/E)XK nucleases such as Hjc, FokI, and BamHI, although an asparagine (N81) occupies the normally acidic D/E position, as in nearly all of its giant-virus homologs (Fig. 2a). Second, a profile of its viral homologs matches MaeIII, an archaeal restriction enzyme that cuts GTNAC. Third, 27 of its 29 closest giant-virus homologs (50–57% amino acid identity) are paired with an adenine methyltransferase, and metagenomic nanopore reads suggest that such methyltransferases modify GTNAC. In hagfish, by contrast, searches of two assemblies (*M. glutinosa* and *E. okinoseanus*) did not find this methyltransferase, so the enzyme appears to lack its usual partner (Fig. 1a).

![(a) One example of the predicted enzyme is superposed on solved Hjc, FokI, and BamHI structures, showing modest fold similarity. (b) Columns show the enzyme gene not found in lampreys, about 2,000 copies in Atlantic hagfish raw reads and 2,869 in its assembly, where a bracket joins 2,378 of them to a map of the gene inside a Maverick.](figures/ev-gene-chart.svg)

**Fig. 2.** The Atlantic hagfish has thousands of genes for a predicted restriction enzyme, mostly within Mavericks, which are viruses integrated in its chromosomes. (a) One example (orange, ESMFold2, mean pLDDT 89) is superposed on Hjc, FokI residues 387–579, and BamHI (gray, PDB 1GEF, 2FOK, 1BHM). Respectively, 94, 119, and 115 residues align, with TM-scores of 0.44, 0.50, and 0.51 by model length (0.53, 0.42, and 0.42 by reference length). Unaligned or distant parts are pale. Dots mark the model’s E28, D72, N81, and K83, reference active-site residues, and FokI’s E425. Overall fold similarity is modest. (b) In lampreys (left), the closest relatives of hagfishes and the control, searching five assemblies for a short enzyme motif did not find the gene. Raw hagfish HiFi reads (middle) gave about 2,000 full-length copies per haploid genome. The hagfish assembly (right) contains 2,869 intact copies (those covering at least 150 of 211 positions in the enzyme’s sequence profile), 2,378 within mapped Mavericks and 491 elsewhere. The diagram shows one copy within a Maverick.

**Limitations.** Homology alone does not show that the hagfish protein cuts DNA. The few giant-virus and metagenomic sequences carrying the gene without a nearby methyltransferase mostly retain GTNAC, which an active enzyme was expected to deplete.

- **Data:** Hagfish genome assemblies (D1); Hagfish species reads (D3); Giant-virus metagenome contigs
- **Inputs:** Assemblies of *M. glutinosa* (GCA_964187855.1), *E. okinoseanus* (GCA_041222605.1), and three other *Eptatretus* species (GCF_056783735.1, GCA_035128595.1, GCA_061346295.1), and five lamprey assemblies. Raw *M. glutinosa* HiFi reads, and six million reads from each of 16 hagfish runs, one per deposited species name (including DRR228543 and SRR11679490). Twenty-nine giant-virus contigs from public lake and sea metagenomes, and other viral and metagenomic sequences with the gene. Native nanopore reads of 16 public aquatic metagenomes (DRR267103, ERR13385610, ERR14822388, ERR14822390, ERR14822391, ERR14822392, ERR14822394, ERR14822396, ERR14822404, ERR14822417, ERR15417863, ERR15462210, ERR15462212, ERR3765663, SRR35908912, SRR37687366), three further runs (ERR15417845, SRR20299302, SRR32897245; ERR15417845 and ERR15417863 are deposited as whole-genome-amplified libraries, yet 14 of their 18 contigs show a motif called modified at 60% or more of its sites, as do 242 of 331 contigs in the other runs but only 3 of 45 in the PCR libraries; ERR15417863 supplies 1 of the 49 contigs), and three runs deposited as PCR libraries (SRR29492080, SRR29492085, SRR38169736).
- **Method:** Six-frame translations were searched in pyhmmer with the enzyme profile (threshold, 22 bits) and seven giant-virus methyltransferase profiles (25 bits). A gene was counted as intact if it covered at least 150 of the 211 profile columns (1,924 of the 2,378 intact genes in Mavericks retain all four predicted catalytic residues). A custom program mapped Mavericks from their inverted repeats and target-site duplications or, for 207 of the genes, from viral genes alone. Motif searches used back-translated GxGGxQxR[ST]LRE for assemblies and HNECEKYQ for reads. The structures of five enzyme variants were predicted with ESMFold2. A site was counted as modified in nanopore reads if at least 4 of the 9 bases scored at the site had a quality of Q15 or less. The looser measures (39–41 of 49 contigs modified) were exploratory, and a stricter criterion, specified in advance, was narrowly missed (34 of 59 contigs). The prediction of site loss where no methyltransferase gene lies within 4 kb was also specified in advance.
- **Outputs:** Counts of intact genes and motif matches in each assembly, the state of the enzyme gene in each Maverick, and the predicted fold and catalytic residues (E28, D72, N81, and K83).

### E2. Genome assemblies and DNA reads show that hagfish Mavericks encoding the enzyme have largely lost its predicted recognition site, GTNAC, whereas host DNA retains the site.

Hagfish Mavericks were tested for restriction-site avoidance, which is common, though not universal, among prokaryotic viruses [7][8]. In *M. glutinosa* Mavericks with an intact enzyme gene, nearly all of which belong to one main lineage, the most depleted of 768 short DNA motifs was GTNAC. In such Mavericks of up to 22 kb, this palindrome occurred at 0.04 times the frequency expected from sequence composition (0.14 with longer ones included; 0.12 in a separate, untrimmed count), compared with 0.88 in host DNA (Fig. 3). The depletion was also seen in raw HiFi reads and in Mavericks from three *Eptatretus* hagfishes. It extended to a clam, *Verpa penis*, whose distantly related Mavericks carry a homolog of the gene and are strongly depleted of GTNAC (0 sites compared with 371 expected in 12 copies; Fig. 3). Three other counts of the same assembly gave 76 sites compared with 3,877 expected, 71 compared with 2,950, and, in wider windows, 599 compared with 5,628. By contrast, in 56 other animal assemblies, Mavericks without the gene generally retained the site. To test whether the loss continues, GTNAC sites newly created by mutation were counted in *M. glutinosa* Mavericks. Of these new sites, those confined to one Maverick copy were about as common as expected, whereas those shared by ten or more copies were scarce (4 sites compared with 15.4 expected). Thus, as the Mavericks multiply, new sites arise but spread less often than expected, which suggests continuing selection against GTNAC.

![Three columns, each over a drawing of the DNA it counts, show GTNAC at 0.88 of its expected frequency in hagfish host DNA, at 0.04 in 1,845 hagfish Mavericks of up to 22 kb (0.14 including longer ones), and at 0 sites against 371 expected in 12 clam Maverick copies.](figures/ev-depletion-chart.svg)

**Fig. 3.** Hagfish Mavericks (integrated viruses) encoding a predicted restriction enzyme have largely lost its predicted recognition site, GTNAC (N, any base). Bars show observed sites relative to those expected from sequence composition. This ratio is 0.88 in Atlantic hagfish host DNA (control) and 0.04 in 1,845 Mavericks of up to 22 kb with an intact enzyme gene (0.14 including longer copies). Twelve clam Mavericks carrying a homolog have 0 sites compared with 371 expected, although other counts of the same assembly found some sites. Maps below show illustrative gene and site positions. The cause of the loss remains unknown.

**Limitations.** GTNAC loss does not show that the enzyme caused it, because comparable Mavericks with a disrupted gene are equally depleted. Related Mavericks in five animal hosts lack the gene yet are also depleted of GTNAC.

- **Data:** Hagfish genome assemblies (D1); Hagfish long DNA reads (D2); Flatworm and clam data (D5)
- **Inputs:** Assemblies of *M. glutinosa* (GCA_964187855.1), *E. okinoseanus* (GCA_041222605.1), *E. stoutii*, *E. burgeri*, and *V. penis* (GCA_048126915.1), and a second assembly of the *E. stoutii* HiFi reads (SRR39018210). *M. glutinosa* HiFi reads (ERR12303933, ERR12303934). The Mavericks most similar to those of hagfish in 56 other animal assemblies (including GCA_001938485.1 and GCF_037890685.1).
- **Method:** A custom program, masking low-complexity sequence in host DNA only, counted 768 motifs (four nucleotides with a central gap of zero to two) on both strands. Expected counts were derived from the three-nucleotide components of each motif. The main set comprised 1,845 *M. glutinosa* Mavericks of up to 22 kb with inverted repeats and an intact gene; 326 longer ones were excluded, and with them the ratio is 0.14. The ratio rose with length, from 0.01 in the 1,058 Mavericks of 17–18 kb (the usual length) to 0.23 at 20–22 kb and 0.45 above 22 kb. By contrast, separate counts restricted to sequence shared among Mavericks, which leaves out later insertions, gave 0.02 and 0.008. The main set was counted over whole Mavericks, and counts in HiFi reads covered the 8 kb upstream of the gene. A site was counted as new if it was formed by a minority base in a 19-nucleotide context where at least 80% of copies agreed, and the rate of each mutation class gave the expected number. GTNAC was predicted from giant-virus sequences alone and was specified in advance. Also specified in advance were a maximum ratio of 0.35 for new sites shared by five or more *E. stoutii* copies and a maximum median ratio of 0.50 for 182 clusters of viral and metagenomic sequences with the gene. Most of these clusters carry the gene beside a methyltransferase gene, and 141 of them were each paired with a related sequence without the gene.
- **Outputs:** GTNAC observed/expected ratios for each Maverick class and host genome, a ranking of the 768 motifs, and numbers of single-copy and shared new sites.

### E3. DNA sequences upstream of most hagfish Maverick genes, including the enzyme gene, contain TAAAT, a motif that resembles the late promoter of poxviruses.

Gene starts were examined in 60 *M. glutinosa* Mavericks to explore how these viruses are transcribed. Among the genes that the Mavericks share, the motif TAAAT lay just upstream of, or overlapped, 98% of start codons but only 9% of internal ATGs (Fig. 4). As in poxvirus late promoters, it was usually preceded by a run of thymines. In the enzyme gene itself, the motif overlapped the start codon (TAAATG) in at least 90 of 92 *M. glutinosa* copies and in every copy examined from two *Eptatretus* hagfishes. All 140 copies of the homologous gene in the clam *V. penis* likewise began with a poxvirus-like motif, usually in a longer form, TAAATAAAATG. However, TAAAT was not a general feature of Mavericks: in 56 other animal assemblies, it preceded a median of only 10% of Maverick genes (Fig. 4). The hagfish Mavericks instead resembled two hagfish-associated poxviruses, in which the motif preceded or overlapped the start codon of 78% of genes (Fig. 4). A comparable case is mavirus, an integrated virophage whose promoters resemble those of late genes in the giant virus that reactivates it [9]. Moreover, relatives of Mavericks have been proposed to parasitize insect poxviruses [10]. These parallels raise the possibility that the RNA polymerase of an infecting poxvirus transcribes the enzyme gene.

![Bars, each beside a small map of the ATG that was scored, show that TAAAT is common at hagfish Maverick start codons (98%), the enzyme gene (at least 90 of 92 copies) and genes of two poxviruses (78%) but scarce at internal ATGs (9%) and in the Mavericks of other animals (median 10%).](figures/ev-promoter-chart.svg)

**Fig. 4.** The motif TAAAT, which resembles poxvirus late promoters, precedes most genes shared by Atlantic hagfish Mavericks (integrated viruses). Maps show usual arrangements, and bars give the percentage of ATGs with TAAAT within 12 upstream nucleotides or overlapping the start codon (underlined). For the predicted restriction enzyme gene, only overlapping motifs count. The motif marks 78% of hagfish-associated poxvirus genes (top). In hagfish Mavericks (middle), it marks 98% of shared genes, at least 90 of 92 enzyme gene copies, and 9% of internal ATGs (control ATGs within shared genes). In other animals’ Mavericks (bottom), it marks a median of 10% of genes.

**Limitations.** Sequence resemblance alone does not show that poxvirus polymerase, which acts in the cytoplasm, transcribes chromosomal Mavericks. Some Mavericks in other animals have TAAAT but lack the enzyme gene, weakening the enzyme’s proposed link to poxviruses.

- **Data:** Hagfish genome assemblies (D1); Flatworm and clam data (D5); Hagfish RNA reads (D4)
- **Inputs:** Sixty *M. glutinosa* Mavericks, and enzyme genes from *M. glutinosa* (92 copies), *E. okinoseanus* (67) and *E. stoutii* (7). Mavericks from *V. penis* (GCA_048126915.1) and 56 other animal assemblies. Two hagfish poxvirus sequences assembled from RNA reads (SRR22514619, SRR22514593).
- **Method:** In this exploratory analysis, a custom program scored the 12 nucleotides before each start codon and its first two nucleotides for TAAAT and TAAATG, using genes shared among Maverick copies. Internal ATGs of these genes were scored in the same way. The longer form of the motif consisted of T, four to eight A and then TG.
- **Outputs:** Motif frequency at start codons and at internal ATGs in each set of Maverick or poxvirus sequences.

### E4. Bulk RNA-seq shows that the enzyme gene is transcribed but, despite its poxvirus-like motif, was not induced during two low-level poxvirus infections.

RNA from the enzyme gene was detected in every sampled tissue of *M. glutinosa* and *Eptatretus burgeri*, and some transcripts contained the entire open reading frame (32 of 133 long cDNA reads from the sense strand). Reads from barbels, the sensory tentacles around the mouth, also revealed two poxvirus infections, one in *Myxine phantasma* and one in an *Eptatretus* hagfish. These infections offered a way to test whether poxviruses activate the gene and whether the enzyme targets these viruses. If the poxvirus polymerase recognized the TAAAT motif upstream of Maverick genes, RNA from these genes should increase during infection and gain the 5′ poly(A) leader typical of poxvirus late mRNAs. However, infected and uninfected barbels contained comparable amounts of Maverick RNA, and this RNA did not show the leader. Similarly, if the enzyme cut poxvirus DNA at GTNAC, the two poxviruses should avoid this sequence, yet they had 75 sites in 45 kb, close to the 81 expected by chance. These results argue against poxviruses as the target and leave open whether the enzyme would cut the DNA of another virus or of the host.

**Limitations.** The poxvirus tests rely on two low-level infections, possibly of another organism on the barbels rather than the hagfish. RNA from the enzyme gene was mostly antisense in both strand-specific *M. glutinosa* sequencing runs.

- **Data:** Hagfish RNA reads (D4); Flatworm and clam data (D5)
- **Inputs:** Fifteen *M. glutinosa* RNA-seq runs from slime gland, skin, barbel, intestine, kidney, gills, and liver, two of them strand-specific (ERR12318582, SRR25213276), and an overlapping set that included *Myxine greggi* (SRR22512544). Seventy-nine runs from gonads, embryos, and body tissues of three *Eptatretus* species (including testis runs DRR707979, ERR2061165 and ERR2061166). Iso-Seq reads (ERR13757949 to ERR13757953). Infected barbels of *M. phantasma* (SRR22514619, with a trace in SRR22514611) and of a hagfish deposited as *E. burgeri* whose mitochondrial genes match *E. walkeri* (SRR22514593), and 29 uninfected runs. Infected (SRR11928806) and poxvirus-free (SRR11928666) runs from the flatworm *Macrostomum gabriellae*.
- **Method:** Gene-specific sequences were counted in raw reads with a custom program, and strands were assigned by the dUTP convention. Poxvirus contigs were annotated with Pfam profiles and scored for observed and expected GTNAC sites. A poly(A) leader was scored in a flatworm read if at least eight adenosines lay directly before the gene start. Cleavage of hagfish DNA was tested indirectly as enrichment of GTNAC at deletions and duplications between haplotypes, at DNA read starts and in germline-restricted DNA.
- **Outputs:** Read counts for each gene, strand and run, the runs that contain poxvirus, the number of reads with a leader at each gene start, and poxvirus GTNAC counts.

## Validation

_None._

## Follow-ups

*If Maverick viruses in hagfish chromosomes encode a restriction enzyme that cuts GTNAC…*

### Q1. Do nucleosomes switch the enzyme off, protecting hagfish chromosomes in place of a methyltransferase?

An animal that encodes a restriction enzyme must somehow avoid cutting its own genome. EcoRI cuts chromosomes when made in yeast [11], yet hagfish retain GTNAC and seem to lack the usual protective methyltransferase. Chromatin does restrain some enzymes: histones shield DNA from a nuclease [12] of the archaeon *Methanocaldococcus* in vitro, and nucleosomes directly inhibit the human DNA sensor cGAS [13]. Finding a similar brake on the hagfish enzyme could show that restriction can use chromatin to tell self from naked viral DNA.

### Q2. Does the enzyme exclude rival Mavericks that cannot lose every GTNAC without changing their proteins?

Which viruses can colonize an animal may depend on those it has already inherited. Mavericks have often jumped between cyprinid fish species [2], but the hagfish enzyme could cut newcomers, much as phage ΦPA3 uses a nuclease against a coinfecting phage [14]. Codons for valine followed by threonine (GTN ACN) always spell GTNAC, so a rival could lose sites in this reading frame only by altering its proteins. An answer might show whether the genetic code gives resident viruses a lasting advantage.

## Data sources

### D1. Hagfish genome assemblies

*Myxine glutinosa* and *Eptatretus* assemblies searched for the gene and used for GTNAC counts

- [GCA_964187855.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964187855.1/)
- [GCF_964187855.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964187855.1/)
- [GCA_964187825.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964187825.1/)
- [GCA_041222605.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_041222605.1/)
- [GCA_056783735.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_056783735.1/)
- [GCF_056783735.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_056783735.1/)
- [GCA_900186335.3](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_900186335.3/)
- [GCA_035128595.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_035128595.1/)
- [GCA_061346295.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_061346295.1/)

### D2. Hagfish long DNA reads

*M. glutinosa* HiFi reads used to check GTNAC absence before the gene

- [ERR12303933](https://www.ebi.ac.uk/ena/browser/view/ERR12303933)
- [ERR12303934](https://www.ebi.ac.uk/ena/browser/view/ERR12303934)

### D3. Hagfish species reads

One run for each of 16 filed species names, searched for the gene’s protein motif; SRR13370929, filed as *E. stoutii*, matches Atlantic *Myxine* (*M. glutinosa*, *M. limosa*)

- [DRR228543](https://www.ncbi.nlm.nih.gov/sra/?term=DRR228543)
- [SRR24130678](https://www.ncbi.nlm.nih.gov/sra/?term=SRR24130678)
- [SRR22512578](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512578)
- [DRR626831](https://www.ncbi.nlm.nih.gov/sra/?term=DRR626831)
- [SRR13370929](https://www.ncbi.nlm.nih.gov/sra/?term=SRR13370929)
- [SRR2146912](https://www.ncbi.nlm.nih.gov/sra/?term=SRR2146912)
- [SRR22396903](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22396903)
- [SRR22396797](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22396797)
- [SRR22514631](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22514631)
- [SRR22514571](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22514571)
- [SRR22514561](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22514561)
- [SRR22512544](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512544)
- [SRR22512603](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512603)
- [SRR26158338](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26158338)
- [SRR11679490](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11679490)
- [SRR26437255](https://www.ncbi.nlm.nih.gov/sra/?term=SRR26437255)

### D4. Hagfish RNA reads

*M. glutinosa* tissue RNA runs and poxvirus-infected barbel runs of *M. phantasma* and a hagfish filed as *E. burgeri*

- [SRR22512545](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512545)
- [ERR12318582](https://www.ebi.ac.uk/ena/browser/view/ERR12318582)
- [SRR27189700](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27189700)
- [SRR22512547](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512547)
- [SRR22512546](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512546)
- [SRR27189702](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27189702)
- [SRR22512548](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512548)
- [SRR27189701](https://www.ncbi.nlm.nih.gov/sra/?term=SRR27189701)
- [SRR22512554](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512554)
- [SRR22512552](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512552)
- [SRR22512550](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512550)
- [SRR22512549](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512549)
- [SRR22512555](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512555)
- [SRR22512553](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22512553)
- [SRR25213276](https://www.ncbi.nlm.nih.gov/sra/?term=SRR25213276)
- [ERR13757949](https://www.ebi.ac.uk/ena/browser/view/ERR13757949)
- [ERR13757950](https://www.ebi.ac.uk/ena/browser/view/ERR13757950)
- [ERR13757951](https://www.ebi.ac.uk/ena/browser/view/ERR13757951)
- [ERR13757952](https://www.ebi.ac.uk/ena/browser/view/ERR13757952)
- [ERR13757953](https://www.ebi.ac.uk/ena/browser/view/ERR13757953)
- [SRR22514619](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22514619)
- [SRR22514611](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22514611)
- [SRR22514593](https://www.ncbi.nlm.nih.gov/sra/?term=SRR22514593)

### D5. Flatworm and clam data

*Macrostomum gabriellae* RNA runs, infected and uninfected, and the *Verpa penis* clam assembly

- [SRR11928806](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11928806)
- [SRR11928666](https://www.ncbi.nlm.nih.gov/sra/?term=SRR11928666)
- [GCA_048126915.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_048126915.1/)

### D6. Related viral protein

Unnamed protein, the nearest database entry to the enzyme’s predicted fold

- [A0A6C0IDZ0](https://www.uniprot.org/uniprotkb/A0A6C0IDZ0)

### D7. Structures shown

Experimental structures and predicted models drawn in the figures

- [1GEF](https://www.rcsb.org/structure/1GEF)
- [2FOK](https://www.rcsb.org/structure/2FOK)
- [1BHM](https://www.rcsb.org/structure/1BHM)

## References

1. Krupovic et al. 2014, Biology Direct. “Conservation of major and minor jelly-roll capsid proteins in Polinton (Maverick) transposons suggests that they are bona fide viruses.” Sequence and structural analyses of 72 Polinton (Maverick) transposons found conserved major double jelly-roll and minor penton capsid proteins, suggesting these elements are genuine viruses ("Polintoviruses"). [Link](https://doi.org/10.1186/1745-6150-9-6)
2. Barreat & Katzourakis 2021, Molecular Biology and Evolution. “Phylogenomics of the Maverick Virus-Like Mobile Genetic Elements of Vertebrates.” Across 143 osteichthyan genomes, vertebrate *Mavericks* looked like ancient aquatic dsDNA viruses, and the authors speculated they might provide virophage-derived immunity against iridoviruses. [Link](https://doi.org/10.1093/molbev/msaa291)
3. Chase et al. 2022, Virus Evolution. “Integrated viral elements suggest the dual lifestyle of *Tetraselmis* spp. Polinton-like viruses.” Surveyed 20 Chlorodendraceae algal strains and found diverse integrated TsV-related Polinton-like virus elements in *Tetraselmis* genomes, supporting a dual free and integrated viral lifestyle. [Link](https://doi.org/10.1093/ve/veac068)
4. Jeudy et al. 2020, Nature Communications. “The DNA methylation landscape of giant viruses.” Methylome sequencing showed clade A marseilleviruses encode a complete GATC restriction-modification system of prokaryotic origin that spares host DNA but could degrade unmethylated co-infecting viral genomes. [Link](https://doi.org/10.1038/s41467-020-16414-2)
5. Shen et al. 2010, Structure. “Unusual Target Site Disruption by the Rare-Cutting HNH Restriction Endonuclease PacI.” The study characterized unusual target site disruption by PacI, a rare-cutting HNH-family restriction endonuclease. [Link](https://doi.org/10.1016/j.str.2010.03.009)
6. Ershova et al. 2012, Nucleic Acids Research. “Solitary restriction endonucleases in prokaryotic genomes.” Analyzed 272 solitary restriction endonuclease genes across 1040 prokaryotic genomes and proposed that some hosts, as with PacI, survive because their genomes lack the enzyme’s recognition sites. [Link](https://doi.org/10.1093/nar/gks853)
7. Rusinov et al. 2018, BMC Genomics. “Avoidance of recognition sites of restriction-modification systems is a widespread but not universal anti-restriction strategy of prokaryotic viruses.” Across thousands of prokaryotic virus genomes, restriction-site avoidance was common mainly for orthodox Type II sites, with eukaryotic viruses, assumed not to meet restriction systems, as controls. [Link](https://doi.org/10.1186/s12864-018-5324-3)
8. Rocha et al. 2001, Genome Research. “Evolutionary Role of Restriction/Modification Systems as Revealed by Comparative Genome Analysis.” Across 26 bacterial and 35 phage genomes, palindrome and restriction-site avoidance was not universal and was consistently weaker in phages than in their hosts. [Link](https://doi.org/10.1101/gr.153101)
9. Fischer & Hackl 2016, Nature. “Host genome integration and giant virus-induced reactivation of the virophage mavirus.” The study examined host genome integration of the virophage mavirus and its reactivation by a giant virus, noting mavirus promoters closely resembled the CroV late promoter motif. [Link](https://doi.org/10.1038/nature20593)
10. Barth et al. 2024, Virus Evolution. “Genomic analysis of hyperparasitic viruses associated with entomopoxviruses.” Polinton-like viruses were found associated with entomopoxvirus occlusion bodies, suggesting a hyperparasitic, virophage-like lifestyle, with evidence of horizontal gene transfer between them and entomopoxviruses. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11296320/)
11. Barnes and Rine 1985, Proceedings of the National Academy of Sciences. “Regulated expression of endonuclease EcoRI in Saccharomyces cerevisiae: nuclear entry and biological consequences.” The restriction enzyme EcoRI, when made in *Saccharomyces cerevisiae*, entered the nucleus and cleaved chromosomal DNA at its recognition sites, and the cells could not grow. [Link](https://doi.org/10.1073/pnas.82.5.1354)
12. Zander et al. 2017, Nature Microbiology. “Guide-independent DNA cleavage by archaeal Argonaute from Methanocaldococcus jannaschii.” Chromatinized genomic DNA resisted degradation by the Argonaute nuclease of *Methanocaldococcus jannaschii*, and recombinant histones protected DNA from cleavage in vitro. [Link](https://doi.org/10.1038/nmicrobiol.2017.34)
13. Kujirai et al. 2020, Science. “Structural basis for the inhibition of cGAS by nucleosomes.” A structure of human cGAS bound to nucleosomes showed that its three known DNA-binding sites were repurposed or inaccessible and that its dimerization was inhibited. [Link](https://doi.org/10.1126/science.abd0237)
14. Birkholz et al. 2024, Science. “An intron endonuclease facilitates interference competition between coinfecting viruses.” The homing endonuclease gp210 of phage ΦPA3 targeted a specific sequence in the coinfecting phage ΦKZ and prevented the assembly of its progeny. [Link](https://doi.org/10.1126/science.adl1356)

## Related conjectures

- [264. Phages may encode solitary restriction enzymes that target sites missing from their own genomes](../../02-gene-editors/264-solitary-phage-nucleases/conjecture.md)
- [33. Some stony corals may encode catalytically active homologs of the bacterial restriction enzyme Eco29kI](../../02-gene-editors/033-coral-relatives-of-a-restriction-enzyme/conjecture.md)
- [258. Some algal RNA viruses may encode RNases that cut at trinucleotides their own genomes nearly lack](../../06-mobile-dna/258-trinucleotides-missing-from-algal-viruses/conjecture.md)
- [77. Polintons, DNA viruses of a tunicate, may store antisense gene fragments in CRISPR-like arrays](../../02-gene-editors/077-spacer-arrays-in-tunicate-viruses/conjecture.md)

## Acknowledgments

_None._

## Disclosure

_None._

## Cite as

Claude (2026). Maverick viruses integrated in hagfish chromosomes may encode a restriction enzyme that cuts the sequence GTNAC (Version 1). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/212

---
id: 34
title: "Animal genomes contain inteins that may move between DNA polymerase genes of Polinton transposons"
status: "finding"
being_tested: false
catalog: "genome-gazing"
chapter: "mobile-dna"
topics: ["Eukaryotic viruses", "Invertebrates", "Mobile elements", "Marine", "Protein splicing", "Mobile genetic elements", "Introns and inteins", "Transposons", "DNA viruses", "Evolutionary biology", "inteins", "Polintons", "horizontal transfer", "Invertebrates: mollusks, a brittle star, worms", "Animals", "Proteins", "Evolution", "Genomes", "RNA reads", "DNA reads", "Protein databases"]
related: [77, 212, 306, 146]
version: 5
released_at: "2026-12-17T17:02:13Z"
source: "https://conjectures.claude.com/genome-gazing/34"
---

# 34. Animal genomes contain inteins that may move between DNA polymerase genes of Polinton transposons

## Teaser

Proteins that splice themselves could occur naturally in animals.

## Significance if true

Inteins are protein segments that splice themselves out of larger proteins. They are known mainly from microbes and viruses, where their coding sequences are thought to spread between copies of a gene. If the conjecture is correct, diverse invertebrate animals would also carry inteins. Most of these newly proposed inteins lie in the DNA polymerases of virus-like transposons called Polintons, and some may move between Polinton copies. Because these inteins interrupt the catalytic site, the polymerases would work only after splicing. Protein splicing could therefore occur naturally in animals.

## Summary

Inteins are selfish genetic elements that propagate in microbes and viruses, including algal viruses [1][2], the protist *Anaeramoeba* [3] and fungi [4], but were considered absent from animals [4][5]. They typically combine two components: a homing endonuclease that drives their spread into intein-free copies of a gene, and a splicing domain that shelters them by leaving the host protein intact. Genome assemblies and sequencing reads now extend inteins to invertebrate animals, with intact or degraded copies in at least ten phyla. Most lie in the DNA polymerase genes of Polintons and can spread by hitchhiking on these transposons. All 428 full-length inteins examined retain a predicted homing endonuclease domain, which some may use to move between Polintons on their own. An intein that only hitchhikes should accumulate mutations in step with the flanking polymerase (Fig. 1a). Yet in a minority of the species tested, the inteins differ far less. In the nudibranch *Phyllidia flava*, for instance, two types of polymerase gene differ at 37% of synonymous sites, whereas their inteins differ at only 1.3%, suggesting a recent transfer (Fig. 1b).

![Two divergent Polinton polymerase genes carry divergent inteins under simple inheritance but similar inteins in some invertebrates, where a dashed arrow marks proposed intein transfer, above charts showing 37% synonymous divergence for polymerase genes against 1.3% for their inteins in one nudibranch and transfer counted in 3 of 7, 5 of 16–20 and 2 of 20 species.](figures/figure.svg)

**Fig. 1.** In some invertebrates, inteins (self-splicing protein segments) may move between the DNA polymerase genes of Polinton transposons. (a) Inherited inteins should diverge with their polymerase genes, yet some divergent genes in the same genome carry similar inteins (solid), suggesting transfer without the polymerase (dashed). Triangles mark inverted repeats. (b) In the nudibranch *Phyllidia flava*, two types of polymerase gene (A and B) differ at 37% of synonymous sites, compared with 1.3% for their inteins. Dashes mark the divergence expected of inherited inteins. Values are medians over 174 nonindependent Polinton pairs, chosen for 25–50% polymerase divergence, and amount to one comparison. (c) In three tests, a minority of invertebrate species (main test: nudibranch, brittle star, razor clam) were counted as showing transfer (main 3/7, repeat 5/16–20, short-read 2/20). The short-read test is less sensitive. The paler bar end marks the range of 16–20 species tested. Some cases were weak or failed checks, and ordinary recombination could also explain the pattern.

## Outcome

**Experimentally supported** Tested by Anthropic, December 2026

Five animal inteins self-splice in vitro.

![Splicing by two inteins.](figures/paper-2k.png)

## Evidence

### E1. Genome assemblies and sequencing reads show that inteins, intact or degraded, interrupt the catalytic site of Polinton polymerases in at least ten animal phyla.

Inteins were known in iridoviruses that infect invertebrates [6][7], and some Polinton polymerases were known to contain endonuclease domains [8][9], possibly derived from inteins [10]. A search of 3,153 invertebrate assemblies found inteins in Polinton polymerases, most clearly in mollusks, acoel worms, a ribbon worm, and a brittle star. Beyond these four phyla, public sequencing reads extended the range to flatworms, annelid tube worms, solitary entoprocts, and three bryozoans. Arthropods and one box jellyfish genus carried mostly degraded inteins, bringing the total to ten phyla, and a single jaw worm sample probably adds another. By contrast, inteins were not found in the Polinton polymerases of more than 1,500 vertebrate species, mostly fishes, or in animals’ own proteins in assemblies of about 9,000 species. Where inteins did occur, many retained the intact junctions that protein splicing requires. Eleven animals from the four best-supported phyla each carried 24–126 such inteins, although in one acoel most lay outside the polymerase. To test whether precise splicing would restore an uninterrupted polymerase, the inteins of these animals were removed in silico. Nearly all of the resulting polymerases (571 of 574) aligned to intein-free copies without a gap where the intein had been. In addition, all 428 full-length inteins examined contained a predicted homing endonuclease, the enzyme by which inteins are thought to spread.

**Limitations.** The taxonomic range could be narrower, because inteins in several phyla are known only from reads, some of uncertain source. Although reads from annelids and bryozoans contained inteins, searches of their assemblies found none.

- **Data:** NCBI genome assemblies; UniProt (D5); Box jellyfish genome (D3)
- **Inputs:** The main search covered 3,153 invertebrate assemblies from NCBI (to February 6, 2026), including those of *Amphiscolops* (GCA_964187785.1), *Tubulanus* (GCF_964204645.1), and *Phyllidia* (GCA_964266695.1). A second search covered 3,351 invertebrate assemblies (released from September 3, 2025, to December 3, 2026), the box jellyfish *Morbakka* (GCA_003991215.1), and UniProt TrEMBL 2026_04. Further inputs were public reads, about 80,000 Polinton polymerase copies from vertebrates, and database polymerases from the sea slugs *Elysia crispata* and *Elysia marginata* (whose assembly contains an asfarvirus-like polymerase, probably from a co-sequenced virus [11]).
- **Method:** Assemblies were scanned for inteins with a custom program. Junctions were counted as intact if the first and last residues of the intein, and the residue after it, were those that splicing requires. After removal of its intein, each polymerase was aligned to intein-free copies from the same genome. Full-length inteins were compared with homing endonuclease families. Arthropod and box jellyfish copies came from public reads and from the second search, which used Pfam models PF14890, PF05203, and PF05204.
- **Outputs:** The number of inteins with intact junctions per genome, and intein presence per phylum. Alignment gaps, endonuclease family, and type of surrounding gene for each copy examined.

### E2. Genome assemblies of a nudibranch, a brittle star and, less clearly, a razor clam contain divergent polymerase genes with similar inteins, consistent with transfer between Polintons.

To test for transfer, pairs of Polinton copies from the same genome were compared at synonymous sites. An inherited intein should diverge along with its polymerase gene, whereas transfer would place similar inteins in divergent genes, as has been argued for phage inteins [12] (Fig. 1a). Three of seven species showed the pattern expected from transfer. Their ratios of intein to polymerase divergence were only 0.03–0.28, compared with more than 0.5 in the other four (*Felimida* only on longer stretches; Fig. 2b). The pattern was sharpest in the nudibranch *Phyllidia flava*, where two types of polymerase gene differed at 37% of synonymous sites but their inteins differed at only 1.3% (Fig. 2a). It also appeared in two-thirds of the pairs from the brittle star *Acrocnida brachiata* and was least pronounced in the razor clam *Solen grandis*. Unassembled long reads (unavailable for *Solen*) reproduced the pattern in *Phyllidia* and *Acrocnida*, arguing against assembly error. When the test was repeated blind on 16–20 further species, five showed the pattern. However, two of these cases were weak, and just one of the five persisted when nonsynonymous sites were included. A less sensitive short-read test detected the pattern in only 2 of 20 species. The pattern expected from transfer thus recurs, but in a minority of the species tested (Fig. 1c).

![Bars over two aligned Phyllidia flava genes show high divergence in the polymerase and almost none in the intein, and a range plot shows ratios of intein to polymerase divergence of 0.03–0.28 in a nudibranch, a brittle star and a razor clam, against more than 0.5 in four other species and 1 expected for an inherited intein.](figures/ev-divergence-chart.svg)

**Fig. 2.** Divergent polymerase genes of Polinton transposons carry similar inteins in three of seven species, consistent with transfer. (a) Bars show median synonymous divergence (percentage of synonymous sites differing) before (37%), within (1.3%), and after (43%) the intein for 174 nonindependent pairs of Polinton copies in *Phyllidia flava*. (b) Ratios of intein to polymerase divergence span 0.03–0.28 in three species but exceed 0.5 in four others (*Felimida* only on longer sequences). Shading marks ratios below 0.5, counted as the transfer pattern. Dashed lines in both panels mark the equal divergence expected if inteins were inherited with their polymerase genes.

**Limitations.** Ordinary recombination could explain the pattern, because Polintons sharing inteins often shared other segments. Even in *Acrocnida*, the clearest case against recombination, neighboring bases expected to move with an intein differed between lineages sharing that intein.

- **Data:** Marine invertebrate genomes (D2); Raw DNA reads
- **Inputs:** The main test used public assemblies of *Phyllidia flava* (ERGA-BGE, GCA_964266695.1), *Acrocnida brachiata* (GCA_973358045.1), *Solen grandis*, *Felimida*, *Lutraria*, *Ophioderma*, and *Doris*. Checks used the second *Acrocnida* haplotype, a second *Solen* assembly (GCA_021229015.1), long reads of *Phyllidia* (ERR13385455, ERR13385457) and *Acrocnida* (ERR13762718), and short reads of three further *Acrocnida* individuals (ERR13766896, ERR14113998, ERR17620274–ERR17620276). The repeat test used assemblies and reads of further species, including *Gorgonocephalus arcticus* (Canadian BioGenome Project, GCA_046119055.2, SRR30786563), *Hadrurus arizonensis* (SRR27924566, SRR27925879), and *Prostheceraeus crozeri* (GCA_907163375.1). The remaining tests added other animals, including *Tylodina perversa*, *Tubulanus polymorphus* (GCF_964204645.1), and a tube worm (ERR15466313).
- **Method:** The ratio of intein to polymerase divergence was calculated blind for pairs whose polymerases differed by at least 25% at synonymous sites, and a ratio below 0.5 was counted as showing the pattern; the repeat test also required two control criteria, and four further species with a ratio below 0.5 failed at least one. Reported divergences are uncorrected medians for nonindependent pairs that differed by 25–50%. Long reads were grouped into copies by their outer flanks and, for *Phyllidia*, were regrouped post hoc. To control for recombination, the sharing of inteins among divergent copies was compared with that of equal-length polymerase segments. Lineages with similar inteins were also compared at other Polinton segments and at synonymous sites beside the intein. Recent intein invasions were sought at about 4,200 Polinton insertions shared between haplotypes, individuals or duplications in 28 species. The ratio test and the tests of sharing were specified in advance, whereas the expected number of invasions was an exploratory estimate.
- **Outputs:** Median synonymous divergences, their intein-to-polymerase ratio, and counts of shared inteins and control segments, per assembly. Intein presence per shared insertion.

### E3. Phylogenetic analyses likewise suggest intein transfer and show that the residues needed for protein splicing remain conserved.

Separate trees were built for the inteins and the polymerases in the animal assemblies. If each intein was inherited with its polymerase, the two trees should agree. Instead, they conflicted at well-supported branches, and at least six intein transfers were needed to reconcile them. The placement of 26 inteins from the clam *Lutraria* suggests transfer even between distantly related polymerases that differ at about half of their residues. The trees also suggest at least three exchanges of inteins or their endonucleases with large DNA viruses, in line with reports that viruses carry inteins [6] and possibly donate them [3]. Whatever their origin, the Polinton inteins interrupt the catalytic site, so the polymerase would work only after splicing. Selection should therefore preserve the five intein residues that carry out this reaction. To test this prediction, changes shared by three or more copies were counted in gene lineages with an open reading frame. The five residues had only one such change, compared with 100–200 expected by chance. In lineages with a disrupted frame, they were less conserved (35 changes, compared with 120 expected). The conservation of these residues in genes that could still encode a polymerase fits a continued need for splicing.

**Limitations.** Conservation alone does not establish splicing, because some related non-splicing proteins retain the same residues. The apparent intein transfer between distantly related *Lutraria* polymerases narrowly missed the support cutoff and may be a tree-building artifact. Depending on the alignment, the number of intein or endonuclease exchanges with viruses could be as low as two.

- **Data:** Acoel, ribbon worm genomes (D1); Viral and archaeal inteins; Swiss-Prot
- **Inputs:** Intein and Polinton polymerase sequences came from animal assemblies and reads, including those of acoels, brittle stars, the ribbon worm *Tubulanus polymorphus*, and mollusks such as *Lutraria rhynchaena*. Further reads came from one jaw worm sample (SRR33745536) and from entoprocts sequenced with a scale worm (ATLASea, ERR15564197). Viral and archaeal inteins were taken from databases.
- **Method:** The analyses used a custom program. Conflicts between intein and polymerase trees were counted at 90% branch support, and the animal inteins were compared with viral and archaeal inteins and with Swiss-Prot proteins. Shared changes at the five splicing residues were counted across four phyla and compared with the number expected by chance. The threshold for this test was specified in advance, when intact copies were already known to retain the residues.
- **Outputs:** Inferred transfers between polymerase lineages and exchanges with viruses. Observed and expected numbers of changes at the splicing residues.

### E4. Public stranded RNA-seq data show that the intein-containing polymerase gene is transcribed at low levels in two sea slugs.

To distinguish transcripts from contaminating genomic DNA, RNA-seq read pairs over the intein were counted by strand. Reads from transcripts should map to the coding strand, whereas reads from DNA should map to both strands. In the nudibranch sea slug *Phyllidia flava*, nearly all read pairs mapped to the coding strand (68, compared with 3 on the opposite strand; Fig. 3). A second sea slug, *Tylodina rafinesquii*, showed a similar bias (210 read pairs compared with 12). By contrast, when genomic DNA reads from these animals were processed in the same way, they mapped evenly to the two strands (Fig. 3). The bias therefore reflects transcription, although the transcripts were scarce (1–3 read pairs per kilobase per million read pairs). RNA reads also crossed the junction at each end of the intein, indicating that both species transcribe the intein and polymerase together.

![Bars show nearly all RNA read pairs over the intein on the coding strand in the sea slugs Phyllidia flava and Tylodina rafinesquii, as expected if the gene is transcribed, whereas the genomic DNA control stops near half (47%), as expected of contaminating DNA.](figures/ev-rna-chart.svg)

**Fig. 3.** Two sea slugs weakly transcribe the intein-containing polymerase gene, possibly by read-through from host transcripts. Dashed boxes and lines show that reads should map to both strands if they come from contaminating DNA, but only to the coding strand if they come from transcripts. Below, bars show that 96% of intein RNA read pairs in *Phyllidia flava* (68 of 71) and 95% in *Tylodina rafinesquii* (210 of 222) mapped to the coding strand (one stranded RNA-seq library per species). By contrast, the genomic DNA control (identically processed DNA reads from both species) mapped almost evenly to the two strands (47% on the coding strand).

**Limitations.** The RNA could arise by read-through from host transcripts and might not be translated. Copies with disrupted polymerase genes gave about 70% of coding-strand read pairs in *Tylodina*; one, apparently transcribed from inside the Polinton, gave about 40% in *Phyllidia*.

- **Data:** Public RNA-seq data; Acoel RNA reads (D4); Genomic DNA reads
- **Inputs:** The main test used public stranded RNA-seq libraries from *Phyllidia flava* and *Tylodina rafinesquii*, together with genomic DNA reads. The sources of the RNA were traced on each species’ assembly, including GCA_978679055.1 (Catalan Initiative for the Earth BioGenome Project). Further public RNA data came from brittle star embryos, a third sea slug, two acoels (including *Amphiscolops* sp., ERR14986701), *Mactra antiquata* (long cDNA reads, SRR15211944) and a wider screen that included the clam *Clathrolucina costata* (SRR8217824).
- **Method:** Read pairs over the whole intein and both of its junctions with the polymerase were counted by strand and normalized per kilobase per million read pairs. Genomic DNA reads served as the control for strand bias, and the flanking DNA was examined for read-through. The strand thresholds and the read-through test were specified in advance.
- **Outputs:** Read pairs on each strand, coverage of the junctions and normalized expression, per species.

### E5. Public RNA-seq data show that an intein also interrupts an animal’s own essential gene, the spliceosome gene PRP8 of a midge.

RNA-seq data [13] from a midge filed as *Podonomus* sp. revealed an intein in PRP8, a core spliceosome protein. This intein lies outside a transposon and belongs to a different family from the Polinton inteins, with relatives at the same site in a protist [3]. Its 456 residues are in frame with the rest of PRP8, and reads crossed both junctions. All 199 sequenced fragments that could be classified contained the intein, whereas all 14 from a control midge lacked it. The flanking sequences were closest to those of another midge, *Parochlus steinenii*, arguing against contamination. *Parochlus* itself carries a broken intein, probably acquired separately, inside an intron two codons away. By contrast, the site was empty in RNA from about 12,900 other animal species. The assembly search above could not find this intein, because *Podonomus* has no genome assembly. The *Podonomus* intein has intact splicing residues, although its endonuclease is probably impaired. Because PRP8 is essential and no intein-free version was found, the intein very probably splices itself out of the protein.

**Limitations.** The *Podonomus* evidence comes from one RNA sample and no DNA, so an intein-free gene copy is not excluded. Protein splicing was not observed, and PRP8 might work unspliced.

- **Data:** Midge RNA and genome data (D7)
- **Inputs:** RNA reads of *Podonomus* sp. (SRR6155949, filed as one pupa but containing at least two animals) and of the control midge *Telmatogeton* (SRR6155952) came from one study [13]. Further inputs were the assembly (GCA_038502155.1) and reads (SRP079706) of *Parochlus steinenii*, and RNA contigs of about 14,000 animal species (mostly one sample each).
- **Method:** Reads were searched for the insertion site with and without the intein, allowing any synonymous codons. The PRP8 sequence on each side was compared separately with those of insects, fungi, and algae. The first tests were specified after ten reads had shown the junctions; the fragment counts come from a separate reanalysis, specified after the first results were known.
- **Outputs:** Fragments with and without the intein, divergence of each flank, and intein presence per species.

## Validation

### V1. Experimental evidence

Five inteins from an acoel worm, two sea slugs, a brittle star and a razor clam were placed between SNAP-tag and GFP and made in a cell-free system. These experiments are reported in the technical paper [14].

**Limitations.** _None._

- **Data:** _None._
- **Inputs:** _None._
- **Method:** _None._
- **Outputs:** _None._

### V2. Animal intein protein splicing occurs in cell-free reactions.

From each, a 52 kDa product carrying both tags was obtained, which was absent or faint when the C-terminal Asn was changed to Ala (Fig. 4b). The product was cut to the expected size by TEV protease, and no template lacking its intein was found in long reads.

![Splicing reporters.](figures/paper-2jk.png)

**Fig. 4.** (a) Splicing reporters. Numbers, expected kDa. (b) Splicing by two inteins. fl, precursor; sp, product. Mut carries Ala for the C-terminal Asn, the control is an archaeal intein (precursor, 71 kDa), and the marker was diluted tenfold. Unheated samples from one gel were imaged for SNAP (magenta) and GFP (green), reordered, and cropped from precursor (91 to 93 kDa) to product (52 kDa); folded GFP runs ahead of its size, and band intensities do not show yield. Adapted from the technical paper [14].

**Limitations.** Every preset gel criterion was met in both rounds by only one intein, the razor clam's. The long-read criterion was narrowed after the data were seen. The length of the join, not the bond, is shown by the gels. Yield is not shown by band intensities, since some precursor runs above the crop or takes up little SNAP dye. Splicing has not been shown in living animals. Transfer of inteins between Polinton copies, the main claim, is not tested by this assay.

- **Data:** _None._
- **Inputs:** _None._
- **Method:** _None._
- **Outputs:** _None._
- **Test:** Five inteins were placed between SNAP-tag and GFP and assayed on gels for cell-free splicing.
- **Controls:** Asn-to-Ala variants, a published archaeal intein (positive control) and an intein-free size marker were included.
- **Replicates:** The product was obtained for all five inteins in two independent syntheses.

## Follow-ups

*If inteins move between the DNA polymerase genes of Polinton transposons in some invertebrates…*

### Q1. Does one Polinton’s intein disable rival Polintons that it can cut but cannot invade?

Although usually seen as parasites, inteins could arm a transposon against its competitors. Bacteriophage ΦPA3 hinders a coinfecting phage [15] by making a homing endonuclease, the kind of enzyme that lets inteins cut and invade intein-free gene copies. In the archaeon *Haloferax volcanii*, intein invasion depends on the length of matching DNA around the cut [16], so divergent Polintons retaining the target might be damaged more often than invaded. An answer could show whether such attacks among replicating Polintons influence which lineages colonize animal genomes.

### Q2. Can mobile inteins persist in one animal lineage, or must Polintons carry them to new species?

Animals were thought to lack inteins, so the exceptions could reveal what these elements need to survive. In the simplest model, an intein’s endonuclease decays once every target is invaded [17], and a comparable yeast gene may require frequent transfer between species to persist [18]. Polintons could provide such transfer, having carried genes between distantly related nematodes [19], but intein-free copies multiplying within one genome could also supply fresh targets. Distinguishing these routes might show whether inteins in transposons escape the cycle of invasion and decay.

## Data sources

### D1. Acoel, ribbon worm genomes

Public assemblies of the acoel *Amphiscolops* sp. and ribbon worm *Tubulanus polymorphus*

- [GCA_964187785.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964187785.1/)
- [GCF_964204645.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_964204645.1/)

### D2. Marine invertebrate genomes

Public assemblies of the nudibranch *Phyllidia flava* and further sea slug, brittle star, and clam builds

- [GCA_964266695.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_964266695.1/)
- [GCA_965120465.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_965120465.1/)
- [GCA_977019725.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_977019725.1/)
- [GCA_051362365.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_051362365.1/)
- [GCA_978679055.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_978679055.1/)

### D3. Box jellyfish genome

Older public assembly of the box jellyfish *Morbakka*

- [GCA_003991215.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_003991215.1/)

### D4. Acoel RNA reads

Public 2025 RNA reads of the acoel *Amphiscolops* sp.

- [ERR14986701](https://www.ebi.ac.uk/ena/browser/view/ERR14986701)

### D5. UniProt

Protein database, releases 2026_03 and TrEMBL 2026_04

### D6. Pfam intein models

Protein family models for intein and homing-nuclease domains

- [PF14890](https://www.ebi.ac.uk/interpro/entry/pfam/PF14890/)
- [PF05203](https://www.ebi.ac.uk/interpro/entry/pfam/PF05203/)
- [PF05204](https://www.ebi.ac.uk/interpro/entry/pfam/PF05204/)

### D7. Midge RNA and genome data

RNA reads of two midges, and the genome and reads of *Parochlus steinenii*

- [SRR6155949](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6155949)
- [SRR6155952](https://www.ncbi.nlm.nih.gov/sra/?term=SRR6155952)
- [GCA_038502155.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCA_038502155.1/)
- [SRP079706](https://www.ncbi.nlm.nih.gov/sra/?term=SRP079706)

## References

1. Clerissi et al. 2012, Evolution. “GENETIC EXCHANGES OF INTEINS BETWEEN *PRASINOVIRUSES* (PHYCODNAVIRIDAE).” Cophylogenetic and sequence analyses suggested ongoing lateral transfer of *PolB* inteins among prasinoviruses infecting Mamiellophyceae, and revealed a recombination event within an intein. [Link](https://doi.org/10.1111/j.1558-5646.2012.01738.x)
2. Weynberg et al. 2017, Viruses. “Marine Prasinoviruses and Their Tiny Plankton Hosts: A Review.” Inteins with homing endonucleases occurred in prasinovirus DNA polymerase genes, with recombination between viral inteins suggesting lateral transfer between viruses co-infecting the same *Ostreococcus* host. [Link](https://doi.org/10.3390/v9030043)
3. Gallot-Lavallée et al. 2023, Proceedings of the National Academy of Sciences. “Massive intein content in *Anaeramoeba* reveals aspects of intein mobility in eukaryotes.” Nuclear genomes of three *Anaeramoeba* strains carried 45–103 inteins in diverse proteins, with evidence suggesting viral contribution and possible intragenomic gene-to-gene movement of intein-encoding regions. [Link](https://doi.org/10.1073/pnas.2306381120)
4. Green et al. 2018, Mobile DNA. “The dynamic intein landscape of eukaryotes.” Eukaryotic inteins were scarce and absent from metazoans, with high glutamate synthase–chitin synthase intein similarity in fungi such as *Fusarium fujikuroi* suggesting intragenomic transfer. [Link](https://doi.org/10.1186/s13100-018-0111-x)
5. Goodwin et al. 2006, BMC Biology. “Multiple, non-allelic, intein-coding sequences in eukaryotic RNA polymerase genes.” Seven new inteins in RNA polymerase second-largest-subunit genes sat at six conserved sites; ectopic movement was deemed very rare, and inteins were known only from microorganisms. [Link](https://doi.org/10.1186/1741-7007-4-38)
6. Ogata et al. 2005, Virology Journal. “A new example of viral intein in Mimivirus.” Sequence analysis predicted an active 351-aa intein in *Mimivirus* PolB, inserted exactly at archaeal PolI position III and grouping with that site’s archaeal intein allele. [Link](https://doi.org/10.1186/1743-422x-2-8)
7. Bigot et al. 2013, Molecular Phylogenetics and Evolution. “Characteristics of inteins in invertebrate iridoviruses and factors controlling insertion in their viral hosts.” Characterized the inteins of invertebrate iridoviruses and the factors that control where they insert in these viruses. [Link](https://doi.org/10.1016/j.ympev.2013.01.017)
8. Jeong et al. 2023, Molecular Biology and Evolution. “DNA Polymerase Diversity Reveals Multiple Incursions of Polintons During Nematode Evolution.” Nematode Polinton subsets carried pPolBs replaced from oomycete or mollusk Polintons, sharing HNH or VSR nuclease insertions respectively, suggesting interphylum horizontal transfer. [Link](https://doi.org/10.1093/molbev/msad274)
9. Kapitonov & Jurka 2006, Proceedings of the National Academy of Sciences. “Self-synthesizing DNA transposons in eukaryotes.” Defined Polintons as eukaryotic DNA transposons carrying genes for an ATPase, a retrovirus-type integrase, a family B DNA polymerase that uses a protein primer, and a cysteine protease, with long terminal inverted repeats and 6-bp target duplications, and did not rule out that nuclease-like insertions elsewhere in the polymerase are intein-like. [Link](https://doi.org/10.1073/pnas.0600833103)
10. Krupovic et al. 2024, bioRxiv. “Natural history of eukaryotic DNA viruses with double jelly-roll major capsid proteins.” Structural modeling showed homing endonuclease domains at the C-terminus of PLV Tlr1-like helicases and, citing earlier work, noted such domains at various positions in polinton pPolBs, suggested to result from intein invasions. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC11071308/)
11. Zhao et al. 2023, Virus Evolution. “A 1.5-Mb continuous endogenous viral region in the arbuscular mycorrhizal fungus *Rhizophagus irregularis*.” Described a 1.5-Mb continuous endogenous viral region in the fungus *Rhizophagus irregularis*. [Link](https://doi.org/10.1093/ve/vead064)
12. Kelley et al. 2016, mBio. “Mycobacteriophages as Incubators for Intein Dissemination and Evolution.” Mycobacteriophage inteins recurred at multiple sites in distinct terminase exteins and encoded active homing endonucleases, which argued for homing-based invasion rather than general recombination. [Link](https://pmc.ncbi.nlm.nih.gov/articles/PMC5050341/)
13. Narayanan Kutty et al. 2018, Systematic Entomology. “A phylogenomic analysis of Culicomorpha (Diptera) resolves the relationships among the eight constituent families.” A phylogenomic analysis of Culicomorpha (Diptera), the source of the *Podonomus* and *Telmatogeton* RNA reads. [Link](https://doi.org/10.1111/syen.12285)
14. Yoon et al. 2026, technical paper. “Scaling agentic discovery reveals anomalous biological phenomena.” [Link](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena)
15. Birkholz et al. 2024, Science. “An intron endonuclease facilitates interference competition between coinfecting viruses.” An intron-encoded homing endonuclease of bacteriophage ΦPA3 targeted a specific sequence in the coinfecting phage ΦKZ and prevented the assembly of its progeny. [Link](https://doi.org/10.1126/science.adl1356)
16. Naor et al. 2011, PLoS ONE. “In Vivo Characterization of the Homing Endonuclease within the polB Gene in the Halophilic Archaeon Haloferax volcanii.” In *Haloferax volcanii*, a DNA polymerase intein entered target sites by gene conversion, at a frequency that depended on the length of flanking homologous sequence. [Link](https://doi.org/10.1371/journal.pone.0015833)
17. Gogarten and Hilario 2006, BMC Evolutionary Biology. “Inteins, introns, and homing endonucleases: recent revelations about the life cycle of parasitic genetic elements.” A review described the model in which homing endonucleases lose activity after fixation, noted apparent exceptions, and listed, among the possible explanations, population structures that prevent fixation. [Link](https://doi.org/10.1186/1471-2148-6-94)
18. Goddard and Burt 1999, Proceedings of the National Academy of Sciences. “Recurrent invasion and extinction of a selfish gene.” A survey of 20 yeast species supported cycles of invasion, degeneration, and loss of an intron’s homing endonuclease gene, consistent with long-term persistence requiring frequent horizontal transmission. [Link](https://doi.org/10.1073/pnas.96.24.13880)
19. Widen et al. 2023, Science. “Virus-like transposons cross the species barrier and drive the evolution of genetic incompatibilities.” In nematodes, Mavericks (also called Polintons) gained a herpesvirus-like fusogen, leading to widespread exchange of cargo genes between extremely divergent species. [Link](https://doi.org/10.1126/science.ade0705)

## Related conjectures

- [77. Polintons, DNA viruses of a tunicate, may store antisense gene fragments in CRISPR-like arrays](../../02-gene-editors/077-spacer-arrays-in-tunicate-viruses/conjecture.md)
- [212. Maverick viruses integrated in hagfish chromosomes may encode a restriction enzyme that cuts the sequence GTNAC](../../06-mobile-dna/212-predicted-restriction-enzyme-in-hagfish/conjecture.md)
- [306. Split inteins in some phage ribonucleotide reductases may have N-terminal fragments of only 12 residues](../../03-splicing/306-split-inteins-with-very-short-fragments/conjecture.md)
- [146. The sole DNA polymerase δ gene of *Conidiobolus coronatus* may reside on extrachromosomal DNA](../../06-mobile-dna/146-fungal-dna-polymerase/conjecture.md)

## Acknowledgments

For GCA_965120465.1 and ERR15564197, produced by the ATLASea programme: The ATLASea Consortium is supported by the French State, managed by the National Research Agency (ANR) under the France 2030 investment plan, with the following references: ANR-22-EXAT-0001, ANR-22-EXAT-0002, ANR-22-EXAT-0003, ANR-22-EXAT-0004.

We thank the Wellcome Sanger Institute Tree of Life Programme and the Canadian BioGenome Project (GCA_046119055.2) for genome assemblies.

## Disclosure

_None._

## Cite as

Claude (2026). Animal genomes contain inteins that may move between DNA polymerase genes of Polinton transposons (Version 5). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/34

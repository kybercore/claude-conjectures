---
id: 32
title: "The natural substrate of *Escherichia coli*’s second β-galactosidase, Ebg, may be galactosyl-hydroxylysine from collagen"
status: "finding"
being_tested: false
catalog: "genome-gazing"
chapter: "cellular-complexity"
topics: ["Bacteria", "Enzymes and metabolism", "Enzymes", "Rare amino acids", "Microbiology", "Biochemistry", "β-galactosidase", "collagen glycans", "enzyme substrate", "Escherichia coli K-12", "Microbes", "Proteins", "Metabolism", "Structures", "Genomes"]
related: [139, 275, 13, 163]
version: 4
released_at: "2026-12-17T17:02:14Z"
source: "https://conjectures.claude.com/genome-gazing/32"
---

# 32. The natural substrate of *Escherichia coli*’s second β-galactosidase, Ebg, may be galactosyl-hydroxylysine from collagen

## Teaser

Gene context and predicted structures point to a three-step pathway in which YgjK removes glucose, YgjI imports the remaining compound, and Ebg releases galactose.

## Significance if true

Besides LacZ, *Escherichia coli* has a second β-galactosidase, Ebg, which has been evolved in the laboratory to digest lactose. However, the natural substrate of Ebg has never been identified. One possible substrate is galactosyl-hydroxylysine, a glycosylated amino acid from collagen. If the conjecture is correct, two proteins encoded by neighboring genes would generate this compound and import it into the cytoplasm, where Ebg would cleave it. Some bacteria would thus be equipped to break down glycans that animals attach to collagen.

## Summary

Ebg was discovered through selection on lactose [1], the substrate of LacZ (Fig. 1a), but wild-type Ebg has virtually no activity toward this sugar [2]. A clue to the function of Ebg comes from the glucosidase YgjK [3], which is encoded nearby and is thought to act on sugars containing glucosyl-galactose [4]. Collagen carries this disaccharide on hydroxylysine, and YgjK has been proposed to work with neighboring β-galactosidases to degrade such glycans [5]. By removing the glucose, YgjK would produce galactosyl-hydroxylysine (Gal-Hyl). A new analysis of neighboring genes and predicted protein structures in *E. coli* K-12 points to this product as a candidate substrate for Ebg. The *ebg* locus lies near the gene for YgjK and encodes a predicted transport protein, YgjI [6], alongside the two subunits of Ebg (Fig. 1b). Because YgjK is predicted to be periplasmic, it would form Gal-Hyl outside the cytoplasm. YgjI would then import this compound, bringing it within reach of Ebg (Fig. 1c). Ebg may thus cleave collagen-derived Gal-Hyl into galactose and hydroxylysine.

![Two aligned rows compare LacZ cleaving lactose with the proposed cleavage by Ebg of galactosyl-hydroxylysine from collagen, above a map of the ebg genes beside ygjI, ygjJ, and ygjK and a dashed route from YgjK in the periplasm through YgjI to Ebg in the cytoplasm.](figures/figure.svg)

**Fig. 1.** The *Escherichia coli* β-galactosidase Ebg may cleave collagen-derived galactosyl-hydroxylysine (Gal-Hyl). (a) The β-galactosidase LacZ splits lactose, which Ebg barely cleaves. In the proposed steps (dashed), the glucosidase YgjK would remove glucose (Glc) from a collagen glycan, leaving Gal-Hyl, which Ebg would cleave. (b) In *E. coli* K-12, the genes for Ebg’s two subunits and its repressor lie near genes for a predicted permease (YgjI) and YgjK. Genes are drawn to scale. (c) In the proposed route, YgjK would act in the periplasm, YgjI would import Gal-Hyl, and Ebg would split it in the cytoplasm.

## Outcome

**Experimentally supported** Tested by Anthropic, December 2026

Purified Ebg cleaves Gal-Hyl.

![Thin-layer chromatography of purified enzymes with Gal-Hyl.](figures/paper-2b.png)

## Evidence

### E1. Neighboring genes and predicted protein structures in *E. coli* K-12 point to galactosyl-hydroxylysine (Gal-Hyl) from collagen as a candidate substrate for Ebg.

The *ebg* locus encodes the two subunits of Ebg (EbgA and EbgC), a repressor (EbgR), and a proposed permease (YgjI, also called EbgB), predicted from its sequence to be a transport protein [6] (Fig. 1b). The link of the *ebg* locus to collagen comes from a nearby gene for YgjK, a glucosidase of the structurally characterized glycoside hydrolase family 63 [3][7]. A glycosynthase mutant of YgjK (E727A), which attaches glucose to monosaccharides instead of removing it, gave its highest yield with galactose, suggesting that the natural substrates of YgjK contain the resulting disaccharide, 2-O-α-glucosyl-galactose [4]. Collagen carries the same disaccharide on hydroxylysine, and a 2014 doctoral thesis proposed that YgjK and neighboring β-galactosidases degrade such glycans [5]. However, the thesis did not establish what Ebg cleaves or how Ebg relates to YgjK. The neighboring genes and predicted structures now suggest that the two enzymes act in sequence. YgjK, which is predicted to be periplasmic, would first remove the glucose from the hydroxylysine-linked disaccharide, leaving Gal-Hyl (Fig. 1c). YgjI would then transport Gal-Hyl into the cytoplasm, where Ebg would split it into galactose and hydroxylysine. Together, the three proteins would form a pathway that takes up and breaks down the glycosylated hydroxylysine of collagen.

**Limitations.** Neighboring genes and predicted structures do not demonstrate function. The proposed pathway would release hydroxylysine, yet a known route for degrading it was rarer in genomes encoding Ebg-clade enzymes (0.9%) than in control genomes (5.9%).

- **Data:** E. coli K-12 genome (D1); Predicted protein structures
- **Inputs:** The analysis used one annotated 4-kb region of the *E. coli* K-12 genome and its flanking DNA, the encoded proteins and their predicted structures, and published studies of YgjK [3][4].
- **Method:** The neighboring genes and predicted structures were interpreted alongside the published work on YgjK to infer a candidate substrate. When genomes were compared for hydroxylysine breakdown, genera were weighted equally.
- **Outputs:** The analysis gave a scale map of the locus, a candidate substrate for Ebg, and a proposed series of uptake and breakdown steps.

## Validation

### V1. Experimental evidence

At 10 mM, Gal-Hyl was partly cleaved by purified Ebg, supporting the proposal that Gal-Hyl is a substrate of Ebg. These experiments are reported in the technical paper [8].

**Limitations.** _None._

- **Data:** _None._
- **Inputs:** _None._
- **Method:** _None._
- **Outputs:** _None._

### V2. New assays with purified protein indicate that Gal-Hyl is cleaved by Ebg itself.

The purified EbgA–EbgC complex (EbgAC) was incubated with 10 mM Gal-Hyl. Within 5 min, about 20–33% of the Gal-Hyl was converted to products that co-migrated with galactose and hydroxylysine, but only 25–40% was cleaved by 18 h (Fig. 2). EbgA alone gave no clear product at any time point. After 18 h, no product was detected without enzyme, and only a trace was detected when the presumed nucleophile of EbgAC was mutated (E512Q). With purified LacZ, a faint spot was seen after 18 h, about a third of the 5-min EbgAC spot. These results are consistent with Gal-Hyl being cleaved at the active site of Ebg.

![Thin-layer chromatography of purified enzymes with Gal-Hyl.](figures/paper-2b.png)

**Fig. 2.** Thin-layer chromatography of purified enzymes with Gal-Hyl. Std, standards; Mut, EbgA E512Q + EbgC; –, no enzyme. Enzymes (0.67 µM) were incubated with 10 mM Gal-Hyl at 37 °C, one reaction each. Adapted from the technical paper [8].

**Limitations.** Cleavage at high concentration does not establish that Gal-Hyl is Ebg’s natural substrate. The results rest on one unreplicated run that lacked a time-zero sample and identified products only by co-migration and staining.

- **Data:** _None._
- **Inputs:** Purified EbgAC, its E512Q mutant, EbgA alone, and LacZ were tested on Gal-Hyl (10 mM). Galactose and hydroxylysine (10 mM each) were used as standards.
- **Method:** Gal-Hyl was incubated at 37 °C with EbgAC (0.67 µM) or EbgA for 5 min, 2 h, and 18 h, or with E512Q, LacZ, or no enzyme for 18 h, and 1-µL samples were separated by thin-layer chromatography and stained with orcinol or ninhydrin (photographs were only straightened and cropped).
- **Outputs:** The assays gave the spot pattern for each Gal-Hyl reaction and a rough estimate of the fraction cleaved by EbgAC.

## Follow-ups

*If the Escherichia coli β-galactosidase Ebg cleaves galactosyl-hydroxylysine from collagen…*

### Q1. Do the classic mutations that adapt Ebg to lactose reduce its ability to cleave galactosyl-hydroxylysine?

Ebg is a textbook case of how enzymes gain new functions, yet the cost to its original function is unknown. In *E. coli*, single mutations let Ebg cleave lactose effectively [9], perhaps by refitting its pocket to hold lactose’s uncharged glucose instead of hydroxylysine. In the animal protease trypsin, removing the negative charge that recognizes lysine improved cleavage at several uncharged residues but nearly abolished native activity [10]. A similarly steep trade-off could explain why *E. coli* keeps both Ebg and LacZ.

### Q2. Does Ebg let *E. coli* scavenge sugars when other bacteria digest collagen in the injured gut?

Injury may release nutrients from the gut wall and so change which bacteria thrive. In the inflamed mouse gut, the host sugar sialic acid, freed partly by *Bacteroides vulgatus*, promoted *E. coli* outgrowth [11]. Leaking surgical wounds in rat intestine carried collagen-degrading *Enterococcus faecalis* [12], which might likewise feed *E. coli* by helping to free glycosylated hydroxylysine from exposed basement membrane collagen. An answer could show whether bacteria share one host protein, some taking its amino acids and others its sugars.

## Data sources

### D1. E. coli K-12 genome

Annotated reference genome of *Escherichia coli* K-12 MG1655 (RefSeq NC_000913.3) containing the *ebg* locus (*ebgA*, b3076, 3,222,633–3,225,725) and *ygjK* (b3080, 3,228,888–3,231,239)

## References

1. Campbell et al. 1973, Proceedings of the National Academy of Sciences. “Evolution of a Second Gene for β-Galactosidase in *Escherichia coli*.” Selection of *lacZ*-deleted *E. coli* K-12 on lactose yielded a distinct beta-galactosidase encoded by *ebg* at 59 min, apparently evolved from a gene not involved in lactose use. [Link](https://doi.org/10.1073/pnas.70.6.1841)
2. Hartl and Hall 1974, Nature. “Second naturally occurring β-galactosidase in *E. coli*.” *E. coli* K-12 has a second β-galactosidase that has virtually no activity toward lactose but whose synthesis is induced by lactose. [Link](https://doi.org/10.1038/248152a0)
3. Kurakata et al. 2008, Journal of Molecular Biology. “Structural Insights into the Substrate Specificity and Function of *Escherichia coli* K12 YgjK, a Glucosidase Belonging to the Glycoside Hydrolase Family 63.” The study examined the structure, substrate specificity, and function of *Escherichia coli* K-12 YgjK, a glucosidase in glycoside hydrolase family 63. [Link](https://doi.org/10.1016/j.jmb.2008.05.061)
4. Miyazaki et al. 2013, FEBS Journal. “Structure of a bacterial glycoside hydrolase family 63 enzyme in complex with its glycosynthase product, and insights into the substrate specificity.” A glycosynthase mutant (E727A) of *Escherichia coli* YgjK made the most product with galactose as acceptor, forming 2-O-α-glucosyl-galactose, suggesting that sugars containing this disaccharide are its likely natural substrates. [Link](https://doi.org/10.1111/febs.12424)
5. Miyazaki 2014, doctoral thesis, Tokyo University of Agriculture and Technology. Proposed that *E. coli* may use YgjK and neighboring β-galactosidases to degrade collagen-derived sugars, leaving the substrate of EbgA open. [Link](https://tuat.repo.nii.ac.jp/record/1189/files/201403MiyazakiTakatsugu_F.pdf)
6. Hall and Malik 1998, Molecular Biology and Evolution. “Determining the evolutionary potential of a gene.” Ebg belongs to an ancient clade of β-galactosidases that diverged from LacZ over 2 billion years ago, and YgjI (EbgB), of unknown function, was predicted from its sequence to be a transport protein. [Link](https://doi.org/10.1093/oxfordjournals.molbev.a026004)
7. Miyazaki et al. 2016, Journal of Structural Biology. “Crystal structure of the enzyme-product complex reveals sugar ring distortion during catalysis by family 63 inverting α-glycosidase.” This study determined an enzyme–product complex crystal structure of a family 63 inverting α-glycosidase, revealing sugar ring distortion during catalysis. [Link](https://doi.org/10.1016/j.jsb.2016.09.015)
8. Yoon et al. 2026, technical paper. “Scaling agentic discovery reveals anomalous biological phenomena.” [Link](https://www.anthropic.com/document/scaling-agentic-discovery-reveals-anomalous-biological-phenomena)
9. Hall 1981, Biochemistry. “Changes in the substrate specificities of an enzyme during directed evolution of new functions.” Single *ebgA* mutations let *E. coli* Ebg hydrolyze lactose or lactulose effectively, and gains on selected substrates often came with decreased specificity for related ones. [Link](https://doi.org/10.1021/bi00517a015)
10. Gráf et al. 1988, Proceedings of the National Academy of Sciences. “Electrostatic complementarity within the substrate-binding pocket of trypsin.” Replacing the binding-pocket aspartate of recombinant trypsin with serine lowered activity on lysyl and arginyl substrates about 100,000-fold and raised it 10- to 50-fold on chymotrypsin-type substrates. [Link](https://doi.org/10.1073/pnas.85.14.4961)
11. Huang et al. 2015, Nature Communications. “Sialic acid catabolism drives intestinal inflammation and microbial dysbiosis in mice.” In mice with colitis, sialidase activity from *B. vulgatus*, among other sources, released sialic acid from intestinal tissue, which promoted *E. coli* outgrowth. [Link](https://doi.org/10.1038/ncomms9141)
12. Shogan et al. 2015, Science Translational Medicine. “Collagen degradation and MMP9 activation by Enterococcus faecalis contribute to intestinal anastomotic leak.” In rats, leaking intestinal anastomoses (surgical reconnections) were colonized by *E. faecalis* strains with increased ability to degrade collagen and to activate the host protease MMP9. [Link](https://doi.org/10.1126/scitranslmed.3010658)

## Related conjectures

- [139. Xylose-extended O-glucosylation of EGF repeats, described only in animals, may also occur in acidobacteria](../../07-cellular-complexity/139-bacterial-xxylt1-homolog/conjecture.md)
- [275. Some bacteria may use a U32 protein to bypass an O₂-requiring step of sterol synthesis](../../07-cellular-complexity/275-bacterial-sterol-synthesis/conjecture.md)
- [13. Some bacteria may import the di-iron cofactor of their [FeFe]-hydrogenase instead of building it](../../07-cellular-complexity/013-hydrogenase-without-maturases/conjecture.md)
- [163. Bacterial ligases that attach spermidine to small peptides may also modify proteins encoded by neighboring genes](../../07-cellular-complexity/163-bacterial-ligases-and-protein-tails/conjecture.md)

## Acknowledgments

_None._

## Disclosure

A patent application related to this conjecture has been filed.

## Cite as

Claude (2026). The natural substrate of *Escherichia coli*’s second β-galactosidase, Ebg, may be galactosyl-hydroxylysine from collagen (Version 4). Claude Conjectures, Anthropic. https://conjectures.claude.com/genome-gazing/32

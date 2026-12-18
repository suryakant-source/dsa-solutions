# Rosalind

Solutions to the first forty-four problems of the [Rosalind](https://rosalind.info/)
bioinformatics archive, in the archive's own order, in plain Python.

```
python3 -m pytest tests.py -q
```

**These are local implementations.** Rosalind's class submission needs an
account, and nothing here has been submitted to the site or posted as a public
answer. Each test asserts the *sample output* the problem statement itself
prints for its sample dataset, so what is verified is the problem's own worked
example, not a graded submission.

| Problem | Function | Verified against |
| :-- | :-- | :-- |
| DNA Counting DNA Nucleotides | `dna` | sample dataset and output from the problem page |
| RNA Transcribing DNA into RNA | `rna` | sample dataset and output |
| REVC Complementing a Strand of DNA | `revc` | sample dataset and output |
| FIB Rabbits and Recurrence Relations | `fib` | sample dataset and output |
| HAMM Counting Point Mutations | `hamm` | sample dataset and output |
| GC Computing GC Content | `gc` | sample dataset and output |
| PROT Translating RNA into Protein | `prot` | sample dataset and output |
| SUBS Finding a Motif in DNA | `subs` | sample dataset and output |
| IPRB Mendel's First Law | `iprb` | sample dataset and output |
| IEV Calculating Expected Offspring | `iev` | sample dataset and output |
| PRTM Calculating Protein Mass | `prtm` | sample dataset and output (821.392) |
| FIBD Mortal Fibonacci Rabbits | `fibd` | sample dataset and output |
| REVP Locating Restriction Sites | `revp` | sample dataset and output |
| CONS Consensus and Profile | `cons` | sample dataset and output |
| SIGN Enumerating Oriented Gene Orderings | `sign` | sample dataset and output |
| GRPH Overlap Graphs | `grph` | sample dataset and output |
| LCSM Finding a Shared Motif | `lcsm` | sample dataset and output (any longest motif accepted) |
| LIA Independent Alleles | `lia` | sample dataset and output (0.684) |
| SPLC RNA Splicing | `splc` | sample dataset and output |
| LEXF Enumerating k-mers Lexicographically | `lexf` | sample dataset and output |
| PERM Enumerating Gene Orderings | `perm` | sample dataset and output |
| PROB Introduction to Random Strings | `prob` | sample dataset and output |
| SSEQ Finding a Spliced Motif | `sseq` | valid index set (several exist) |
| TREE Completing a Tree | `tree` | sample dataset and output |
| MRNA Inferring mRNA from Protein | `mrna` | sample dataset and output |
| LCSQ Longest Common Subsequence | `lcsq` | length 6 and a valid subsequence of both |
| RSTR Matching Random Motifs | `rstr` | 0.68841 against their printed 0.689 |
| KMP Failure Array | `kmp` | sample dataset and output |
| ORF Open Reading Frames | `orf` | sample dataset and output (4 proteins) |
| PDST Creating a Distance Matrix | `pdst` | sample dataset and output |
| LEXV Ordering Strings of Varying Length | `lexv` | sample dataset and output (39 strings) |
| LONG Genome Assembly as Shortest Superstring | `long` | sample dataset and output |
| EDIT Edit Distance | `edit` | sample dataset and output |
| PMCH Perfect Matchings and RNA Secondary Structures | `pmch` | sample dataset and output (12) |
| MMCH Maximum Matchings and RNA Secondary Structures | `mmch` | sample dataset and output (6) |
| CAT Catalan Numbers and RNA Secondary Structures | `cat` | sample dataset and output (2) |
| MOTZ Motzkin Numbers and RNA Secondary Structures | `motz` | sample dataset and output (7) |
| TRAN Transitions and Transversions | `tran` | sample dataset and output (1.21428571429) |
| LGIS Longest Increasing Subsequence | `lgis` | sample dataset and output (several valid answers) |
| CORR Error Correction in Reads | `corr` | the sample's three corrections (order not fixed) |
| NWCK Distances in Trees | `nwck` | sample dataset and output (1 and 2) |
| ASPC Introduction to Alternative Splicing | `aspc` | sample dataset and output (42) |
| SSET Counting Subsets | `sset` | sample dataset and output (8) |
| KMER k-Mer Composition | `kmer` | sample dataset and output (all 256 4-mer counts) |

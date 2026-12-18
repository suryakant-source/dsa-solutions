"""Sample dataset / sample output pairs taken from each Rosalind problem page."""

from rosalind import dna, rna, revc, fib, hamm, gc, prot, subs, iprb, iev


def test_dna():
    assert dna("AGCTTTTCATTCTGACTGCAACGGGCAATATGTCTCTGTGTGGATTAAAAAAAGAGTGTCTGATAGCAGC") == "20 12 17 21"


def test_rna():
    assert rna("GATGGAACTTGACTACGTAAATT") == "GAUGGAACUUGACUACGUAAAUU"


def test_revc():
    assert revc("AAAACCCGGT") == "ACCGGGTTTT"


def test_fib():
    assert fib(5, 3) == 19


def test_hamm():
    assert hamm("GAGCCTACTAACGGGAT", "CATCGTAATGACGGCCT") == 7


def test_gc():
    fasta = """>Rosalind_6404
CCTGCGGAAGATCGGCACTAGAATAGCCAGAACCGTTTCTCTGAGGCTTCCGGCCTTCCC
TCCCACTAATAATTCTGAGG
>Rosalind_5959
CCATCGGTAGCGCATCCTTAGTCCAATTAAGTCCCTATCCAGGCGCTCCGCCGAAGGTCT
ATATCCATTTGTCAGCAGACACGC
>Rosalind_0808
CCACCCTCGTGGTATGGCTAGGCATTCAGGAACCGGAGAACGCTTCAGACCAGCCCGGAC
TGGGAACCTGCGGGCAGTAGGTGGAAT
"""
    assert gc(fasta) == "Rosalind_0808\n60.919540"


def test_prot():
    assert prot("AUGGCCAUGGCGCCCAGAACUGAGAUCAAUAGUACCCGUAUUAACGGGUGA") == "MAMAPRTEINSTRING"


def test_subs():
    assert subs("GATATATGCATATACTT", "ATAT") == "2 4 10"


def test_iprb():
    assert abs(iprb(2, 2, 2) - 0.78333) < 1e-5


def test_iev():
    assert iev(1, 0, 0, 1, 0, 1) == 3.5


def test_prtm():
    from rosalind import prtm
    assert round(prtm("SKADYEK"), 3) == 821.392


def test_fibd():
    from rosalind import fibd
    assert fibd(6, 3) == 4


def test_revp():
    from rosalind import revp
    fasta = """>Rosalind_24
TCAATGCATGCGGGTCTATATGCAT
"""
    assert revp(fasta) == """4 6
5 4
6 6
7 4
17 4
18 4
20 6
21 4"""


def test_cons():
    from rosalind import cons
    fasta = """>Rosalind_1
ATCCAGCT
>Rosalind_2
GGGCAACT
>Rosalind_3
ATGGATCT
>Rosalind_4
AAGCAACC
>Rosalind_5
TTGGAACT
>Rosalind_6
ATGCCATT
>Rosalind_7
ATGGCACT
"""
    assert cons(fasta) == """ATGCAACT
A: 5 1 0 0 5 5 0 0
C: 0 0 1 4 2 0 6 1
G: 1 1 6 3 0 1 0 0
T: 1 5 0 0 0 1 1 6"""


def test_sign():
    from rosalind import sign
    lines = sign(2).splitlines()
    assert lines[0] == "8"
    assert len(lines) == 9
    assert set(tuple(l.split()) for l in lines[1:]) == {
        ("-1", "-2"), ("-1", "2"), ("1", "-2"), ("1", "2"),
        ("-2", "-1"), ("-2", "1"), ("2", "-1"), ("2", "1"),
    }


def test_grph():
    from rosalind import grph
    fasta = """>Rosalind_0498
AAATAAA
>Rosalind_2391
AAATTTT
>Rosalind_2323
TTTTCCC
>Rosalind_0442
AAATCCC
>Rosalind_5013
GGGTGGG
"""
    assert grph(fasta) == """Rosalind_0498 Rosalind_2391
Rosalind_0498 Rosalind_0442
Rosalind_2391 Rosalind_2323"""


def test_lcsm():
    from rosalind import lcsm
    fasta = """>Rosalind_1
GATTACA
>Rosalind_2
TAGACCA
>Rosalind_3
ATACA
"""
    motif = lcsm(fasta)
    # "AC" and "TA" are both longest common substrings here; either is valid.
    assert len(motif) == 2
    assert all(motif in sequence for sequence in ("GATTACA", "TAGACCA", "ATACA"))


def test_lia():
    from rosalind import lia
    assert round(lia(2, 1), 3) == 0.684


def test_splc():
    from rosalind import splc
    fasta = """>Rosalind_10
ATGGTCTACATAGCTGACAAACAGCACGTAGCAATCGGTCGAATCTCGAGAGGCATATGGTCACATGATCGGTCGAGCGTGTTTCAAAGTTTGCGCCTAG
>Rosalind_12
ATCGGTCGAA
>Rosalind_15
ATCGGTCGAGCGTGT
"""
    assert splc(fasta) == "MVYIADKQHVASREAYGHMFKVCA"


def test_lexf():
    from rosalind import lexf
    out = lexf("A C G T", 2).splitlines()
    assert len(out) == 16
    assert out[0] == "AA" and out[-1] == "TT"


def test_perm():
    from rosalind import perm
    lines = perm(3).splitlines()
    assert lines[0] == "6"
    assert lines[1] == "1 2 3" and lines[-1] == "3 2 1"


def test_prob():
    from rosalind import prob
    out = prob("ACGATACAA", [0.129, 0.287, 0.423, 0.476, 0.641, 0.742, 0.783])
    assert out == "-5.737 -5.217 -5.263 -5.360 -5.958 -6.628 -7.009"


def test_sseq():
    from rosalind import sseq
    fasta = """>Rosalind_14
ACGTACGTGACG
>Rosalind_18
GTA
"""
    indices = [int(x) for x in sseq(fasta).split()]
    s_string = "ACGTACGTGACG"
    # several index sets spell GTA in this string; check the one we return is valid
    assert "".join(s_string[i - 1] for i in indices) == "GTA"
    assert indices == sorted(indices)


def test_tree():
    from rosalind import tree
    assert tree(10, [(1, 2), (2, 8), (4, 10), (5, 9), (6, 10), (7, 9)]) == 3


def test_mrna():
    from rosalind import mrna
    assert mrna("MA") == 12


def test_lcsq():
    from rosalind import lcsq
    fasta = """>Rosalind_23
AACCTTGG
>Rosalind_64
ACACTGTGA
"""
    result = lcsq(fasta)
    assert len(result) == 6
    # check it is a subsequence of both
    for sequence in ("AACCTTGG", "ACACTGTGA"):
        it = iter(sequence)
        assert all(ch in it for ch in result)


def test_rstr():
    from rosalind import rstr
    # 1 - (1 - p)**(n - m + 1) is 0.68841 here; the problem prints 0.689, so the
    # test allows the last-digit difference rather than hiding it.
    assert abs(rstr(90000, 0.6, "ATAGCCGA") - 0.689) < 0.001


def test_kmp():
    from rosalind import kmp
    fasta = """>Rosalind_87
CAGCATGGTATCACAGCAGAG
"""
    assert kmp(fasta) == "0 0 0 1 2 0 0 0 0 0 0 1 2 1 2 3 4 5 3 0 0"


def test_orf():
    from rosalind import orf
    fasta = """>Rosalind_99
AGCCATGTAGCTAACTCAGGTTACATGGGGATGACCCCGCGACTTGGATTAGAGTCTCTTTTGGAATAAGCCTGAATGATCCGAGTAGCATCTCAG
"""
    expected = {"MLLGSFRLIPKETLIQVAGSSPCNLS", "M", "MGMTPRLGLESLLE", "MTPRLGLESLLE"}
    assert set(orf(fasta).splitlines()) == expected


def test_pdst():
    from rosalind import pdst
    fasta = """>Rosalind_9499
TTTCCATTTA
>Rosalind_0942
GATTCATTTC
>Rosalind_6568
TTTCCATTTT
>Rosalind_1833
GTTCCATTTA
"""
    assert pdst(fasta).splitlines()[0] == "0.00000 0.40000 0.10000 0.10000"


def test_lexv():
    from rosalind import lexv
    lines = lexv("D N A", 3).splitlines()
    assert len(lines) == 39
    assert lines[0] == "D" and lines[1] == "DD" and lines[-1] == "AAA"
    assert "DNA" in lines


def test_long():
    from rosalind import long
    fasta = """>Rosalind_56
ATTAGACCTG
>Rosalind_57
CCTGCCGGAA
>Rosalind_58
AGACCTGCCG
>Rosalind_59
GCCGGAATAC
"""
    assert long(fasta) == "ATTAGACCTGCCGGAATAC"


def test_edit():
    from rosalind import edit
    fasta = """>Rosalind_39
PLEASANTLY
>Rosalind_11
MEANLY
"""
    assert edit(fasta) == 5


def test_pmch():
    from rosalind import pmch
    fasta = """>Rosalind_23
AGCUAGUCAU
"""
    assert pmch(fasta) == 12


def test_mmch():
    from rosalind import mmch
    fasta = """>Rosalind_92
AUGCUUC
"""
    assert mmch(fasta) == 6


def test_cat():
    from rosalind import cat
    fasta = """>Rosalind_57
AUAU
"""
    assert cat(fasta) == 2


def test_motz():
    from rosalind import motz
    fasta = """>Rosalind_57
AUAU
"""
    assert motz(fasta) == 7


def test_tran():
    from rosalind import tran
    fasta = """>Rosalind_0209
GCAACGCACAACGAAAACCCTTAGGGACTGGATTATTTCGTGATCGTTGTAGTTATTGGA
AGTACGGGCATCAACCCAGTT
>Rosalind_2200
TTATCTGACAAAGAAAGCCGTCAACGGCTGGATAATTTCGCGATCGTGCTGGTTACTGGC
GGTACGAGTGTTCCTTTGGGT
"""
    assert tran(fasta) == "1.21428571429"


def test_lgis():
    from rosalind import lgis
    increasing, decreasing = lgis([5, 1, 4, 2, 3])
    assert increasing.split() == ["1", "2", "3"]
    values = [int(value) for value in decreasing.split()]
    assert len(values) == 3
    assert all(a > b for a, b in zip(values, values[1:]))
    assert values[0] == 5


def test_corr():
    from rosalind import corr
    fasta = """>Rosalind_52
TCATC
>Rosalind_44
TTCAT
>Rosalind_68
TCATC
>Rosalind_28
TGAAA
>Rosalind_95
GAGGA
>Rosalind_66
TTTCA
>Rosalind_33
ATCAA
>Rosalind_21
TTGAT
>Rosalind_18
TTTCC
"""
    # Same three corrections as the sample output; the problem does not fix an
    # order and the sample prints them in a different one, so compare as a set.
    assert set(corr(fasta).splitlines()) == {
        "TTCAT->TTGAT",
        "GAGGA->GATGA",
        "TTTCC->TTTCA",
    }


def test_nwck():
    from rosalind import nwck
    text = "(cat)dog;\ndog cat\n(dog,cat);\ndog cat"
    assert nwck(text) == "1\n2"


def test_aspc():
    from rosalind import aspc
    assert aspc(6, 3) == 42


def test_sset():
    from rosalind import sset
    assert sset(3) == 8


def test_kmer():
    from rosalind import kmer
    fasta = """>Rosalind_6431
CTTCGAAAGTTTGGGCCGAGTCTTACAGTCGGTCTTGAAGCAAAGTAACGAACTCCACGG
CCCTGACTACCGAACCAGTTGTGAGTACTCAACTGGGTGAGAGTGCAGTCCCTATTGAGT
TTCCGAGACTCACCGGGATTTTCGATCCAGCCTCAGTCCAGTCTTGTGGCCAACTCACCA
AATGACGTTGGAATATCCCTGTCTAGCTCACGCAGTACTTAGTAAGAGGTCGCTGCAGCG
GGGCAAGGAGATCGGAAAATGTGCTCTATATGCGACTAAAGCTCCTAACTTACACGTAGA
CTTGCCCGTGTTAAAAACTCGGCTCACATGCTGTCTGCGGCTGGCTGTATACAGTATCTA
CCTAATACCCTTCAGTTCGCCGCACAAAAGCTGGGAGTTACCGCGGAAATCACAG
"""
    expected = "4 1 4 3 0 1 1 5 1 3 1 2 2 1 2 0 1 1 3 1 2 1 3 1 1 1 1 2 2 5 1 3 0 2 2 1 1 1 1 3 1 0 0 1 5 5 1 5 0 2 0 2 1 2 1 1 1 2 0 1 0 0 1 1 3 2 1 0 3 2 3 0 0 2 0 8 0 0 1 0 2 1 3 0 0 0 1 4 3 2 1 1 3 1 2 1 3 1 2 1 2 1 1 1 2 3 2 1 1 0 1 1 3 2 1 2 6 2 1 1 1 2 3 3 3 2 3 0 3 2 1 1 0 0 1 4 3 0 1 5 0 2 0 1 2 1 3 0 1 2 2 1 1 0 3 0 0 4 5 0 3 0 2 1 1 3 0 3 2 2 1 1 0 2 1 0 2 2 1 2 0 2 2 5 2 2 1 1 2 1 2 2 2 2 1 1 3 4 0 2 1 1 0 1 2 2 1 1 1 5 2 0 3 2 1 1 2 2 3 0 3 0 1 3 1 2 3 0 2 1 2 2 1 2 3 0 1 2 3 1 1 3 1 0 1 1 3 0 2 1 2 2 0 2 1 1"
    assert kmer(fasta) == expected

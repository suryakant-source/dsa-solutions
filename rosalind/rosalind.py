"""Rosalind solutions: the first ten problems of the archive, in order.

Each function takes the sample dataset from the problem statement and returns
the sample output, which is what the tests assert.
"""

CODON_TABLE = {
    "UUU": "F", "UUC": "F", "UUA": "L", "UUG": "L",
    "CUU": "L", "CUC": "L", "CUA": "L", "CUG": "L",
    "AUU": "I", "AUC": "I", "AUA": "I", "AUG": "M",
    "GUU": "V", "GUC": "V", "GUA": "V", "GUG": "V",
    "UCU": "S", "UCC": "S", "UCA": "S", "UCG": "S",
    "CCU": "P", "CCC": "P", "CCA": "P", "CCG": "P",
    "ACU": "T", "ACC": "T", "ACA": "T", "ACG": "T",
    "GCU": "A", "GCC": "A", "GCA": "A", "GCG": "A",
    "UAU": "Y", "UAC": "Y", "UAA": "*", "UAG": "*",
    "CAU": "H", "CAC": "H", "CAA": "Q", "CAG": "Q",
    "AAU": "N", "AAC": "N", "AAA": "K", "AAG": "K",
    "GAU": "D", "GAC": "D", "GAA": "E", "GAG": "E",
    "UGU": "C", "UGC": "C", "UGA": "*", "UGG": "W",
    "CGU": "R", "CGC": "R", "CGA": "R", "CGG": "R",
    "AGU": "S", "AGC": "S", "AGA": "R", "AGG": "R",
    "GGU": "G", "GGC": "G", "GGA": "G", "GGG": "G",
}

COMPLEMENT = str.maketrans("ACGT", "TGCA")


def dna(s):
    s = s.strip()
    return "%d %d %d %d" % (s.count("A"), s.count("C"), s.count("G"), s.count("T"))


def rna(t):
    return t.strip().replace("T", "U")


def revc(s):
    return s.strip().translate(COMPLEMENT)[::-1]


def fib(n, k):
    a, b = 1, 1
    for _ in range(n - 2):
        a, b = b, b + k * a
    return b


def hamm(s, t):
    s, t = s.strip(), t.strip()
    return sum(1 for a, b in zip(s, t) if a != b)


def parse_fasta(text):
    records = {}
    name = None
    for line in text.strip().splitlines():
        if line.startswith(">"):
            name = line[1:].strip()
            records[name] = []
        elif name is not None:
            records[name].append(line.strip())
    return {k: "".join(v) for k, v in records.items()}


def gc_content(sequence):
    if not sequence:
        return 0.0
    return 100.0 * (sequence.count("G") + sequence.count("C")) / len(sequence)


def gc(fasta):
    best = None
    for name, sequence in parse_fasta(fasta).items():
        content = gc_content(sequence)
        if best is None or content > best[1]:
            best = (name, content)
    return "%s\n%.6f" % best


def prot(rna_string):
    rna_string = rna_string.strip()
    protein = []
    for i in range(0, len(rna_string) - 2, 3):
        amino = CODON_TABLE.get(rna_string[i:i + 3], "*")
        if amino == "*":
            break
        protein.append(amino)
    return "".join(protein)


def subs(s, t):
    s, t = s.strip(), t.strip()
    positions = []
    start = s.find(t)
    while start != -1:
        positions.append(start + 1)
        start = s.find(t, start + 1)
    return " ".join(str(p) for p in positions)


def iprb(k, m, n):
    """Probability that two random individuals produce a dominant phenotype."""
    total = k + m + n
    pairs = total * (total - 1)
    # heterozygote x recessive gives a recessive phenotype half the time, so the
    # unordered pair counts carry a factor of 2 for that combination.
    recessive = m * (m - 1) * 0.25 + 2 * m * n * 0.5 + n * (n - 1) * 1.0
    return 1 - recessive / pairs


def iev(a, b, c, d, e, f):
    """Expected number of dominant-phenotype offspring, two per couple."""
    return 2 * (a * 1.0 + b * 1.0 + c * 1.0 + d * 0.75 + e * 0.5 + f * 0.0)


# --- PRTM: calculating protein mass --------------------------------------

MONOISOTOPIC = {
    "A": 71.03711, "C": 103.00919, "D": 115.02694, "E": 129.04259,
    "F": 147.06841, "G": 57.02146, "H": 137.05891, "I": 113.08406,
    "K": 128.09496, "L": 113.08406, "M": 131.04049, "N": 114.04293,
    "P": 97.05276, "Q": 128.05858, "R": 156.10111, "S": 87.03203,
    "T": 101.04768, "V": 99.06841, "W": 186.07931, "Y": 163.06333,
}


def prtm(protein):
    return sum(MONOISOTOPIC[aa] for aa in protein.strip())


# --- FIBD: mortal Fibonacci rabbits --------------------------------------

def fibd(n, m):
    """Pairs alive at generation n when each pair lives m months."""
    ages = [0] * m
    ages[0] = 1
    for _ in range(n - 1):
        newborns = sum(ages[1:])
        ages = [newborns] + ages[:-1]
    return sum(ages)


# --- REVP: locating restriction sites ------------------------------------

def revp(fasta):
    sequence = list(parse_fasta(fasta).values())[0]
    out = []
    for start in range(len(sequence)):
        for length in range(4, 13):
            chunk = sequence[start:start + length]
            if len(chunk) == length and chunk == revc(chunk):
                out.append("%d %d" % (start + 1, length))
    return "\n".join(out)


# --- CONS: consensus and profile -----------------------------------------

def cons(fasta):
    sequences = list(parse_fasta(fasta).values())
    width = len(sequences[0])
    profile = {base: [0] * width for base in "ACGT"}
    for sequence in sequences:
        for i, base in enumerate(sequence):
            profile[base][i] += 1
    consensus = "".join(
        max("ACGT", key=lambda base: profile[base][i]) for i in range(width)
    )
    lines = [consensus]
    for base in "ACGT":
        lines.append("%s: %s" % (base, " ".join(str(n) for n in profile[base])))
    return "\n".join(lines)


# --- SIGN: enumerating oriented gene orderings ---------------------------

def sign(n):
    from itertools import permutations, product

    orderings = []
    for perm in permutations(range(1, n + 1)):
        for signs in product((1, -1), repeat=n):
            orderings.append([signed * sign_ for signed, sign_ in zip(perm, signs)])
    lines = [str(len(orderings))]
    lines.extend(" ".join(str(x) for x in ordering) for ordering in orderings)
    return "\n".join(lines)


# --- GRPH: overlap graphs ------------------------------------------------

def grph(fasta):
    records = parse_fasta(fasta)
    names = list(records)
    edges = []
    for a in names:
        for b in names:
            if a == b:
                continue
            if records[a][-3:] == records[b][:3]:
                edges.append("%s %s" % (a, b))
    return "\n".join(edges)


# --- LCSM: finding a shared motif ----------------------------------------

def lcsm(fasta):
    sequences = list(parse_fasta(fasta).values())
    shortest = min(sequences, key=len)
    best = ""
    for start in range(len(shortest)):
        for end in range(start + len(best) + 1, len(shortest) + 1):
            candidate = shortest[start:end]
            if all(candidate in sequence for sequence in sequences):
                if len(candidate) > len(best):
                    best = candidate
            else:
                break
    return best


# --- LIA: independent alleles --------------------------------------------

def lia(k, n):
    """Probability of at least n AaBb offspring from AaBb x AaBb, 2**k children."""
    from math import comb

    children = 2 ** k
    p = 0.25
    return sum(comb(children, i) * p ** i * (1 - p) ** (children - i) for i in range(n, children + 1))


# --- SPLC: RNA splicing --------------------------------------------------

def splc(fasta):
    sequences = list(parse_fasta(fasta).values())
    dna_string = sequences[0]
    for intron in sequences[1:]:
        dna_string = dna_string.replace(intron, "")
    return prot(rna(dna_string))


# --- LEXF: enumerating k-mers lexicographically --------------------------

def lexf(alphabet, n):
    from itertools import product

    letters = alphabet.split()
    return "\n".join("".join(combo) for combo in product(letters, repeat=n))


# --- PERM: enumerating gene orderings ------------------------------------

def perm(n):
    from itertools import permutations

    orderings = list(permutations(range(1, n + 1)))
    lines = [str(len(orderings))]
    lines.extend(" ".join(str(x) for x in ordering) for ordering in orderings)
    return "\n".join(lines)


# --- PROB: introduction to random strings --------------------------------

def prob(dna_string, gc_values):
    import math

    dna_string = dna_string.strip()
    results = []
    for value in gc_values:
        log_probability = 0.0
        for base in dna_string:
            p = value / 2 if base in "GC" else (1 - value) / 2
            log_probability += math.log10(p)
        results.append("%.3f" % log_probability)
    return " ".join(results)


# --- SSEQ: finding a spliced motif ---------------------------------------

def sseq(fasta):
    sequences = list(parse_fasta(fasta).values())
    s, t = sequences[0], sequences[1]
    positions = []
    index = 0
    for base in t:
        index = s.index(base, index) + 1
        positions.append(index)
    return " ".join(str(p) for p in positions)


# --- TREE: completing a tree ---------------------------------------------

def tree(n, edges):
    return n - 1 - len(edges)


# --- MRNA: inferring mRNA from protein -----------------------------------

def mrna(protein):
    counts = {}
    for codon, amino in CODON_TABLE.items():
        counts[amino] = counts.get(amino, 0) + 1
    total = 1
    for amino in protein.strip():
        total = total * counts[amino] % 1_000_000
    return total * counts["*"] % 1_000_000


# --- LCSQ: longest common subsequence ------------------------------------

def lcsq(fasta):
    sequences = list(parse_fasta(fasta).values())
    a, b = sequences[0], sequences[1]
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) - 1, -1, -1):
        for j in range(len(b) - 1, -1, -1):
            if a[i] == b[j]:
                table[i][j] = table[i + 1][j + 1] + 1
            else:
                table[i][j] = max(table[i + 1][j], table[i][j + 1])
    out = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            out.append(a[i])
            i += 1
            j += 1
        elif table[i + 1][j] >= table[i][j + 1]:
            i += 1
        else:
            j += 1
    return "".join(out)


# --- RSTR: matching random motifs ----------------------------------------

def rstr(n, gc, motif):
    probability = 1.0
    for base in motif.strip():
        probability *= gc / 2 if base in "GC" else (1 - gc) / 2
    return 1 - (1 - probability) ** (n - len(motif) + 1)


# --- KMP: failure array --------------------------------------------------

def kmp(fasta):
    sequence = list(parse_fasta(fasta).values())[0]
    failure = [0] * len(sequence)
    k = 0
    for i in range(1, len(sequence)):
        while k and sequence[i] != sequence[k]:
            k = failure[k - 1]
        if sequence[i] == sequence[k]:
            k += 1
        failure[i] = k
    return " ".join(str(x) for x in failure)


# --- ORF: open reading frames --------------------------------------------

def _proteins_from_frame(sequence, frame):
    proteins = set()
    for start in range(frame, len(sequence) - 2, 3):
        if sequence[start:start + 3] != "AUG":
            continue
        protein = []
        for i in range(start, len(sequence) - 2, 3):
            amino = CODON_TABLE.get(sequence[i:i + 3], "*")
            if amino == "*":
                if protein:
                    proteins.add("".join(protein))
                break
            protein.append(amino)
    return proteins


def orf(fasta):
    dna_string = list(parse_fasta(fasta).values())[0]
    candidates = set()
    for strand in (dna_string, revc(dna_string)):
        rna_string = rna(strand)
        for frame in range(3):
            candidates |= _proteins_from_frame(rna_string, frame)
    return "\n".join(sorted(candidates))


# --- PDST: creating a distance matrix ------------------------------------

def pdst(fasta):
    sequences = list(parse_fasta(fasta).values())
    rows = []
    for a in sequences:
        row = []
        for b in sequences:
            differences = sum(1 for x, y in zip(a, b) if x != y)
            row.append("%.5f" % (differences / len(a)))
        rows.append(" ".join(row))
    return "\n".join(rows)


# --- LEXV: ordering strings of varying length ----------------------------

def lexv(alphabet, n):
    """Every non-empty string of length at most n, in the given alphabet order."""
    letters = alphabet.split()

    def order(char):
        return letters.index(char)

    out = []

    def build(prefix):
        if len(prefix) == n:
            return
        for letter in letters:
            out.append(prefix + letter)
            build(prefix + letter)

    build("")
    out.sort(key=lambda word: [order(c) for c in word])
    return "\n".join(out)


# --- LONG: genome assembly as a shortest superstring --------------------

def long(fasta):
    fragments = list(parse_fasta(fasta).values())
    assembled = fragments[0]
    remaining = fragments[1:]
    while remaining:
        best = None
        for fragment in remaining:
            for overlap in range(min(len(assembled), len(fragment)), 0, -1):
                if assembled.endswith(fragment[:overlap]):
                    if best is None or overlap > best[0]:
                        best = (overlap, fragment)
                    break
        if best is None:
            break
        assembled += best[1][best[0]:]
        remaining.remove(best[1])
    return assembled


# --- EDIT: edit distance -------------------------------------------------

def edit(fasta):
    sequences = list(parse_fasta(fasta).values())
    a, b = sequences[0], sequences[1]
    previous = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        current = [i]
        for j, cb in enumerate(b, 1):
            current.append(min(
                previous[j] + 1,
                current[j - 1] + 1,
                previous[j - 1] + (ca != cb),
            ))
        previous = current
    return previous[-1]


def _rna_sequence(fasta):
    sequences = list(parse_fasta(fasta).values())
    return sequences[0].strip().replace("T", "U")


def pmch(fasta):
    """Perfect matchings: (count of A)! * (count of C)! when A==U and C==G."""
    from math import factorial

    sequence = _rna_sequence(fasta)
    return factorial(sequence.count("A")) * factorial(sequence.count("C"))


def mmch(fasta):
    """Maximum matchings: choose which of the larger set to leave out, then pair."""
    from math import comb, factorial

    sequence = _rna_sequence(fasta)
    total = 1
    for left, right in (("A", "U"), ("C", "G")):
        small, large = sorted((sequence.count(left), sequence.count(right)))
        total *= comb(large, small) * factorial(small)
    return total


def _pair(a, b):
    return (a, b) in {("A", "U"), ("U", "A"), ("C", "G"), ("G", "C")}


def cat(fasta, modulus=1000000):
    """Noncrossing perfect matchings, counted by dynamic programming."""
    sequence = _rna_sequence(fasta)
    n = len(sequence)
    if n % 2:
        return 0
    table = [[0] * n for _ in range(n)]

    def count(start, end):
        if start > end:
            return 1
        if table[start][end]:
            return table[start][end]
        total = 0
        for partner in range(start + 1, end + 1, 2):
            if _pair(sequence[start], sequence[partner]):
                total += count(start + 1, partner - 1) * count(partner + 1, end)
        table[start][end] = total % modulus
        return table[start][end]

    return count(0, n - 1) % modulus


def motz(fasta, modulus=1000000):
    """Noncrossing matchings of any size: a nucleotide may stay unpaired."""
    sequence = _rna_sequence(fasta)
    n = len(sequence)
    table = [[None] * n for _ in range(n)]

    def count(start, end):
        if start >= end:
            return 1
        if table[start][end] is not None:
            return table[start][end]
        total = count(start + 1, end)
        for partner in range(start + 1, end + 1):
            if _pair(sequence[start], sequence[partner]):
                total += count(start + 1, partner - 1) * count(partner + 1, end)
        table[start][end] = total % modulus
        return table[start][end]

    return count(0, n - 1) % modulus


def tran(fasta, places=11):
    """Transitions over transversions, as the sample output prints it."""
    sequences = list(parse_fasta(fasta).values())
    first, second = sequences[0].strip(), sequences[1].strip()
    transitions = transversions = 0
    for a, b in zip(first, second):
        if a == b:
            continue
        if {a, b} in ({"A", "G"}, {"C", "T"}):
            transitions += 1
        else:
            transversions += 1
    if transversions == 0:
        return "0" if transitions == 0 else "inf"
    return f"{transitions / transversions:.{places}f}"


def lgis(numbers):
    """Longest increasing subsequence, then longest decreasing one.

    Both directions can have several valid answers for a general input; the DP
    below returns one of them, which is what the archive accepts.
    """
    from bisect import bisect_left

    def longest(sequence, increasing):
        tails = []
        tail_index = []
        previous = [None] * len(sequence)
        for index, value in enumerate(sequence):
            probe = value if increasing else -value
            position = bisect_left(tails, probe)
            if position == len(tails):
                tails.append(probe)
                tail_index.append(index)
            else:
                tails[position] = probe
                tail_index[position] = index
            previous[index] = tail_index[position - 1] if position > 0 else None

        result = []
        cursor = tail_index[-1] if tail_index else None
        while cursor is not None:
            result.append(sequence[cursor])
            cursor = previous[cursor]
        return list(reversed(result))

    return " ".join(map(str, longest(numbers, True))), " ".join(
        map(str, longest(numbers, False))
    )


def _reverse_complement(sequence):
    table = str.maketrans("ACGT", "TGCA")
    return sequence.translate(table)[::-1]


def corr(fasta):
    """Correct the reads that differ by one nucleotide from a correct read."""
    reads = list(parse_fasta(fasta).values())
    counts = {}
    for read in reads:
        counts[read] = counts.get(read, 0) + 1

    # A read and its reverse complement are both correct when the pair turns up
    # at least twice in total; a pair seen only once is where the error sits.
    correct = set()
    for read in counts:
        partner = _reverse_complement(read)
        if counts.get(read, 0) + counts.get(partner, 0) >= 2:
            # Both members of the pair are correct, even if one of them only
            # exists as the reverse complement of a read in the dataset.
            correct.add(read)
            correct.add(partner)

    corrections = []
    for read in counts:
        if read in correct:
            continue
        for candidate in correct:
            if len(candidate) != len(read):
                continue
            differences = sum(a != b for a, b in zip(read, candidate))
            if differences == 1:
                corrections.append(f"{read}->{candidate}")
                break
    return "\n".join(sorted(corrections))


def nwck(text):
    """Distances between pairs of nodes in a Newick tree."""
    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]

    def parse(tree, position, adjacency):
        children = []
        if tree[position] == "(":
            position += 1
            while True:
                child, position = parse(tree, position, adjacency)
                children.append(child)
                if position < len(tree) and tree[position] == ",":
                    position += 1
                    continue
                break
            position += 1  # step over ")"

        start = position
        while position < len(tree) and tree[position] not in "(),;":
            position += 1
        name = tree[start:position].strip()

        adjacency.setdefault(name, set())
        for child in children:
            adjacency[name].add(child)
            adjacency[child].add(name)
        return name, position

    answers = []
    index = 0
    while index < len(lines):
        tree = lines[index].rstrip(";")
        start, end = lines[index + 1].split()
        index += 2

        adjacency = {}
        parse(tree, 0, adjacency)

        distances = {start: 0}
        queue = [start]
        while queue:
            current = queue.pop(0)
            for neighbour in adjacency.get(current, ()):
                if neighbour not in distances:
                    distances[neighbour] = distances[current] + 1
                    queue.append(neighbour)
        answers.append(str(distances.get(end, -1)))
    return "\n".join(answers)


def aspc(n, m, modulus=1000000):
    """Number of subsets of an n-element set with at least m elements."""
    from math import comb

    return sum(comb(n, k) for k in range(m, n + 1)) % modulus


def sset(n, modulus=1000000):
    """Number of subsets of an n-element set, modulo one million."""
    return pow(2, n, modulus)


def kmer(fasta, size=4):
    """Counts of every k-mer, in lexicographic order over A, C, G, T."""
    from itertools import product

    sequences = parse_fasta(fasta)
    sequence = "".join(sequences.values()).strip()
    counts = {}
    for start in range(len(sequence) - size + 1):
        kmer_ = sequence[start:start + size]
        counts[kmer_] = counts.get(kmer_, 0) + 1
    return " ".join(
        str(counts.get("".join(chars), 0))
        for chars in product("ACGT", repeat=size)
    )

import base64
import pathlib
import random as pyrandom

import pytest

from cryptopals import set3
from cryptopals.mt19937 import MT19937, temper, untemper
from cryptopals.util import ctr, rand_bytes

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"


def test_c17_padding_oracle_decrypts_all_strings():
    oracle = set3.PaddingOracle()
    recovered = set3.c17_decrypt_all(oracle)
    expected = [base64.b64decode(s) for s in set3.C17_STRINGS]
    assert recovered == expected


def test_c18_ctr_decrypt():
    pt = set3.c18_decrypt(set3.C18_CIPHERTEXT)
    assert pt.startswith(b"Yo, VIP Let's kick it Ice, Ice, baby")
    assert all(32 <= b < 127 or b == 10 for b in pt)


def test_c18_roundtrip():
    key = b"YELLOW SUBMARINE"
    msg = b"CTR mode encrypts a counter and XORs the keystream."
    nonce = (7).to_bytes(8, "little")
    assert ctr(key, nonce, ctr(key, nonce, msg)) == msg


def test_c19_break_fixed_nonce_ctr():
    ciphertexts = set3.c19_encrypt_lines()
    plaintexts = set3.c19_plaintexts()
    recovered = set3.break_fixed_nonce_ctr(ciphertexts)
    correct = sum(1 for r, p in zip(recovered, plaintexts) for a, b in zip(r, p) if a == b)
    total = sum(len(p) for p in plaintexts)
    assert correct / total > 0.90, correct / total


def test_c20_break_fixed_nonce_ctr_statistically():
    lines = [base64.b64decode(l) for l in (DATA / "20.txt").read_text().split() if l]
    shortest = min(len(l) for l in lines)
    plaintexts = [l[:shortest] for l in lines]
    ciphertexts = set3.c20_encrypt_lines(plaintexts)
    recovered = set3.break_fixed_nonce_ctr(ciphertexts, max_len=shortest)
    correct = sum(1 for r, p in zip(recovered, plaintexts) for a, b in zip(r, p) if a == b)
    total = sum(len(p) for p in plaintexts)
    assert correct / total > 0.95, correct / total


def test_c21_matches_cpython_mt19937():
    """Cross-check the generator against CPython's own MT19937 core."""
    ref = pyrandom.Random()
    ref.seed(1234)
    state = list(ref.getstate()[1][:624])
    gen = MT19937(0)
    gen.mt = state
    gen.index = 624
    assert [gen.extract() for _ in range(50)] == [ref.getrandbits(32) for _ in range(50)]


def test_temper_untemper_roundtrip():
    rng = pyrandom.Random(99)
    for _ in range(200):
        y = rng.getrandbits(32)
        assert untemper(temper(y)) == y


def test_c22_crack_time_seed():
    seed, output = set3.c22_seed_from_time()
    assert set3.c22_crack_seed(output, now=seed + 5, window=300) == seed


def test_c23_clone_from_outputs():
    gen = MT19937(4242)
    outputs = [gen.extract() for _ in range(624)]
    clone = set3.c23_clone(outputs)
    assert [clone.extract() for _ in range(10)] == [gen.extract() for _ in range(10)]


def test_c24_recover_16_bit_seed():
    seed = 0x1337
    _, ciphertext = set3.c24_encrypt(b"A" * 14 + b"secret message", seed)
    found, offset = set3.c24_recover_seed(ciphertext)
    assert found == seed
    assert offset is not None

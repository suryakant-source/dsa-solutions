import pathlib
import random

import pytest

from cryptopals import set2
from cryptopals.set2 import ECBAppendOracle, C12_PLAINTEXT
from cryptopals.util import b64_lines_to_bytes, cbc_encrypt, pkcs7_pad

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"


def test_c9_pkcs7_pad():
    assert set2.c9_pad(b"YELLOW SUBMARINE", 20) == b"YELLOW SUBMARINE\x04\x04\x04\x04"
    assert set2.c9_pad(b"1234", 4) == b"1234\x04\x04\x04\x04"


def test_c10_cbc_decrypt():
    key = b"YELLOW SUBMARINE"
    ct = b64_lines_to_bytes((DATA / "10.txt").read_text())
    pt = set2.c10_decrypt(key, bytes(16), ct)
    assert pt.startswith(b"I'm back and I'm ringin' the bell")


def test_c10_roundtrip():
    key = b"YELLOW SUBMARINE"
    iv = bytes(range(16))
    msg = b"the quick brown fox jumps over the lazy dog"
    assert set2.c10_decrypt(key, iv, cbc_encrypt(key, iv, msg)) == msg


def test_c11_detection_oracle():
    rng = random.Random(1234)
    plaintext = b"A" * 64
    for _ in range(100):
        mode, ct = set2.encryption_oracle_c11(plaintext, rng)
        assert set2.detect_block_mode(ct) == mode


def test_c12_byte_at_a_time_ecb():
    oracle = ECBAppendOracle()
    assert oracle(b"")  # oracle works
    recovered = set2.c12_break(oracle)
    assert recovered == C12_PLAINTEXT
    assert b"Rollin' in my 5.0" in recovered


def test_c13_ecb_cut_and_paste():
    forged, profile = set2.c13_forge_admin()
    assert profile["role"] == "admin"
    assert profile["email"] == "A" * 13


def test_c14_byte_at_a_time_ecb_with_prefix():
    oracle = ECBAppendOracle(prefix=bytes(random.Random(7).randrange(1, 32)))
    recovered = set2.c14_break(oracle)
    assert recovered == C12_PLAINTEXT


def test_c15_pkcs7_validation():
    assert set2.c15_validate(b"ICE ICE BABY\x04\x04\x04\x04")
    assert not set2.c15_validate(b"ICE ICE BABY\x05\x05\x05\x05")
    assert not set2.c15_validate(b"ICE ICE BABY\x01\x02\x03\x04")
    assert not set2.c15_validate(b"ICE ICE BABY" + bytes([16]) * 16)


def test_c16_cbc_bitflip():
    plain = set2.c16_encrypt(b"hello;admin=false")
    assert not set2.c16_is_admin(plain)
    forged = set2.c16_forge()
    assert set2.c16_is_admin(forged)

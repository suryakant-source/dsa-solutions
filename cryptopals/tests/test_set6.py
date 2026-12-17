import hashlib

import pytest

from cryptopals import set6
from cryptopals.set5 import RSA


def test_c41_unpadded_recovery():
    key = RSA(512)
    message = b"this is the plaintext"
    block = b"\x00" + message
    m = int.from_bytes(block, "big")
    oracle = set6.RecoveryOracle(key)
    ciphertext = key.encrypt_int(m)
    recovered = set6.c41_recover(oracle, key, ciphertext)
    assert recovered == m


def test_c42_e3_signature_forgery():
    key = RSA(1024, e=3)
    message = b"hi mom"
    signature = set6.c42_forge(key, message)
    assert set6.c42_lax_verify(key, message, signature)


def test_c43_dsa_key_recovery_from_known_nonce():
    dsa = set6.DSA()
    message = b"hello dsa"
    r, s, k = dsa.sign(message)
    assert set6.c43_recover_key_from_nonce(dsa, message, r, s, k) == dsa.x


def test_c44_dsa_nonce_reuse():
    dsa = set6.DSA()
    k = 123456789
    m1, m2 = b"message one", b"message two"
    r1, s1, _ = dsa.sign(m1, k=k)
    r2, s2, _ = dsa.sign(m2, k=k)
    assert r1 == r2
    recovered_k, recovered_x = set6.c44_recover_nonce_from_repeated_nonce(dsa, m1, r1, s1, m2, r2, s2)
    assert recovered_k == k
    assert recovered_x == dsa.x


def test_c45_tampered_dsa_parameters():
    """g = 0 makes y = 0, so v is always 0 and (r=0, s=1) verifies for any
    message on a verifier that does not range-check r."""
    verify, message, forged = set6.c45_tampered_signature()
    assert verify(message, *forged)
    assert verify(b"a completely different message", *forged)


def test_c46_parity_oracle():
    key = RSA(256)
    message = b"parity"
    block = b"\x00" + message
    m = int.from_bytes(block, "big")
    ciphertext = key.encrypt_int(m)
    oracle = set6.ParityOracle(key)
    assert set6.c46_parity_attack(oracle, key, ciphertext) == m

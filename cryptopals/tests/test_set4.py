import os

import pytest

from cryptopals import set4
from cryptopals.hashes import hmac_sha1, md4, sha1


def test_c25_ctr_edit_recovers_plaintext():
    plaintext = b"the quick brown fox jumps over the lazy dog" * 3
    editor = set4.CTRFileEditor(plaintext)
    assert set4.c25_recover(editor) == plaintext


def test_c26_ctr_bitflip():
    assert not set4.c26_is_admin(set4.c26_encrypt(b"hello;admin=false"))
    assert set4.c26_is_admin(set4.c26_forge())


def test_c27_recover_key_from_iv_key():
    oracle = set4.CBCIVKeyOracle()
    assert set4.c27_recover_key(oracle) == oracle.key


def test_c28_sha1_keyed_mac():
    key = b"secret"
    mac = set4.c28_sha1_mac(key, b"message")
    assert mac == sha1(key + b"message")
    assert set4.c28_verify(key, b"message", mac)
    assert not set4.c28_verify(key, b"message!", mac)


def test_c29_length_extension_forgery():
    key = b"YELLOW SUBMARINE"
    message = b"comment1=cooking%20MCs;userdata=foo"
    mac = set4.c28_sha1_mac(key, message)
    assert set4.c28_verify(key, message, mac)
    forged, forged_mac = set4.c29_forge(mac, message, len(key))
    assert b";admin=true" in forged
    assert set4.c28_verify(key, forged, forged_mac)


def test_c30_md4_length_extension_forgery():
    key = b"YELLOW SUBMARINE"
    message = b"comment1=cooking%20MCs;userdata=foo"
    mac = set4.c30_md4_mac(key, message)
    assert set4.c30_verify(key, message, mac)
    forged, forged_mac = set4.c30_forge(mac, message, len(key))
    assert set4.c30_verify(key, forged, forged_mac)


def test_c31_timing_attack():
    server = set4.HMACServer(delay=1e-4, digest_len=12)
    message = b"the quick brown fox"
    recovered = set4.c31_timing_attack(server, message, samples=3)
    assert recovered == server.signature(message)


def test_c32_timing_attack_with_jitter():
    """A noisier server: the same leak, more samples, and the minimum of each
    set of timings to cut the scheduling noise."""
    server = set4.HMACServer(delay=1e-4, jitter=1e-4, digest_len=10)
    message = b"the quick brown fox"
    recovered = set4.c32_timing_attack(server, message, samples=8)
    assert recovered == server.signature(message)

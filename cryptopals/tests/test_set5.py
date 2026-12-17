import pytest

from cryptopals import set5


def test_c33_dh_agrees():
    alice, bob = set5.c33_dh()
    assert alice == bob
    assert alice not in (0, 1)


def test_c34_mitm_recovers_session():
    key, decrypted, original = set5.c34_mitm()
    assert decrypted == original


def test_c35_malicious_g():
    s1, sp, spm1 = set5.c35_malicious_g()
    assert s1 == 1
    assert sp == 0
    assert spm1 in (1, set5.N_DH - 1)


def test_c36_srp_accepts_correct_password():
    assert set5.c36_srp_roundtrip(b"hunter2", b"hunter2") is True


def test_c36_srp_rejects_wrong_password():
    assert set5.c36_srp_roundtrip(b"hunter2", b"hunter3") is False


def test_c37_zero_key_attack():
    assert set5.c37_zero_key_attack() is True


def test_c38_offline_dictionary_attack():
    assert set5.c38_offline_dictionary_attack(b"hunter2") == b"hunter2"


def test_c39_rsa_roundtrip():
    key = set5.RSA(512)
    message = b"RSA without padding is deterministic"
    assert key.decrypt(key.encrypt(message)) == message


def test_c40_broadcast_attack():
    message = b"the same secret to three recipients"
    recovered, original = set5.c40_broadcast_attack(message, bits=512)
    assert recovered == original

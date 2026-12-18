import os

from cryptopals import set8


def test_c54_stream_cipher_round_trip():
    seed = 12345
    plaintext = b"the quick brown fox jumps over the lazy dog"
    ciphertext = set8.c54_stream_encrypt(seed, plaintext)
    assert ciphertext != plaintext
    assert set8.c54_stream_encrypt(seed, ciphertext) == plaintext


def test_c54_recovers_seed_from_ciphertext_only():
    # The full challenge space is 2**16; a 2**12 window keeps the test quick
    # while exercising exactly the same code path.
    seed = 4093
    messages = [
        b"message one, all printable ascii",
        b"a second message with the same stream",
        b"and a third one for good measure",
    ]
    ciphertexts = [set8.c54_stream_encrypt(seed, m) for m in messages]
    assert set8.c54_recover_seed(ciphertexts, seed_space=1 << 12) == seed


def test_c54_known_plaintext_pins_the_seed():
    seed = 7
    plaintext = b"known plaintext"
    ciphertext = set8.c54_stream_encrypt(seed, plaintext)
    assert set8.c54_seed_from_known_plaintext(plaintext, ciphertext) == seed


def test_c54_keystream_from_recovered_blocks():
    blocks = [0xDEADBEEF, 0x01020304]
    keystream = set8.c54_fixed_keystream_blocks(blocks, 8)
    assert keystream == bytes.fromhex("efbeadde04030201")

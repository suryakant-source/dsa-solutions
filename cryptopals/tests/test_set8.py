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


def test_rc4_round_trip():
    key = b"key"
    plaintext = b"plaintext that stays secret"
    ciphertext = set8.rc4(key, plaintext)
    assert ciphertext != plaintext
    assert set8.rc4(key, ciphertext) == plaintext


def test_rc4_known_vector():
    # The canonical published example: key "Key", plaintext "Plaintext".
    assert set8.rc4(b"Key", b"Plaintext").hex() == "bbf316e8d940af0ad3"


def test_c56_second_byte_bias():
    counts = set8.c56_keystream_byte_counts(samples=8192, position=1, seed=1)
    uniform = 8192 / 256
    assert counts[0] > 1.4 * uniform
    assert sum(counts) == 8192


def test_c56_first_byte_is_unbiased():
    # The bias lives on the second byte; the first stays near uniform.
    counts = set8.c56_keystream_byte_counts(samples=8192, position=0, seed=2)
    uniform = 8192 / 256
    assert 0.7 * uniform < counts[0] < 1.3 * uniform


def test_c56_recovers_shared_plaintext_byte():
    import random

    rng = random.Random(7)
    plaintext = b"the same bytes every single time"
    ciphertexts = []
    for _ in range(8000):
        key = bytes(rng.randrange(256) for _ in range(16))
        ciphertexts.append(set8.rc4(key, plaintext))
    byte, share = set8.c56_recover_byte(ciphertexts, position=1)
    assert byte == plaintext[1]
    # The biased byte turns up about twice as often as uniform (2/256 vs 1/256),
    # so the winning share is small: roughly 0.8%, not a majority.
    assert share > 0.005

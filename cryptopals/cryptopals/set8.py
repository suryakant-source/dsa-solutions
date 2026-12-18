"""Set 8: Mersenne Twister as a stream cipher, and what a 16-bit seed buys you.

Challenge 54, "Nostradamus", is a ciphertext-only attack: the same MT19937
stream is reused for many messages whose plaintexts are ordinary printable
text, and the only unknown is the seed.  Because the seed space is 16 bits,
you can simply try every seed and keep the one whose keystream decrypts every
message to printable ASCII.

The oracle used here is the challenge's own construction: the plaintexts are
ASCII, so a candidate seed is wrong as soon as one decrypted byte is not
printable text.  Two bytes are enough in practice; the code checks the whole
message once a candidate survives the cheap filter.
"""

from .mt19937 import MT19937, mt_stream_keystream, mt_stream_encrypt

PRINTABLE = frozenset(range(0x20, 0x7F)) | {0x0A, 0x09}


def c54_stream_encrypt(seed, plaintext):
    """The challenge's cipher: MT19937 keystream, little-endian, one stream per seed."""
    return mt_stream_encrypt(seed, plaintext)


def _looks_printable(data):
    return all(byte in PRINTABLE for byte in data)


def c54_recover_seed(ciphertexts, seed_space=1 << 16, filter_bytes=2):
    """Recover a 16-bit MT19937 seed from ciphertexts of printable plaintext.

    `seed_space` bounds the brute force (the challenge fixes it at 2**16).
    `filter_bytes` is how many leading bytes a candidate must decrypt to
    printable text before the whole message is checked.
    """
    if not ciphertexts:
        raise ValueError("need at least one ciphertext")

    first = ciphertexts[0]
    head = first[:filter_bytes]
    for seed in range(seed_space):
        keystream = mt_stream_keystream(seed, filter_bytes)
        candidate = bytes(a ^ b for a, b in zip(head, keystream))
        if not _looks_printable(candidate):
            continue
        if all(
            _looks_printable(mt_stream_encrypt(seed, message))
            for message in ciphertexts
        ):
            return seed
    raise ValueError("no seed in the searched space decrypts every message")


def c54_fixed_keystream_blocks(blocks, length):
    """Build a keystream from 32-bit blocks recovered out of order (challenge 54's other half)."""
    out = bytearray()
    for block in blocks:
        out.extend(int(block).to_bytes(4, "little"))
    return bytes(out[:length])


def c54_seed_from_known_plaintext(plaintext, ciphertext):
    """Sanity helper: the seed a known-plaintext pair pins down."""
    if len(plaintext) != len(ciphertext):
        raise ValueError("lengths differ")
    target = bytes(a ^ b for a, b in zip(plaintext, ciphertext))
    for seed in range(1 << 16):
        if mt_stream_keystream(seed, len(target)) == target:
            return seed
    raise ValueError("no seed in the searched space reproduces the keystream")


def rc4_keystream(key, length):
    """RC4 keystream bytes; the KSA and PRGA exactly as the cipher defines them."""
    state = list(range(256))
    j = 0
    for i in range(256):
        j = (j + state[i] + key[i % len(key)]) % 256
        state[i], state[j] = state[j], state[i]

    out = bytearray()
    i = j = 0
    for _ in range(length):
        i = (i + 1) % 256
        j = (j + state[i]) % 256
        state[i], state[j] = state[j], state[i]
        out.append(state[(state[i] + state[j]) % 256])
    return bytes(out)


def rc4(key, data):
    return bytes(a ^ b for a, b in zip(data, rc4_keystream(key, len(data))))


def c56_keystream_byte_counts(samples=8192, position=1, seed=0, key_length=16):
    """Tally keystream byte values at one position over many random keys.

    The published bias is on the second keystream byte: 0x00 shows up about
    twice as often as uniform there, while the first byte is unbiased.  The raw
    tally is returned so a test asserts the bias instead of trusting a constant.
    """
    import random

    rng = random.Random(seed)
    counts = [0] * 256
    for _ in range(samples):
        key = bytes(rng.randrange(256) for _ in range(key_length))
        counts[rc4_keystream(key, position + 1)[position]] += 1
    return counts


def c56_recover_byte(ciphertexts, position=1):
    """Recover the plaintext byte at `position` shared by many RC4 encryptions.

    Each ciphertext uses a different key on the same plaintext, so the most
    common ciphertext byte at that position is the plaintext byte XOR 0x00,
    the biased keystream value.
    """
    if not ciphertexts:
        raise ValueError("need ciphertexts")
    counts = {}
    for message in ciphertexts:
        if len(message) <= position:
            continue
        byte = message[position]
        counts[byte] = counts.get(byte, 0) + 1
    if not counts:
        raise ValueError("no ciphertext reaches that position")
    best = max(counts.items(), key=lambda item: item[1])
    return best[0], best[1] / len(ciphertexts)

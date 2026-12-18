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

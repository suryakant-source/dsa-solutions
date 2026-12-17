"""Set 1: Basics - encodings, XOR, and the first look at AES."""

from collections import Counter

from .util import (
    b64_lines_to_bytes, b64_to_bytes, break_repeating_key_xor, bytes_to_b64,
    bytes_to_hex, ecb_decrypt, hex_to_bytes, hamming, repeating_key_xor,
    single_byte_xor, xor, break_single_byte_xor, score_english,
)


def c1_hex_to_base64(hex_string):
    return bytes_to_b64(hex_to_bytes(hex_string))


def c2_fixed_xor(hex_a, hex_b):
    return bytes_to_hex(xor(hex_to_bytes(hex_a), hex_to_bytes(hex_b)))


def c3_break_single_byte_xor(hex_ciphertext):
    return break_single_byte_xor(hex_to_bytes(hex_ciphertext))


def c4_detect_single_byte_xor(lines):
    """Find the one line that is single-byte XOR'd English text."""
    best = None
    for index, line in enumerate(lines):
        line = line.strip()
        if not line:
            continue
        key, plaintext = break_single_byte_xor(hex_to_bytes(line))
        s = score_english(plaintext)
        if best is None or s > best[0]:
            best = (s, index, key, plaintext)
    return best[1], best[2], best[3]


def c5_repeating_key_xor(plaintext, key):
    return bytes_to_hex(repeating_key_xor(plaintext, key))


def c6_break_repeating_key_xor(ciphertext):
    return break_repeating_key_xor(ciphertext)


def c7_aes_ecb_decrypt(key, ciphertext):
    return ecb_decrypt(key, ciphertext)


def count_repeated_blocks(data, block_size=16):
    blocks = [data[i:i + block_size] for i in range(0, len(data) - block_size + 1, block_size)]
    return sum(count - 1 for count in Counter(blocks).values() if count > 1)


def c8_detect_aes_ecb(lines, block_size=16):
    """Return (index, repeated_block_count) of the ECB-encrypted line."""
    best = None
    for index, line in enumerate(lines):
        line = line.strip()
        if not line:
            continue
        repeats = count_repeated_blocks(hex_to_bytes(line), block_size)
        if best is None or repeats > best[1]:
            best = (index, repeats)
    return best

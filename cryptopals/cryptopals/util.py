"""Encoding, XOR, padding and block-mode helpers shared by the challenge sets."""

import base64
import math
import os

from .aes import AES

# --- encodings -------------------------------------------------------------


def hex_to_bytes(h):
    return bytes.fromhex(h.strip())


def bytes_to_hex(b):
    return b.hex()


def b64_to_bytes(s):
    return base64.b64decode(s)


def bytes_to_b64(b):
    return base64.b64encode(b).decode()


def b64_lines_to_bytes(text):
    """Concatenate a file of base64 lines (the challenge-data format)."""
    return base64.b64decode("".join(text.split()))


# --- XOR -------------------------------------------------------------------


def xor(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


def single_byte_xor(data, key):
    return bytes(b ^ key for b in data)


def repeating_key_xor(data, key):
    if not key:
        raise ValueError("key must not be empty")
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))


def hamming(a, b):
    """Number of differing bits between two equal-length byte strings."""
    if len(a) != len(b):
        raise ValueError("hamming needs equal lengths")
    return sum(bin(x ^ y).count("1") for x, y in zip(a, b))


# --- English scoring -------------------------------------------------------

_FREQ = {
    " ": 12.0, "e": 10.2, "t": 7.5, "a": 6.5, "o": 6.2, "i": 5.7, "n": 5.7,
    "s": 5.3, "h": 5.0, "r": 5.0, "l": 3.3, "d": 3.3, "u": 2.3, "c": 2.2,
    "m": 2.0, "f": 1.8, "w": 1.7, "g": 1.6, "p": 1.5, "y": 1.4, "b": 1.2,
    "v": 0.8, "k": 0.6, "x": 0.15, "j": 0.15, "q": 0.1, "z": 0.07,
    "'": 0.5, ".": 0.5, ",": 0.4, "\n": 0.3, "-": 0.2, "!": 0.1, "?": 0.1,
}


def score_english(data):
    """Rough log-likelihood that `data` is English text. Higher is better."""
    if not data:
        return -1e9
    total = 0.0
    for b in data:
        c = chr(b)
        if c in _FREQ:
            total += math.log(_FREQ[c])
        elif 32 <= b < 127:
            total += math.log(0.05)
        else:
            total += math.log(1e-4)
    return total / len(data)


def break_single_byte_xor(data):
    """Return (key, plaintext) for the best single-byte XOR candidate."""
    best = None
    for key in range(256):
        pt = single_byte_xor(data, key)
        s = score_english(pt)
        if best is None or s > best[0]:
            best = (s, key, pt)
    return best[1], best[2]


def _transpose(data, keylen):
    return [bytes(data[i::keylen]) for i in range(keylen)]


def break_repeating_key_xor(data, min_keysize=2, max_keysize=40, candidates=3):
    """Return (key, plaintext) for the best repeating-key XOR candidate."""
    scores = []
    for keysize in range(min_keysize, max_keysize + 1):
        chunks = [data[i:i + keysize] for i in range(0, min(len(data), keysize * 4), keysize)]
        if len(chunks) < 2:
            continue
        dists = []
        for i in range(len(chunks) - 1):
            a, b = chunks[i], chunks[i + 1]
            if len(a) == len(b) == keysize:
                dists.append(hamming(a, b) / keysize)
        if not dists:
            continue
        scores.append((sum(dists) / len(dists), keysize))
    scores.sort()

    best = None
    for _, keysize in scores[:candidates]:
        key = bytearray()
        for block in _transpose(data, keysize):
            k, _pt = break_single_byte_xor(block)
            key.append(k)
        key = bytes(key)
        pt = repeating_key_xor(data, key)
        s = score_english(pt)
        if best is None or s > best[0]:
            best = (s, key, pt)
    return best[1], best[2]


# --- PKCS#7 padding --------------------------------------------------------


def pkcs7_pad(data, block_size=16):
    if not 1 <= block_size <= 255:
        raise ValueError("block size must be 1..255")
    n = block_size - (len(data) % block_size)
    return bytes(data) + bytes([n]) * n


class BadPadding(Exception):
    pass


def pkcs7_unpad(data, block_size=16):
    """Strip PKCS#7 padding, rejecting anything that is not well formed."""
    if not data or len(data) % block_size:
        raise BadPadding("length is not a positive multiple of the block size")
    n = data[-1]
    if n < 1 or n > block_size:
        raise BadPadding("padding byte out of range")
    if data[-n:] != bytes([n]) * n:
        raise BadPadding("padding bytes are inconsistent")
    return data[:-n]


def pkcs7_valid(data, block_size=16):
    try:
        pkcs7_unpad(data, block_size)
        return True
    except BadPadding:
        return False


# --- block modes -----------------------------------------------------------


def ecb_encrypt(key, plaintext, pad=True):
    aes = AES(key)
    if pad:
        plaintext = pkcs7_pad(plaintext, 16)
    return b"".join(aes.encrypt_block(plaintext[i:i + 16]) for i in range(0, len(plaintext), 16))


def ecb_decrypt(key, ciphertext, unpad=True):
    aes = AES(key)
    pt = b"".join(aes.decrypt_block(ciphertext[i:i + 16]) for i in range(0, len(ciphertext), 16))
    return pkcs7_unpad(pt, 16) if unpad else pt


def cbc_encrypt(key, iv, plaintext, pad=True):
    aes = AES(key)
    if pad:
        plaintext = pkcs7_pad(plaintext, 16)
    prev = iv
    out = []
    for i in range(0, len(plaintext), 16):
        block = xor(plaintext[i:i + 16], prev)
        prev = aes.encrypt_block(block)
        out.append(prev)
    return b"".join(out)


def cbc_decrypt(key, iv, ciphertext, unpad=True):
    aes = AES(key)
    prev = iv
    out = []
    for i in range(0, len(ciphertext), 16):
        block = ciphertext[i:i + 16]
        out.append(xor(aes.decrypt_block(block), prev))
        prev = block
    pt = b"".join(out)
    return pkcs7_unpad(pt, 16) if unpad else pt


def ctr_keystream(key, nonce, length):
    """AES-CTR keystream: 8-byte nonce, 8-byte little-endian block counter."""
    aes = AES(key)
    out = bytearray()
    counter = 0
    while len(out) < length:
        block = nonce + counter.to_bytes(8, "little")
        out.extend(aes.encrypt_block(block))
        counter += 1
    return bytes(out[:length])


def ctr(key, nonce, data):
    """AES-CTR encrypt/decrypt (the two operations are the same)."""
    return xor(data, ctr_keystream(key, nonce, len(data)))


# --- misc ------------------------------------------------------------------


def rand_bytes(n):
    return os.urandom(n)


def random_key(n=16):
    return os.urandom(n)

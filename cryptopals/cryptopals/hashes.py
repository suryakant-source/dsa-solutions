"""SHA-1 and MD4, with the length-extension hooks the attacks need.

Both are Merkle-Damgard hashes, so a caller who knows a digest and the message
length can keep compressing from that state. That is exactly the bug challenges
29 and 30 exploit.
"""

import struct


def _rotl(x, n):
    x &= 0xFFFFFFFF
    return ((x << n) | (x >> (32 - n))) & 0xFFFFFFFF


# --- SHA-1 -----------------------------------------------------------------

SHA1_IV = [0x67452301, 0xEFCDAB89, 0x98BADCFE, 0x10325476, 0xC3D2E1F0]


def _pad_be(msg_len):
    return b"\x80" + b"\x00" * ((55 - msg_len) % 64) + (msg_len * 8).to_bytes(8, "big")


def _sha1_compress(state, block):
    w = list(struct.unpack(">16I", block))
    for i in range(16, 80):
        w.append(_rotl(w[i - 3] ^ w[i - 8] ^ w[i - 14] ^ w[i - 16], 1))
    a, b, c, d, e = state
    for i in range(80):
        if i < 20:
            f = (b & c) | (~b & d)
            k = 0x5A827999
        elif i < 40:
            f = b ^ c ^ d
            k = 0x6ED9EBA1
        elif i < 60:
            f = (b & c) | (b & d) | (c & d)
            k = 0x8F1BBCDC
        else:
            f = b ^ c ^ d
            k = 0xCA62C1D6
        temp = (_rotl(a, 5) + (f & 0xFFFFFFFF) + e + k + w[i]) & 0xFFFFFFFF
        e, d, c, b, a = d, c, _rotl(b, 30), a, temp
    return [(state[i] + v) & 0xFFFFFFFF for i, v in enumerate((a, b, c, d, e))]


def sha1(data):
    h = list(SHA1_IV)
    msg = data + _pad_be(len(data))
    for i in range(0, len(msg), 64):
        h = _sha1_compress(h, msg[i:i + 64])
    return struct.pack(">5I", *h)


def sha1_length_extend(digest, original_len, suffix):
    """Digest of `original || padding(original) || suffix` from `digest` alone."""
    glue = _pad_be(original_len)
    total = original_len + len(glue) + len(suffix)
    msg = suffix + _pad_be(total)
    h = list(struct.unpack(">5I", digest))
    for i in range(0, len(msg), 64):
        h = _sha1_compress(h, msg[i:i + 64])
    return struct.pack(">5I", *h)


# --- MD4 (RFC 1320) --------------------------------------------------------

MD4_IV = [0x67452301, 0xEFCDAB89, 0x98BADCFE, 0x10325476]


def _pad_le(msg_len):
    return b"\x80" + b"\x00" * ((55 - msg_len) % 64) + (msg_len * 8).to_bytes(8, "little")


def _md4_compress(state, block):
    x = list(struct.unpack("<16I", block))
    a, b, c, d = state

    def f(p, q, r):
        return (p & q) | (~p & r)

    def g(p, q, r):
        return (p & q) | (p & r) | (q & r)

    def h(p, q, r):
        return p ^ q ^ r

    for i in range(16):
        a, b, c, d = d, _rotl((a + f(b, c, d) + x[i]) & 0xFFFFFFFF, [3, 7, 11, 19][i % 4]), b, c
    order2 = [0, 4, 8, 12, 1, 5, 9, 13, 2, 6, 10, 14, 3, 7, 11, 15]
    for i, k in enumerate(order2):
        a, b, c, d = d, _rotl((a + g(b, c, d) + x[k] + 0x5A827999) & 0xFFFFFFFF, [3, 5, 9, 13][i % 4]), b, c
    order3 = [0, 8, 4, 12, 2, 10, 6, 14, 1, 9, 5, 13, 3, 11, 7, 15]
    for i, k in enumerate(order3):
        a, b, c, d = d, _rotl((a + h(b, c, d) + x[k] + 0x6ED9EBA1) & 0xFFFFFFFF, [3, 9, 11, 15][i % 4]), b, c
    return [(state[i] + v) & 0xFFFFFFFF for i, v in enumerate((a, b, c, d))]


def md4(data):
    h = list(MD4_IV)
    msg = data + _pad_le(len(data))
    for i in range(0, len(msg), 64):
        h = _md4_compress(h, msg[i:i + 64])
    return struct.pack("<4I", *h)


def md4_length_extend(digest, original_len, suffix):
    glue = _pad_le(original_len)
    total = original_len + len(glue) + len(suffix)
    msg = suffix + _pad_le(total)
    h = list(struct.unpack("<4I", digest))
    for i in range(0, len(msg), 64):
        h = _md4_compress(h, msg[i:i + 64])
    return struct.pack("<4I", *h)


# --- HMAC ------------------------------------------------------------------


def hmac_sha1(key, message, block_size=64):
    if len(key) > block_size:
        key = sha1(key)
    key = key + b"\x00" * (block_size - len(key))
    inner = bytes(b ^ 0x36 for b in key)
    outer = bytes(b ^ 0x5C for b in key)
    return sha1(outer + sha1(inner + message))

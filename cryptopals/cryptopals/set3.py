"""Set 3: Block and stream crypto - padding oracle, CTR, and MT19937."""

import base64
import os
import random
import struct
import time

from .mt19937 import MT19937, mt_stream_encrypt, mt_stream_keystream, untemper
from .util import (
    BadPadding, cbc_decrypt, cbc_encrypt, ctr, pkcs7_valid, rand_bytes, xor,
)

# --- 17: the CBC padding oracle -------------------------------------------

C17_STRINGS = [
    "MDAwMDAwTm93IHRoYXQgdGhlIHBhcnR5IGlzIGp1bXBpbmc=",
    "MDAwMDAxV2l0aCB0aGUgYmFzcyBraWNrZWQgaW4gYW5kIHRoZSBWZWdhJ3MgYXJlIHB1bXBpbic=",
    "MDAwMDAyUXVpY2sgdG8gdGhlIHBvaW50LCB0byB0aGUgcG9pbnQsIG5vIGZha2luZw==",
    "MDAwMDAzQ29va2luZyBNQydzIGxpa2UgYSBwb3VuZCBvZiBiYWNvbg==",
    "MDAwMDA0QnVybmluZyAnZW0sIGlmIHlvdSBhaW4ndCBxdWljayBhbmQgbmltYmxl",
    "MDAwMDA1SSBnbyBjcmF6eSB3aGVuIEkgaGVhciBhIGN5bWJhbA==",
    "MDAwMDA2QW5kIGEgaGlnaCBoYXQgd2l0aCBhIHNvdXBlZCB1cCB0ZW1w",
    "MDAwMDA3SSdtIG9uIGEgcm9sbCwgaXQncyB0aW1lIHRvIGdvIHNvbG8=",
    "MDAwMDA4b2xsaW4nIGluIG15IGZpdmUgcG9pbnQgb2g=",
    "MDAwMDA5aXRoIG15IHJhZy10b3AgZG93biBzbyBteSBoYWlyIGNhbiBibG93",
]


class PaddingOracle:
    """CBC decryption with an oracle that only says "padding ok or not"."""

    def __init__(self, key=None, strings=None):
        self.key = key or rand_bytes(16)
        self.strings = strings or C17_STRINGS

    def encrypt(self, index=None):
        if index is None:
            index = random.randrange(len(self.strings))
        plaintext = base64.b64decode(self.strings[index])
        iv = rand_bytes(16)
        return iv, cbc_encrypt(self.key, iv, plaintext)

    def check(self, iv, ciphertext):
        """True if the (tampered) ciphertext decrypts to valid PKCS#7 padding."""
        return pkcs7_valid(cbc_decrypt(self.key, iv, ciphertext, unpad=False), 16)


def padding_oracle_decrypt(oracle, iv, ciphertext, block_size=16):
    """Decrypt a CBC ciphertext one byte at a time through the padding oracle.

    For each block we recover the intermediate value D(block) by making the
    block decrypt to 0x01, then 0x02 0x02, and so on. The one ambiguity is the
    final byte: a single 0x01 is always valid padding, so that candidate is
    confirmed by flipping the byte before it, which leaves 0x01 valid but
    destroys a longer padding run.
    """
    blocks = [ciphertext[i:i + block_size] for i in range(0, len(ciphertext), block_size)]
    previous = [iv] + blocks[:-1]
    out = bytearray()
    for prev, block in zip(previous, blocks):
        intermediate = bytearray(block_size)
        for pad in range(1, block_size + 1):
            pos = block_size - pad
            guess = bytearray(block_size)
            for i in range(pos + 1, block_size):
                guess[i] = intermediate[i] ^ pad
            matches = []
            for candidate in range(256):
                guess[pos] = candidate
                if oracle.check(bytes(guess), block):
                    matches.append(candidate)
                    if pad != 1:
                        break
            if not matches:
                raise RuntimeError("padding oracle gave no match at byte %d" % pos)
            chosen = matches[0]
            if pad == 1 and pos > 0:
                for candidate in matches:
                    probe = bytearray(guess)
                    probe[pos] = candidate
                    probe[pos - 1] ^= 0xFF
                    if oracle.check(bytes(probe), block):
                        chosen = candidate
                        break
            intermediate[pos] = chosen ^ pad
        out.extend(bytes(a ^ b for a, b in zip(intermediate, prev)))
    return bytes(out)


def c17_decrypt_all(oracle):
    """Decrypt every one of the oracle's ten strings."""
    out = []
    for index in range(len(oracle.strings)):
        iv, ct = oracle.encrypt(index)
        pt = padding_oracle_decrypt(oracle, iv, ct)
        out.append(pt[:-pt[-1]])
    return out


# --- 18: CTR mode ---------------------------------------------------------

C18_CIPHERTEXT = base64.b64decode(
    "L77na/nrFsKvynd6HzOoG7GHTLXsTVu9qvY/2syLXzhPweyyMTJULu/6/kXX0KSvoOLSFQ=="
)


def c18_decrypt(ciphertext, key=b"YELLOW SUBMARINE", nonce=0):
    return ctr(key, nonce.to_bytes(8, "little"), ciphertext)


# --- 19/20: fixed-nonce CTR ----------------------------------------------

C19_PLAINTEXTS_B64 = [
    "SSBoYXZlIG1ldCB0aGVtIGF0IGNsb3NlIG9mIGRheQ==",
    "Q29taW5nIHdpdGggdml2aWQgZmFjZXM=",
    "RnJvbSBjb3VudGVyIG9yIGRlc2sgYW1vbmcgZ3JleQ==",
    "RWlnaHRlZW50aC1jZW50dXJ5IGhvdXNlcy4=",
    "SSBoYXZlIHBhc3NlZCB3aXRoIGEgbm9kIG9mIHRoZSBoZWFk",
    "T3IgcG9saXRlIG1lYW5pbmdsZXNzIHdvcmRzLA==",
    "T3IgaGF2ZSBsaW5nZXJlZCBhd2hpbGUgYW5kIHNhaWQ=",
    "UG9saXRlIG1lYW5pbmdsZXNzIHdvcmRzLA==",
    "QW5kIHRob3VnaHQgYmVmb3JlIEkgaGFkIGRvbmU=",
    "T2YgYSBtb2NraW5nIHRhbGUgb3IgYSBnaWJl",
    "VG8gcGxlYXNlIGEgY29tcGFuaW9u",
    "QXJvdW5kIHRoZSBmaXJlIGF0IHRoZSBjbHViLA==",
    "QmVpbmcgY2VydGFpbiB0aGF0IHRoZXkgYW5kIEk=",
    "QnV0IGxpdmVkIHdoZXJlIG1vdGxleSBpcyB3b3JuOg==",
    "QWxsIGNoYW5nZWQsIGNoYW5nZWQgdXR0ZXJseTo=",
    "QSB0ZXJyaWJsZSBiZWF1dHkgaXMgYm9ybi4=",
    "VGhhdCB3b21hbidzIGRheXMgd2VyZSBzcGVudA==",
    "SW4gaWdub3JhbnQgZ29vZCB3aWxsLA==",
    "SGVyIG5pZ2h0cyBpbiBhcmd1bWVudA==",
    "VW50aWwgaGVyIHZvaWNlIGdyZXcgc2hyaWxsLg==",
    "V2hhdCB2b2ljZSBtb3JlIHN3ZWV0IHRoYW4gaGVycw==",
    "V2hlbiB5b3VuZyBhbmQgYmVhdXRpZnVsLA==",
    "U2hlIHJvZGUgdG8gaGFycmllcnM/",
    "VGhpcyBtYW4gaGFkIGtlcHQgYSBzY2hvb2w=",
    "QW5kIHJvZGUgb3VyIHdpbmdlZCBob3JzZS4=",
    "VGhpcyBvdGhlciBoaXMgaGVscGVyIGFuZCBmcmllbmQ=",
    "V2FzIGNvbWluZyBpbnRvIGhpcyBmb3JjZTs=",
    "SGUgbWlnaHQgaGF2ZSB3b24gZmFtZSBpbiB0aGUgZW5kLA==",
    "U28gc2Vuc2l0aXZlIGhpcyBuYXR1cmUgc2VlbWVkLA==",
    "U28gZGFyaW5nIGFuZCBzd2VldCBoaXMgdGhvdWdodC4=",
    "VGhpcyBvdGhlciBtYW4gSSBoYWQgZHJlYW1lZA==",
    "QSBkcnVua2VuLCB2YWluLWdsb3Jpb3VzIGxvdXQu",
    "SGUgaGFkIGRvbmUgbW9zdCBiaXR0ZXIgd3Jvbmc=",
    "VG8gc29tZSB3aG8gYXJlIG5lYXIgbXkgaGVhcnQs",
    "WWV0IEkgbnVtYmVyIGhpbSBpbiB0aGUgc29uZzs=",
    "SGUsIHRvbywgaGFzIHJlc2lnbmVkIGhpcyBwYXJ0",
    "SW4gdGhlIGNhc3VhbCBjb21lZHk7",
    "SGUsIHRvbywgaGFzIGJlZW4gY2hhbmdlZCBpbiBoaXMgdHVybiw=",
    "VHJhbnNmb3JtZWQgdXR0ZXJseTo=",
    "QSB0ZXJyaWJsZSBiZWF1dHkgaXMgYm9ybi4=",
]

_CHAR_FREQ = {
    " ": 0.18, "e": 0.10, "t": 0.075, "a": 0.065, "o": 0.062, "i": 0.057,
    "n": 0.057, "s": 0.053, "h": 0.05, "r": 0.05, "l": 0.033, "d": 0.033,
    "u": 0.023, "c": 0.022, "m": 0.02, "f": 0.018, "w": 0.017, "g": 0.016,
    "p": 0.015, "y": 0.014, "b": 0.012, "v": 0.008, "k": 0.006, "x": 0.002,
    "j": 0.002, "q": 0.001, "z": 0.001, ",": 0.008, ".": 0.008, "'": 0.006,
    ";": 0.002, ":": 0.001, "-": 0.002, "?": 0.001, "!": 0.001, "\n": 0.004,
}


def _byte_score(b):
    c = chr(b)
    if c in _CHAR_FREQ:
        return _CHAR_FREQ[c]
    if c.isupper():
        return 0.002
    if 32 <= b < 127:
        return 0.0005
    return 1e-6


def recover_keystream(ciphertexts, max_len=None):
    """Recover a fixed CTR keystream by scoring each column as English.

    Every ciphertext at column i is the same keystream byte XOR a plaintext
    byte, so the right guess turns the whole column into likely English.
    """
    longest = max_len or max(len(c) for c in ciphertexts)
    keystream = bytearray()
    for i in range(longest):
        column = [c[i] for c in ciphertexts if len(c) > i]
        if not column:
            break
        best = None
        for guess in range(256):
            score = sum(_byte_score(b ^ guess) for b in column)
            if best is None or score > best[0]:
                best = (score, guess)
        keystream.append(best[1])
    return bytes(keystream)


def break_fixed_nonce_ctr(ciphertexts, max_len=None):
    ks = recover_keystream(ciphertexts, max_len)
    return [xor(c[:len(ks)], ks) for c in ciphertexts]


def c19_encrypt_lines(key=None, nonce=0):
    key = key or rand_bytes(16)
    return [ctr(key, nonce.to_bytes(8, "little"), base64.b64decode(s)) for s in C19_PLAINTEXTS_B64]


def c19_plaintexts():
    return [base64.b64decode(s) for s in C19_PLAINTEXTS_B64]


def c20_encrypt_lines(plaintexts, key=None, nonce=0):
    key = key or rand_bytes(16)
    return [ctr(key, nonce.to_bytes(8, "little"), p) for p in plaintexts]


# --- 21-24: MT19937 -------------------------------------------------------


def c21_mt19937(seed, count=10):
    gen = MT19937(seed)
    return [gen.extract() for _ in range(count)]


def c22_seed_from_time(t=None):
    t = int(time.time()) if t is None else t
    gen = MT19937(t)
    time.sleep(0.02)
    return t, gen.extract()


def c22_crack_seed(output, now=None, window=3600):
    """Recover a timestamp seed by trying every second around `now`."""
    now = int(time.time()) if now is None else now
    for seed in range(now - window, now + window + 1):
        if MT19937(seed).extract() == output:
            return seed
    return None


def c23_clone(outputs):
    """Clone a generator from 624 consecutive outputs."""
    clone = MT19937(0)
    clone.mt = [untemper(o) for o in outputs[:624]]
    clone.index = 624
    return clone


def c24_encrypt(data, seed=None):
    """MT19937 stream cipher with a 16-bit key, plus a random prefix."""
    seed = random.randrange(0, 2 ** 16) if seed is None else seed
    prefix = rand_bytes(random.randrange(1, 32))
    return seed, mt_stream_encrypt(seed, prefix + data)


def c24_recover_seed(ciphertext, known=b"A" * 14):
    """Recover the 16-bit seed: try every seed, and every offset the prefix allows."""
    span = min(len(ciphertext) - len(known), 32)
    if span < 1:
        return None, None
    for seed in range(2 ** 16):
        ks = mt_stream_keystream(seed, span + len(known))
        for offset in range(span):
            if all((ciphertext[offset + i] ^ ks[offset + i]) == known[i] for i in range(len(known))):
                return seed, offset
    return None, None

"""Set 4: stream-cipher and hash-MAC attacks."""

import random
import time

from .hashes import hmac_sha1, md4, md4_length_extend, sha1, sha1_length_extend
from .util import ctr, pkcs7_pad, rand_bytes, xor


# --- 25: break "random access read/write" AES CTR -------------------------

class CTRFileEditor:
    """A CTR "file" that can be edited in place - and reuses its nonce."""

    def __init__(self, plaintext, key=None, nonce=None):
        self.key = key or rand_bytes(16)
        self.nonce = nonce or rand_bytes(8)
        self.plaintext = plaintext
        self.ciphertext = ctr(self.key, self.nonce, plaintext)

    def edit(self, ciphertext, offset, newtext):
        plain = bytearray(ctr(self.key, self.nonce, ciphertext))
        plain[offset:offset + len(newtext)] = newtext
        return ctr(self.key, self.nonce, bytes(plain))


def c25_recover(editor, ciphertext=None):
    """Recover the plaintext: rewriting a range with zeros hands back the keystream."""
    ct = editor.ciphertext if ciphertext is None else ciphertext
    keystream = editor.edit(ct, 0, bytes(len(ct)))
    return xor(ct, keystream)


# --- 26: CTR bit-flipping --------------------------------------------------

C26_PREFIX = b"comment1=cooking%20MCs;userdata="
C26_SUFFIX = b";comment2=%20like%20a%20pound%20of%20bacon"
C26_KEY = rand_bytes(16)
C26_NONCE = rand_bytes(8)


def c26_encrypt(userdata, key=C26_KEY, nonce=C26_NONCE):
    clean = userdata.replace(b";", b"%3B").replace(b"=", b"%3D")
    return ctr(key, nonce, C26_PREFIX + clean + C26_SUFFIX)


def c26_is_admin(ciphertext, key=C26_KEY, nonce=C26_NONCE):
    return b";admin=true;" in ctr(key, nonce, ciphertext)


def c26_forge(key=C26_KEY, nonce=C26_NONCE):
    """In CTR the keystream is added straight to the plaintext, so flip the
    ciphertext byte itself; no IV to aim at."""
    userdata = b"AadminAtrueAAAA"
    ct = bytearray(c26_encrypt(userdata, key, nonce))
    offset = len(C26_PREFIX)
    for i, want in ((0, ";"), (6, "="), (11, ";")):
        ct[offset + i] ^= ord("A") ^ ord(want)
    return bytes(ct)


# --- 27: CBC with IV = key -------------------------------------------------

class NonAsciiPlaintext(Exception):
    pass


class CBCIVKeyOracle:
    """CBC with the key reused as the IV. The ASCII check is the whole bug:
    the decryption path still produces the plaintext, and the caller's check
    turns it into an oracle."""

    def __init__(self, key=None):
        self.key = key or rand_bytes(16)

    def encrypt(self, plaintext):
        from .util import cbc_encrypt
        return cbc_encrypt(self.key, self.key, plaintext)

    def decrypt(self, ciphertext):
        from .util import cbc_decrypt
        return cbc_decrypt(self.key, self.key, ciphertext, unpad=False)

    def decrypt_checked(self, ciphertext):
        plaintext = self.decrypt(ciphertext)
        if any(b > 127 for b in plaintext):
            raise NonAsciiPlaintext(plaintext)
        return plaintext


def c27_recover_key(oracle):
    """Send three known blocks, then swap in a zero block and a copy of the
    first block: the third block then decrypts to D(c1), so key = p1 xor p3."""
    block = b"A" * 16
    ct = oracle.encrypt(block * 3)
    c1 = ct[0:16]
    forged = c1 + bytes(16) + c1
    plaintext = oracle.decrypt(forged)
    p1, p3 = plaintext[0:16], plaintext[32:48]
    return xor(p1, p3)


# --- 28-30: hash-based MACs ------------------------------------------------

def c28_sha1_mac(key, message):
    return sha1(key + message)


def c28_verify(key, message, mac):
    return c28_sha1_mac(key, message) == mac


def c29_forge(mac, message, key_len, suffix=b";admin=true"):
    """Length-extend a SHA-1(key || message) MAC into MAC(key || message || glue || suffix)."""
    glue = b"\x80" + b"\x00" * ((55 - (key_len + len(message))) % 64) + (
        (key_len + len(message)) * 8
    ).to_bytes(8, "big")
    new_mac = sha1_length_extend(mac, key_len + len(message), suffix)
    return message + glue + suffix, new_mac


def c30_md4_mac(key, message):
    return md4(key + message)


def c30_verify(key, message, mac):
    return c30_md4_mac(key, message) == mac


def c30_forge(mac, message, key_len, suffix=b";admin=true"):
    glue = b"\x80" + b"\x00" * ((55 - (key_len + len(message))) % 64) + (
        (key_len + len(message)) * 8
    ).to_bytes(8, "little")
    new_mac = md4_length_extend(mac, key_len + len(message), suffix)
    return message + glue + suffix, new_mac


# --- 31-32: HMAC timing leak ----------------------------------------------

def insecure_compare(a, b, delay):
    """Compare byte by byte and bail out at the first difference - the leak."""
    for x, y in zip(a, b):
        if x != y:
            return False
        time.sleep(delay)
    return len(a) == len(b)


class HMACServer:
    """A server that checks an HMAC with a byte-by-byte compare.

    `delay` is the per-byte sleep. The real challenge uses 50ms against a
    network service; here it is microseconds so the test suite stays quick.
    """

    def __init__(self, key=None, delay=2e-5, jitter=0.0, digest_len=20):
        self.key = key or rand_bytes(16)
        self.delay = delay
        self.jitter = jitter
        self.digest_len = digest_len
        self._signature = None

    def signature(self, message):
        if self._signature is None:
            self._signature = hmac_sha1(self.key, message)[:self.digest_len]
        return self._signature

    def check(self, message, signature):
        if self.jitter:
            time.sleep(random.random() * self.jitter)
        return insecure_compare(self.signature(message), signature, self.delay)


def c31_timing_attack(server, message, samples=2):
    """Recover the HMAC one byte at a time from the compare time."""
    known = bytearray()
    for _ in range(server.digest_len):
        best = None
        for candidate in range(256):
            probe = bytes(known) + bytes([candidate]) + bytes(server.digest_len - len(known) - 1)
            times = []
            for _ in range(samples):
                start = time.perf_counter()
                server.check(message, probe)
                times.append(time.perf_counter() - start)
            score = min(times)
            if best is None or score > best[0]:
                best = (score, candidate)
        known.append(best[1])
    return bytes(known)


def c32_timing_attack(server, message, samples=6):
    """The same attack with a noisier server: more samples, take the minimum."""
    return c31_timing_attack(server, message, samples=samples)

"""Set 6: RSA padding attacks and DSA."""

import hashlib
import random
from fractions import Fraction

from .hashes import sha1
from .set5 import RSA, _is_probable_prime, generate_prime, integer_nth_root


# --- 41: unpadded RSA message recovery oracle ------------------------------

class RecoveryOracle:
    """Decrypts RSA without padding, but refuses a ciphertext it has seen."""

    def __init__(self, key):
        self.key = key
        self.seen = set()

    def decrypt(self, ciphertext):
        if ciphertext in self.seen:
            return None
        self.seen.add(ciphertext)
        return self.key.decrypt_int(ciphertext)


def c41_recover(oracle, key, ciphertext):
    """One fresh ciphertext is enough: multiplying by 2^e doubles the plaintext,
    and an odd result means the doubling wrapped past the modulus."""
    doubled = (ciphertext * pow(2, key.e, key.n)) % key.n
    plaintext = oracle.decrypt(doubled)
    if plaintext is None:
        raise RuntimeError("oracle refused the ciphertext")
    if plaintext % 2 == 0:
        return plaintext // 2
    return (plaintext + key.n) // 2


# --- 42: Bleichenbacher's e=3 RSA signature forgery -----------------------

def c42_lax_verify(key, message, signature, filler_bytes=8):
    """A verifier that only checks the PKCS#1 v1.5 prefix and the hash at the
    front of the block, and ignores everything after it."""
    block = pow(signature, key.e, key.n).to_bytes((key.n.bit_length() + 7) // 8, "big")
    expected = b"\x00\x01" + b"\xff" * filler_bytes + b"\x00" + sha1(message)
    return block.startswith(expected)


def c42_forge(key, message, filler_bytes=8):
    """Build a perfect cube whose leading bytes are a valid PKCS#1 block.

    With e=3 the signature is the cube root of the encoded block, so pick the
    block prefix, put the hash right after it, and let the tail be whatever
    makes the number a cube.
    """
    size = (key.n.bit_length() + 7) // 8
    prefix = b"\x00\x01" + b"\xff" * filler_bytes + b"\x00" + sha1(message)
    tail_len = size - len(prefix)
    low = int.from_bytes(prefix + b"\x00" * tail_len, "big")
    high = low + (1 << (8 * tail_len)) - 1
    root = integer_nth_root(low, 3)
    while root ** 3 < low:
        root += 1
    if root ** 3 > high:
        raise RuntimeError("no cube in this interval")
    return root


# --- 43-45: DSA -----------------------------------------------------------

def _dsa_params(pbits=256, qbits=64):
    while True:
        q = generate_prime(qbits)
        k = (random.getrandbits(pbits - qbits - 1) | 1) * 2   # even, so p = kq+1 is odd
        p = k * q + 1
        if p.bit_length() == pbits and _is_probable_prime(p):
            break
    while True:
        h = random.randrange(2, p - 1)
        g = pow(h, (p - 1) // q, p)
        if g > 1:
            return p, q, g


class DSA:
    def __init__(self, pbits=256, qbits=64, params=None):
        self.p, self.q, self.g = params or _dsa_params(pbits, qbits)
        self.x = random.randrange(1, self.q)
        self.y = pow(self.g, self.x, self.p)

    def _h(self, message):
        return int(hashlib.sha1(message).hexdigest(), 16) % self.q

    def sign(self, message, k=None):
        k = k or random.randrange(1, self.q)
        r = pow(self.g, k, self.p) % self.q
        s = (pow(k, -1, self.q) * (self._h(message) + self.x * r)) % self.q
        return r, s, k

    def verify(self, message, r, s):
        if not (0 < r < self.q and 0 < s < self.q):
            return False
        w = pow(s, -1, self.q)
        u1 = (self._h(message) * w) % self.q
        u2 = (r * w) % self.q
        v = (pow(self.g, u1, self.p) * pow(self.y, u2, self.p)) % self.p % self.q
        return v == r


def c43_recover_key_from_nonce(dsa, message, r, s, k):
    """x = (s*k - H(m)) / r mod q, once the nonce is known."""
    h = dsa._h(message)
    return ((s * k - h) * pow(r, -1, dsa.q)) % dsa.q


def c44_recover_nonce_from_repeated_nonce(dsa, m1, r1, s1, m2, r2, s2):
    """Two signatures that reuse k leak it: k = (H(m1)-H(m2)) / (s1-s2)."""
    h1, h2 = dsa._h(m1), dsa._h(m2)
    k = ((h1 - h2) * pow(s1 - s2, -1, dsa.q)) % dsa.q
    x = ((s1 * k - h1) * pow(r1, -1, dsa.q)) % dsa.q
    return k, x


def c45_tampered_signature(pbits=256, qbits=64):
    """With g = 0 the public key is 0, so every verification computes v = 0.

    A verifier that forgets to range-check r accepts the signature (r=0, s=1)
    for any message at all.
    """
    p, q, _g = _dsa_params(pbits, qbits)
    g = 0
    x = random.randrange(1, q)
    y = pow(g, x, p)
    message = b"forged message"

    def lax_verify(message, r, s):
        w = pow(s, -1, q)
        u1 = (_hash(message, q) * w) % q
        u2 = (r * w) % q
        v = (pow(g, u1, p) * pow(y, u2, p)) % p % q
        return v == r

    def _hash(msg, qq):
        return int(hashlib.sha1(msg).hexdigest(), 16) % qq

    return lax_verify, message, (0, 1)


# --- 46: RSA parity oracle ------------------------------------------------

class ParityOracle:
    def __init__(self, key):
        self.key = key

    def parity(self, ciphertext):
        return self.key.decrypt_int(ciphertext) & 1


def c46_parity_attack(oracle, key, ciphertext):
    """Each doubling shifts one bit of m/n into the parity bit."""
    factor = pow(2, key.e, key.n)
    lo, hi = Fraction(0), Fraction(1)
    c = ciphertext
    for _ in range(key.n.bit_length()):
        c = (c * factor) % key.n
        mid = (lo + hi) / 2
        if oracle.parity(c) == 1:
            lo = mid
        else:
            hi = mid
    return int(hi * key.n)


# --- 47-48: Bleichenbacher's PKCS#1 v1.5 padding oracle -------------------

class PKCS15Oracle:
    """True if the ciphertext decrypts to a block starting 00 02."""

    def __init__(self, key):
        self.key = key
        self.queries = 0

    def valid(self, ciphertext):
        self.queries += 1
        size = (self.key.n.bit_length() + 7) // 8
        block = self.key.decrypt_int(ciphertext).to_bytes(size, "big")
        return block[0] == 0 and block[1] == 2


def pkcs15_encode(message, size):
    padding = b"\x00\x02"
    body = b"\x00" + message
    pad_len = size - len(padding) - len(body)
    if pad_len < 8:
        raise ValueError("message too long for this modulus")
    return padding + bytes(random.randrange(1, 256) for _ in range(pad_len)) + body


def pkcs15_encrypt(key, message):
    size = (key.n.bit_length() + 7) // 8
    block = pkcs15_encode(message, size)
    return pow(int.from_bytes(block, "big"), key.e, key.n)

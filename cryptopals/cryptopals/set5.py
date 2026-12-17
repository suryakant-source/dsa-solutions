"""Set 5: Diffie-Hellman, SRP and RSA."""

import hashlib
import random

from .hashes import hmac_sha1, sha1
from .util import cbc_decrypt, cbc_encrypt, rand_bytes

# A 512-bit safe prime generated once for these challenges (p = 2q+1, q prime).
PRIME_HEX = "dc82d5ed3c255680b261fbe2b54d7d0c329bade0dda727548c4d3de7261164585a952199b551bfdecef20c984819e05ed824fe3507d4f8729024f2078607cf37"
N_DH = int(PRIME_HEX, 16)
G_DH = 2


def _h_int(*parts):
    return int(hashlib.sha1(b"".join(parts)).hexdigest(), 16)


def _ib(n, size=64):
    return n.to_bytes(size, "big")


# --- 33: Diffie-Hellman ----------------------------------------------------

def dh_public(a, p=N_DH, g=G_DH):
    return pow(g, a, p)


def dh_shared(other_public, a, p=N_DH):
    return pow(other_public, a, p)


def c33_dh(p=N_DH, g=G_DH):
    a, b = random.randrange(2, p - 1), random.randrange(2, p - 1)
    A, B = dh_public(a, p, g), dh_public(b, p, g)
    return dh_shared(B, a, p), dh_shared(A, b, p)


# --- 34: MITM key fixing with parameter injection -------------------------

def session_key(shared, p=N_DH):
    return sha1(_ib(shared, 64))[:16]


class DHPeer:
    """One end of a DH exchange that also encrypts with the resulting key."""

    def __init__(self, p=N_DH, g=G_DH):
        self.p, self.g = p, g
        self.private = random.randrange(2, p - 1)
        self.key = None

    def public(self):
        return dh_public(self.private, self.p, self.g)

    def finish(self, other_public):
        self.key = session_key(dh_shared(other_public, self.private, self.p), self.p)
        return self.key

    def send(self, message):
        iv = rand_bytes(16)
        return iv, cbc_encrypt(self.key, iv, message)

    def receive(self, iv, ciphertext):
        return cbc_decrypt(self.key, iv, ciphertext)


def c34_mitm(p=N_DH, g=G_DH, message=b"attack at dawn"):
    """The attacker replaces both public keys with p, so both sides derive 0."""
    alice, bob = DHPeer(p, g), DHPeer(p, g)
    alice.finish(p)
    bob.finish(p)
    attacker_key = session_key(0, p)
    iv, ciphertext = alice.send(message)
    assert alice.key == attacker_key == bob.key
    return attacker_key, cbc_decrypt(attacker_key, iv, ciphertext), message


# --- 35: malicious g values ----------------------------------------------

def c35_malicious_g(p=N_DH):
    """With g = 1, p or p-1 the shared secret collapses to a known value."""
    alice = DHPeer(p, 1)
    bob_public = pow(1, 12345, p)
    s_g1 = dh_shared(bob_public, alice.private, p)

    alice2 = DHPeer(p, p)
    s_gp = dh_shared(0, alice2.private, p)

    alice3 = DHPeer(p, p - 1)
    s_gpm1 = dh_shared(pow(p - 1, 777, p), alice3.private, p)
    return s_g1, s_gp, s_gpm1


# --- 36-38: Secure Remote Password ---------------------------------------

SRP_N = N_DH
SRP_G = 2
SRP_K = 3


class SRPServer:
    def __init__(self, password, salt=None, n=SRP_N, g=SRP_G, k=SRP_K):
        self.n, self.g, self.k = n, g, k
        self.salt = salt or rand_bytes(16)
        self.x = _h_int(self.salt, password)
        self.v = pow(g, self.x, n)
        self.A = None
        self.B = None
        self.expected = None

    def step1(self, A):
        self.A = A
        b = random.randrange(2, self.n - 1)
        self.b = b
        self.B = (self.k * self.v + pow(self.g, b, self.n)) % self.n
        u = _h_int(_ib(A), _ib(self.B))
        S = pow((A * pow(self.v, u, self.n)) % self.n, b, self.n)
        self.expected = hmac_sha1(sha1(_ib(S)), self.salt)
        return self.salt, self.B

    def step2(self, proof):
        return proof == self.expected


class SRPClient:
    def __init__(self, password, n=SRP_N, g=SRP_G, k=SRP_K):
        self.n, self.g, self.k = n, g, k
        self.password = password
        self.a = random.randrange(2, n - 1)
        self.A = pow(g, self.a, n)

    def step1(self):
        return self.A

    def step2(self, salt, B):
        x = _h_int(salt, self.password)
        u = _h_int(_ib(self.A), _ib(B))
        base = (B - self.k * pow(self.g, x, self.n)) % self.n
        S = pow(base, self.a + u * x, self.n)
        return hmac_sha1(sha1(_ib(S)), salt)


def c36_srp_roundtrip(password=b"hunter2", guess=b"hunter2"):
    server = SRPServer(password)
    client = SRPClient(guess)
    A = client.step1()
    salt, B = server.step1(A)
    return server.step2(client.step2(salt, B))


def c37_zero_key_attack(password=b"hunter2"):
    """A = 0 makes the server's shared secret 0, which the attacker knows."""
    server = SRPServer(password)
    A = 0
    salt, B = server.step1(A)
    forged = hmac_sha1(sha1(_ib(0)), salt)
    return server.step2(forged)


class SRPSimpleClient:
    """The simplified SRP client from challenge 38: B is a plain DH public key
    and u comes from the server, so S = B**(a + u*x)."""

    def __init__(self, password, n=SRP_N, g=SRP_G):
        self.n, self.g = n, g
        self.password = password
        self.a = random.randrange(2, n - 1)
        self.A = pow(g, self.a, n)

    def step1(self):
        return self.A

    def step2(self, salt, B, u):
        x = _h_int(salt, self.password)
        S = pow(B, self.a + u * x, self.n)
        return hmac_sha1(sha1(_ib(S)), salt)


class SRPEvilServer:
    """A MITM posing as the server: it picks b, B, u and salt, so it knows
    everything except the password and can test candidates offline."""

    def __init__(self, n=SRP_N, g=SRP_G):
        self.n, self.g = n, g
        self.salt = rand_bytes(16)
        self.b = random.randrange(2, n - 1)
        self.B = pow(g, self.b, n)
        self.u = random.getrandbits(128)

    def step1(self):
        return self.salt, self.B, self.u

    def crack(self, A, proof, candidates):
        for password in candidates:
            x = _h_int(self.salt, password)
            v = pow(self.g, x, self.n)
            S = pow((A * pow(v, self.u, self.n)) % self.n, self.b, self.n)
            if hmac_sha1(sha1(_ib(S)), self.salt) == proof:
                return password
        return None


def c38_offline_dictionary_attack(password=b"hunter2", candidates=None):
    """One session with a hostile server is enough to test the whole dictionary."""
    candidates = candidates or [b"password", b"letmein", b"hunter2", b"swordfish"]
    evil = SRPEvilServer()
    client = SRPSimpleClient(password)
    A = client.step1()
    salt, B, u = evil.step1()
    proof = client.step2(salt, B, u)
    return evil.crack(A, proof, candidates)


# --- 39-40: RSA -----------------------------------------------------------

def _is_probable_prime(n, k=32):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for _ in range(k):
        a = random.randrange(2, n - 1)
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def generate_prime(bits):
    while True:
        candidate = random.getrandbits(bits) | (1 << (bits - 1)) | 1
        if _is_probable_prime(candidate):
            return candidate


class RSA:
    def __init__(self, bits=512, e=3):
        while True:
            p = generate_prime(bits // 2)
            q = generate_prime(bits // 2)
            if p == q:
                continue
            phi = (p - 1) * (q - 1)
            if phi % e == 0:
                continue
            self.n, self.e = p * q, e
            self.d = pow(e, -1, phi)
            break

    def encrypt_int(self, m):
        return pow(m, self.e, self.n)

    def decrypt_int(self, c):
        return pow(c, self.d, self.n)

    def encrypt(self, message):
        from .util import pkcs7_pad
        # 0x01 marks the start of the message so leading zero bytes survive.
        data = pkcs7_pad(b"\x01" + message, 16)
        return self.encrypt_int(int.from_bytes(data, "big"))

    def decrypt(self, ciphertext):
        from .util import pkcs7_unpad
        raw = self.decrypt_int(ciphertext).to_bytes((self.n.bit_length() + 7) // 8, "big")
        raw = raw.lstrip(b"\x00")
        if not raw or raw[0] != 1:
            raise ValueError("not a padded message for this key")
        return pkcs7_unpad(raw, 16)[1:]


def integer_nth_root(x, n):
    if x == 0:
        return 0
    low, high = 0, 1 << ((x.bit_length() // n) + 2)
    while low < high:
        mid = (low + high + 1) // 2
        if mid ** n <= x:
            low = mid
        else:
            high = mid - 1
    return low


def crt(residues, moduli):
    total = 1
    for m in moduli:
        total *= m
    result = 0
    for r, m in zip(residues, moduli):
        partial = total // m
        result += r * partial * pow(partial, -1, m)
    return result % total


def c40_broadcast_attack(message, e=3, bits=512):
    """Same message under three e=3 keys: CRT the ciphertexts, then take the cube root."""
    keys = [RSA(bits, e) for _ in range(e)]
    m = int.from_bytes(message, "big")
    ciphertexts = [key.encrypt_int(m) for key in keys]
    combined = crt(ciphertexts, [key.n for key in keys])
    root = integer_nth_root(combined, e)
    return root.to_bytes((root.bit_length() + 7) // 8, "big"), message

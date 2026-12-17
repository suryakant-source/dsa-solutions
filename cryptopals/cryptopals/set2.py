"""Set 2: Block crypto - padding, CBC, oracles and bit-flipping."""

import os
import random
from urllib.parse import quote

from .aes import AES
from .util import (
    BadPadding, cbc_decrypt, cbc_encrypt, ecb_decrypt, ecb_encrypt, pkcs7_pad,
    pkcs7_unpad, pkcs7_valid, rand_bytes, random_key, xor,
)

# --- 9: PKCS#7 padding -----------------------------------------------------


def c9_pad(plaintext, block_size=20):
    return pkcs7_pad(plaintext, block_size)


# --- 10: CBC mode ----------------------------------------------------------


def c10_decrypt(key, iv, ciphertext):
    return cbc_decrypt(key, iv, ciphertext)


# --- 11: an ECB/CBC detection oracle ---------------------------------------

def _aes(key):
    return AES(key)


def encryption_oracle_c11(plaintext, rng=random):
    """Encrypt under ECB or CBC with a random key and 5-10 random bytes either side."""
    key = rand_bytes(16)
    pre = rand_bytes(rng.randint(5, 10))
    post = rand_bytes(rng.randint(5, 10))
    data = pre + plaintext + post
    if rng.random() < 0.5:
        return "ecb", ecb_encrypt(key, data)
    iv = rand_bytes(16)
    return "cbc", cbc_encrypt(key, iv, data)


def detect_block_mode(ciphertext, block_size=16):
    """ECB leaves identical plaintext blocks identical; CBC does not."""
    blocks = [ciphertext[i:i + block_size] for i in range(0, len(ciphertext), block_size)]
    return "ecb" if len(blocks) != len(set(blocks)) else "cbc"


# --- 12/14: byte-at-a-time ECB decryption ----------------------------------

C12_UNKNOWN = (
    b"Um9sbGluJyBpbiBteSA1LjAKV2l0aCBteSByYWctdG9wIGRvd24gc28gbXkgaGFpciBjYW4gYmxvdwpU"
    b"aGUgZ2luZ2x5IGJsb2NrcyBzaXRlIG9uIHJvY2sgJ3JvbGwu"
)
import base64 as _b64

C12_PLAINTEXT = _b64.b64decode(C12_UNKNOWN)


class ECBAppendOracle:
    """AES-ECB(key, prefix + attacker_input + secret). Key and prefix are fixed."""

    def __init__(self, secret=C12_PLAINTEXT, prefix=b"", key=None):
        self.key = key or rand_bytes(16)
        self.secret = secret
        self.prefix = prefix
        self._aes = AES(self.key)

    def __call__(self, attacker_input):
        data = pkcs7_pad(self.prefix + attacker_input + self.secret, 16)
        return b"".join(self._aes.encrypt_block(data[i:i + 16]) for i in range(0, len(data), 16))

    def block_at(self, attacker_input, block_index):
        """Encrypt just one block of the same message.

        ECB encrypts blocks independently, so the byte-at-a-time attack can
        compute the single block it compares instead of the whole ciphertext.
        """
        data = self.prefix + attacker_input + self.secret
        start = block_index * 16
        chunk = data[start:start + 16]
        if not chunk:
            return None
        if len(chunk) < 16:
            chunk = pkcs7_pad(chunk, 16)[:16]
        return self._aes.encrypt_block(chunk)


def find_block_size(oracle):
    base = len(oracle(b""))
    for n in range(1, 65):
        size = len(oracle(b"A" * n))
        if size != base:
            return size - base
    raise RuntimeError("could not determine block size")


def _blocks(data, size=16):
    return [data[i:i + size] for i in range(0, len(data), size)]


def find_prefix_length(oracle, block_size=16):
    """Return (prefix_len_mod, filler, first_secret_block) for an unknown prefix.

    Two identical ciphertext blocks first appear at the smallest number of filler
    bytes that lets two whole blocks of filler sit after the prefix, so that
    filler count puts the secret on a block boundary: prefix_len = -filler (mod
    block_size). The block right after those two filler blocks is the first block
    of the secret, which is the anchor the byte-at-a-time loop needs.
    """
    for filler in range(1, 3 * block_size + 1):
        blocks = _blocks(oracle(b"A" * filler), block_size)
        for i in range(len(blocks) - 1):
            if blocks[i] == blocks[i + 1]:
                return (-filler) % block_size, filler, i + 2
    raise RuntimeError("could not align the prefix")


def break_ecb_append(oracle, block_size=16, max_len=512):
    """Recover the secret appended by an ECB oracle, byte by byte."""
    _prefix_mod, align, first_secret_block = find_prefix_length(oracle, block_size)
    secret_len = len(oracle(b"A" * align)) - first_secret_block * block_size
    known = b""
    fast = getattr(oracle, "block_at", None)
    for _ in range(min(secret_len, max_len)):
        fill = block_size - 1 - (len(known) % block_size)
        target_block = first_secret_block + (fill + len(known)) // block_size
        probe = b"A" * (align + fill)   # the known bytes come from the secret itself
        if fast is not None:
            target = fast(probe, target_block)
        else:
            target = _blocks(oracle(probe), block_size)[target_block]
        for guess in range(256):
            candidate_input = b"A" * (align + fill) + known + bytes([guess])
            if fast is not None:
                candidate = fast(candidate_input, target_block)
            else:
                candidate = _blocks(oracle(candidate_input), block_size)[target_block]
            if candidate == target:
                known += bytes([guess])
                break
        else:
            return known
        if known.endswith(b"}"):     # nothing in these secrets ends this way; keeps loops bounded
            break
    return known


def _strip_padding(data, block_size=16):
    """The last block recovered is padding, not secret; drop it if it is valid."""
    data = data[:len(data) - (len(data) % block_size)]
    try:
        return pkcs7_unpad(data, block_size)
    except BadPadding:
        return data


def c12_break(oracle, block_size=16):
    return _strip_padding(break_ecb_append(oracle, block_size), block_size)


def c14_break(oracle, block_size=16):
    return _strip_padding(break_ecb_append(oracle, block_size), block_size)


# --- 13: ECB cut-and-paste -------------------------------------------------

PROFILE_KEY = rand_bytes(16)


def kv_parse(s):
    out = {}
    for pair in s.split("&"):
        if "=" in pair:
            k, v = pair.split("=", 1)
            out[k] = v
    return out


def profile_for(email):
    email = email.replace("&", "").replace("=", "")
    return "email=" + email + "&uid=10&role=user"


def profile_encrypt(email, key=PROFILE_KEY):
    return ecb_encrypt(key, profile_for(email).encode())


def profile_decrypt(ct, key=PROFILE_KEY):
    return kv_parse(ecb_decrypt(key, ct).decode("latin-1"))


def c13_forge_admin(key=PROFILE_KEY):
    """Build an admin profile out of two ciphertexts, never asking for one."""
    # 13 filler bytes put "&uid=10&role=" right up to a block boundary, so the
    # block holding "user" can be swapped for a block holding "admin".
    normal = profile_encrypt("A" * 13, key)
    # Put "admin" plus valid padding in the block after the 16-byte first block.
    injected = profile_encrypt("A" * 10 + "admin" + "\x0b" * 11, key)
    forged = normal[:32] + injected[16:32]
    return forged, profile_decrypt(forged, key)


# --- 15: PKCS#7 validation -------------------------------------------------


def c15_validate(data, block_size=16):
    return pkcs7_valid(data, block_size)


# --- 16: CBC bit-flipping --------------------------------------------------

C16_KEY = rand_bytes(16)
C16_IV = rand_bytes(16)
C16_PREFIX = b"comment1=cooking%20MCs;userdata="
C16_SUFFIX = b";comment2=%20like%20a%20pound%20of%20bacon"


def c16_encrypt(userdata, key=C16_KEY, iv=C16_IV):
    clean = userdata.replace(b";", b"%3B").replace(b"=", b"%3D")
    return cbc_encrypt(key, iv, C16_PREFIX + clean + C16_SUFFIX)


def c16_is_admin(ciphertext, key=C16_KEY, iv=C16_IV):
    pt = cbc_decrypt(key, iv, ciphertext, unpad=False)
    return b";admin=true;" in pt


def c16_forge(key=C16_KEY, iv=C16_IV):
    """Flip IV bits so a block of our input decrypts to ";admin=true;"."""
    userdata = b"AadminAtrueAAAA"
    ct = bytearray(c16_encrypt(userdata, key, iv))
    # Our input sits in block 2 (the prefix is exactly two blocks); flip block 1,
    # the ciphertext block that is XORed into block 2 on decryption.
    flips = {0: ord("A") ^ ord(";"), 6: ord("A") ^ ord("="), 11: ord("A") ^ ord(";")}
    for offset, mask in flips.items():
        ct[16 + offset] ^= mask
    return bytes(ct)

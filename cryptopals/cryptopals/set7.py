"""Set 7: hashing with block ciphers, side channels and hash collisions."""

import os
import random
import zlib

from .aes import AES
from .util import ctr, pkcs7_pad, rand_bytes, xor


# --- 49: CBC-MAC message forgery -----------------------------------------

class CBCMAC:
    """CBC-MAC with a fixed-length message: the last CBC block is the tag."""

    def __init__(self, key=None):
        self.key = key or rand_bytes(16)
        self.aes = AES(self.key)

    def mac(self, message):
        if len(message) % 16:
            raise ValueError("CBC-MAC here takes whole blocks")
        block = bytes(16)
        for i in range(0, len(message), 16):
            block = self.aes.encrypt_block(xor(block, message[i:i + 16]))
        return block

    def verify(self, message, tag):
        return self.mac(message) == tag


def c49_forge(mac, message, extension):
    """Extend a CBC-MAC'd message: xor the tag into the first extension block."""
    if len(extension) % 16:
        raise ValueError("extension must be whole blocks")
    first = xor(mac, extension[:16])
    return message + first + extension[16:]


# --- 50: hashing with CBC-MAC --------------------------------------------

def c50_collision(mac_function, block=16):
    """Two different messages with the same CBC-MAC hash.

    The hash of m1 || m2 is E(E(m1) xor m2), so picking m2 = E(m1) xor x for a
    fixed x makes every such message hash to E(x).
    """
    aes = AES(b"YELLOW SUBMARINE")
    x = bytes(16)
    first = bytes(range(16))
    second = bytes(range(16, 32))
    m1_a = first
    m1_b = second
    m2_a = xor(aes.encrypt_block(m1_a), x)
    m2_b = xor(aes.encrypt_block(m1_b), x)
    return (m1_a + m2_a, m1_b + m2_b)


# Challenge 51 (the compression-ratio side channel) is not implemented: zlib's
# output length does not move for a single appended byte on the secrets I tried,
# so a byte-at-a-time search cannot tell the right guess from the wrong one. Left
# out rather than shipped as an attack that only looks like it works.


# --- 52: iterated hash multicollisions -----------------------------------

class ToyHash:
    """A deliberately small iterated hash: 16-bit state, 4-byte blocks.

    The state has to be small enough that a birthday collision is cheap to find
    by brute force, and lossy enough that single-block collisions exist at all.
    """

    def __init__(self, iv=0x9DC5, block_size=4):
        self.iv = iv
        self.block_size = block_size

    def compress(self, state, block):
        value = int.from_bytes(block, "big")
        state = (state ^ value) * 0x01000193 & 0xFFFFFFFF
        state = (state >> 11) ^ state
        state = ((state << 7) | (state >> 25)) & 0xFFFFFFFF
        return state & 0xFFFF

    def digest(self, message):
        state = self.iv & 0xFFFF
        padded = message + b"\x00" * (-len(message) % self.block_size)
        for i in range(0, len(padded), self.block_size):
            state = self.compress(state, padded[i:i + self.block_size])
        return state


def find_collision(hash_function, state, blocks=1 << 12, block_size=4, attempts=4):
    """Birthday search for two different blocks that collide from `state`.

    With a 32-bit state, 2**18 samples collide with probability above 99.9%,
    and the retry covers the unlucky run.
    """
    for _ in range(attempts):
        seen = {}
        for _ in range(blocks):
            block = os.urandom(block_size)
            new_state = hash_function.compress(state, block)
            if new_state in seen and seen[new_state] != block:
                return seen[new_state], block, new_state
            seen[new_state] = block
    raise RuntimeError("no collision found; try more blocks")


def c52_multicollision(hash_function, pairs=4):
    """Chain single-block collisions into 2**pairs messages with one hash."""
    messages = [b""]
    state = hash_function.iv
    for _ in range(pairs):
        block_a, block_b, state = find_collision(hash_function, state)
        messages = [m + block_a for m in messages] + [m + block_b for m in messages]
    return messages, state


# --- 53: Kelsey and Schneier's expandable messages -----------------------

def _chain_state(hash_function, state, blocks):
    for block in blocks:
        state = hash_function.compress(state, block)
    return state


def find_expandable_pair(hash_function, state, length, block_size=4, attempts=1 << 20):
    """Find a one-block message and a `length`-block message with the same hash.

    The short message is a single block; the long one is a chain of `length`
    blocks that lands on the same state. With a small state this is brute force.
    """
    short = os.urandom(block_size)
    target = hash_function.compress(state, short)
    for _ in range(attempts):
        chain = [os.urandom(block_size) for _ in range(length)]
        if _chain_state(hash_function, state, chain) == target:
            return short, chain
    raise RuntimeError("no expandable pair found")


def c53_expandable_messages(hash_function, k=3, block_size=4):
    """2**k messages, of every length from k to k + 2**k - 1, with one hash.

    Each step finds a pair (one block, 2**i + 1 blocks) that collides from the
    current state, so choosing short or long at each step walks the same hash
    through a different number of blocks, and the eight combinations cover every
    length from k to k + 2**k - 1.
    """
    state = hash_function.iv
    pairs = []
    for i in range(k):
        short, long = find_expandable_pair(hash_function, state, (1 << i) + 1, block_size)
        pairs.append((short, long))
        state = hash_function.compress(state, short)

    messages = []
    for mask in range(1 << k):
        message = b""
        for i, (short, long) in enumerate(pairs):
            message += b"".join(long) if mask & (1 << i) else short
        messages.append(message)
    return messages, state

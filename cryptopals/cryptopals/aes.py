"""A from-scratch AES-128 (FIPS-197) block cipher.

Only 128-bit keys are needed for the Cryptopals challenges, so that is what
this implements: the S-box is generated from the field inverse rather than
typed in, and encryption/decryption are plain FIPS-197 round functions.
"""


def _rotl8(x, n):
    return ((x << n) | (x >> (8 - n))) & 0xFF


def _gmul(a, b):
    """Multiply two bytes in GF(2^8) modulo x^8+x^4+x^3+x+1."""
    p = 0
    for _ in range(8):
        if b & 1:
            p ^= a
        hi = a & 0x80
        a = (a << 1) & 0xFF
        if hi:
            a ^= 0x1B
        b >>= 1
    return p


def _build_sbox():
    sbox = [0] * 256
    p = q = 1
    while True:
        p = (p ^ ((p << 1) & 0xFF) ^ (0x1B if p & 0x80 else 0)) & 0xFF
        q ^= (q << 1) & 0xFF
        q ^= (q << 2) & 0xFF
        q ^= (q << 4) & 0xFF
        q &= 0xFF
        if q & 0x80:
            q ^= 0x09
        sbox[p] = (q ^ _rotl8(q, 1) ^ _rotl8(q, 2) ^ _rotl8(q, 3) ^ _rotl8(q, 4) ^ 0x63) & 0xFF
        if p == 1:
            break
    sbox[0] = 0x63
    return sbox


SBOX = _build_sbox()
INV_SBOX = [0] * 256
for _i, _v in enumerate(SBOX):
    INV_SBOX[_v] = _i


def _add_round_key(state, round_key):
    return [s ^ k for s, k in zip(state, round_key)]


def _sub_bytes(state, box=SBOX):
    return [box[b] for b in state]


def _shift_rows(state):
    out = [0] * 16
    for c in range(4):
        for r in range(4):
            out[4 * c + r] = state[4 * ((c + r) % 4) + r]
    return out


def _inv_shift_rows(state):
    out = [0] * 16
    for c in range(4):
        for r in range(4):
            out[4 * c + r] = state[4 * ((c - r) % 4) + r]
    return out


# Multiplication tables: _gmul in a tight loop is what makes a pure-Python AES
# slow, and the byte-at-a-time attacks make hundreds of thousands of block calls.
_M2 = [_gmul(i, 2) for i in range(256)]
_M3 = [_gmul(i, 3) for i in range(256)]
_M9 = [_gmul(i, 9) for i in range(256)]
_M11 = [_gmul(i, 11) for i in range(256)]
_M13 = [_gmul(i, 13) for i in range(256)]
_M14 = [_gmul(i, 14) for i in range(256)]


def _mix_columns(state):
    m2, m3 = _M2, _M3
    out = [0] * 16
    for c in range(4):
        a0, a1, a2, a3 = state[4 * c:4 * c + 4]
        out[4 * c + 0] = m2[a0] ^ m3[a1] ^ a2 ^ a3
        out[4 * c + 1] = a0 ^ m2[a1] ^ m3[a2] ^ a3
        out[4 * c + 2] = a0 ^ a1 ^ m2[a2] ^ m3[a3]
        out[4 * c + 3] = m3[a0] ^ a1 ^ a2 ^ m2[a3]
    return out


def _inv_mix_columns(state):
    m9, m11, m13, m14 = _M9, _M11, _M13, _M14
    out = [0] * 16
    for c in range(4):
        a0, a1, a2, a3 = state[4 * c:4 * c + 4]
        out[4 * c + 0] = m14[a0] ^ m11[a1] ^ m13[a2] ^ m9[a3]
        out[4 * c + 1] = m9[a0] ^ m14[a1] ^ m11[a2] ^ m13[a3]
        out[4 * c + 2] = m13[a0] ^ m9[a1] ^ m14[a2] ^ m11[a3]
        out[4 * c + 3] = m11[a0] ^ m13[a1] ^ m9[a2] ^ m14[a3]
    return out


class AES:
    """AES-128 block cipher: 16-byte key, 16-byte blocks."""

    block_size = 16
    rounds = 10

    def __init__(self, key):
        if len(key) != 16:
            raise ValueError("AES here takes a 16-byte key")
        self.key = bytes(key)
        self.round_keys = self._expand_key(self.key)

    @staticmethod
    def _expand_key(key):
        w = [list(key[i:i + 4]) for i in range(0, 16, 4)]
        rcon = 1
        for i in range(4, 44):
            temp = list(w[i - 1])
            if i % 4 == 0:
                temp = temp[1:] + temp[:1]              # RotWord
                temp = [SBOX[b] for b in temp]          # SubWord
                temp[0] ^= rcon
                rcon = _gmul(rcon, 2)
            w.append([w[i - 4][j] ^ temp[j] for j in range(4)])
        keys = []
        for r in range(11):
            flat = []
            for word in w[4 * r:4 * r + 4]:
                flat.extend(word)
            keys.append(flat)
        return keys

    def encrypt_block(self, block):
        if len(block) != 16:
            raise ValueError("block must be 16 bytes")
        s = _add_round_key(list(block), self.round_keys[0])
        for r in range(1, self.rounds):
            s = _sub_bytes(s)
            s = _shift_rows(s)
            s = _mix_columns(s)
            s = _add_round_key(s, self.round_keys[r])
        s = _sub_bytes(s)
        s = _shift_rows(s)
        s = _add_round_key(s, self.round_keys[self.rounds])
        return bytes(s)

    def decrypt_block(self, block):
        if len(block) != 16:
            raise ValueError("block must be 16 bytes")
        s = _add_round_key(list(block), self.round_keys[self.rounds])
        for r in range(self.rounds - 1, 0, -1):
            s = _inv_shift_rows(s)
            s = _sub_bytes(s, INV_SBOX)
            s = _add_round_key(s, self.round_keys[r])
            s = _inv_mix_columns(s)
        s = _inv_shift_rows(s)
        s = _sub_bytes(s, INV_SBOX)
        s = _add_round_key(s, self.round_keys[0])
        return bytes(s)

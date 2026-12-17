"""The Mersenne Twister MT19937, plus the state-recovery tools the attacks need."""

N = 624
M = 397
MATRIX_A = 0x9908B0DF
UPPER_MASK = 0x80000000
LOWER_MASK = 0x7FFFFFFF


def temper(y):
    y ^= y >> 11
    y ^= (y << 7) & 0x9D2C5680
    y ^= (y << 15) & 0xEFC60000
    y ^= y >> 18
    return y & 0xFFFFFFFF


def _undo_right_shift(y, shift):
    x = 0
    for i in range(31, -1, -1):
        bit = (y >> i) & 1
        if i + shift < 32:
            bit ^= (x >> (i + shift)) & 1
        x |= bit << i
    return x


def _undo_left_shift_mask(y, shift, mask):
    x = 0
    for i in range(32):
        bit = (y >> i) & 1
        if i - shift >= 0:
            bit ^= ((x >> (i - shift)) & 1) & ((mask >> i) & 1)
        x |= bit << i
    return x


def untemper(y):
    """Recover the internal state word that temper() turned into y."""
    y = _undo_right_shift(y, 18)
    y = _undo_left_shift_mask(y, 15, 0xEFC60000)
    y = _undo_left_shift_mask(y, 7, 0x9D2C5680)
    y = _undo_right_shift(y, 11)
    return y & 0xFFFFFFFF


class MT19937:
    def __init__(self, seed):
        self.mt = [0] * N
        self.index = N
        self.mt[0] = seed & 0xFFFFFFFF
        for i in range(1, N):
            self.mt[i] = (1812433253 * (self.mt[i - 1] ^ (self.mt[i - 1] >> 30)) + i) & 0xFFFFFFFF

    def _twist(self):
        for i in range(N):
            y = (self.mt[i] & UPPER_MASK) | (self.mt[(i + 1) % N] & LOWER_MASK)
            self.mt[i] = self.mt[(i + M) % N] ^ (y >> 1) ^ (MATRIX_A if y & 1 else 0)
        self.index = 0

    def extract(self):
        if self.index >= N:
            self._twist()
        y = self.mt[self.index]
        self.index += 1
        return temper(y)

    def state(self):
        """The 624 state words, in the order they would be produced."""
        if self.index >= N:
            self._twist()
        return list(self.mt)

    def clone_from_outputs(self, outputs):
        """Rebuild a generator that produces the same stream from 624 outputs."""
        if len(outputs) < N:
            raise ValueError("need 624 outputs")
        clone = MT19937(0)
        clone.mt = [untemper(o) for o in outputs[:N]]
        clone.index = N
        return clone


def mt_stream_keystream(seed, length):
    """MT19937 used as a stream cipher: little-endian words, low byte first."""
    gen = MT19937(seed)
    out = bytearray()
    while len(out) < length:
        out.extend(gen.extract().to_bytes(4, "little"))
    return bytes(out[:length])


def mt_stream_encrypt(seed, data):
    ks = mt_stream_keystream(seed, len(data))
    return bytes(a ^ b for a, b in zip(data, ks))

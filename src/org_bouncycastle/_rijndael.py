"""Rijndael per the specification: block and key of 16, 20, 24, 28 or 32 bytes."""
from __future__ import annotations


def _xtime(a: int) -> int:
    a <<= 1
    return (a ^ 0x11B) & 0xFF if a & 0x100 else a


def _mul(a: int, b: int) -> int:
    r = 0
    while b:
        if b & 1:
            r ^= a
        a = _xtime(a)
        b >>= 1
    return r


def _build_sbox():
    inv = [0] * 256
    for x in range(1, 256):
        for y in range(1, 256):
            if _mul(x, y) == 1:
                inv[x] = y
                break
    sbox = [0] * 256
    for x in range(256):
        b = inv[x]
        s = b
        for _ in range(4):
            b = ((b << 1) | (b >> 7)) & 0xFF
            s ^= b
        sbox[x] = s ^ 0x63
    inv_sbox = [0] * 256
    for i, v in enumerate(sbox):
        inv_sbox[v] = i
    return sbox, inv_sbox


SBOX, INV_SBOX = _build_sbox()
_MUL = {k: [_mul(i, k) for i in range(256)] for k in (2, 3, 9, 11, 13, 14)}
_SHIFTS = {4: (0, 1, 2, 3), 5: (0, 1, 2, 3), 6: (0, 1, 2, 3), 7: (0, 1, 2, 4), 8: (0, 1, 3, 4)}


class Rijndael:

    def __init__(self, key: bytes, block_size: int) -> None:
        self.nb = block_size // 4
        nk = len(key) // 4
        self.nr = max(self.nb, nk) + 6
        words = [list(key[4 * i:4 * i + 4]) for i in range(nk)]
        rcon = 1
        for i in range(nk, self.nb * (self.nr + 1)):
            temp = list(words[i - 1])
            if i % nk == 0:
                temp = temp[1:] + temp[:1]
                temp = [SBOX[b] for b in temp]
                temp[0] ^= rcon
                rcon = _xtime(rcon)
            elif nk > 6 and i % nk == 4:
                temp = [SBOX[b] for b in temp]
            words.append([words[i - nk][j] ^ temp[j] for j in range(4)])
        self.round_keys = [sum(words[r * self.nb:(r + 1) * self.nb], []) for r in range(self.nr + 1)]
        self.shifts = _SHIFTS[self.nb]

    def _add(self, state, rnd):
        key = self.round_keys[rnd]
        return [s ^ k for s, k in zip(state, key)]

    def _shift_rows(self, state, inverse=False):
        nb, out = self.nb, [0] * len(state)
        for c in range(nb):
            for r in range(4):
                shift = self.shifts[r]
                src = (c + shift) % nb if not inverse else (c - shift) % nb
                out[4 * c + r] = state[4 * src + r]
        return out

    def _mix_columns(self, state, inverse=False):
        out = list(state)
        m2, m3, m9, m11, m13, m14 = (_MUL[k] for k in (2, 3, 9, 11, 13, 14))
        for c in range(self.nb):
            a0, a1, a2, a3 = state[4 * c:4 * c + 4]
            if not inverse:
                out[4 * c:4 * c + 4] = [m2[a0] ^ m3[a1] ^ a2 ^ a3, a0 ^ m2[a1] ^ m3[a2] ^ a3,
                                        a0 ^ a1 ^ m2[a2] ^ m3[a3], m3[a0] ^ a1 ^ a2 ^ m2[a3]]
            else:
                out[4 * c:4 * c + 4] = [m14[a0] ^ m11[a1] ^ m13[a2] ^ m9[a3],
                                        m9[a0] ^ m14[a1] ^ m11[a2] ^ m13[a3],
                                        m13[a0] ^ m9[a1] ^ m14[a2] ^ m11[a3],
                                        m11[a0] ^ m13[a1] ^ m9[a2] ^ m14[a3]]
        return out

    def encrypt(self, block: bytes) -> bytes:
        state = self._add(list(block), 0)
        for rnd in range(1, self.nr + 1):
            state = [SBOX[b] for b in state]
            state = self._shift_rows(state)
            if rnd != self.nr:
                state = self._mix_columns(state)
            state = self._add(state, rnd)
        return bytes(state)

    def decrypt(self, block: bytes) -> bytes:
        state = self._add(list(block), self.nr)
        for rnd in range(self.nr - 1, -1, -1):
            state = self._shift_rows(state, inverse=True)
            state = [INV_SBOX[b] for b in state]
            state = self._add(state, rnd)
            if rnd != 0:
                state = self._mix_columns(state, inverse=True)
        return bytes(state)

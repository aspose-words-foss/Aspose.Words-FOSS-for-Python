"""Org.BouncyCastle.Crypto.Prng.DigestRandomGenerator — byte by byte, as in BouncyCastle."""
from __future__ import annotations

import threading

from org_bouncycastle.irandomgenerator import IRandomGenerator

CYCLE_COUNT = 10


class DigestRandomGenerator(IRandomGenerator):

    def __init__(self, digest) -> None:
        """DigestRandomGenerator(IDigest digest)."""
        self._digest = digest
        self._seed = bytearray(digest.get_digest_size())
        self._seed_counter = 1
        self._state = bytearray(digest.get_digest_size())
        self._state_counter = 1
        self._lock = threading.RLock()

    def add_seed_material(self, seed) -> None:
        """AddSeedMaterial(byte[] inSeed) and AddSeedMaterial(long rSeed)."""
        with self._lock:
            if isinstance(seed, int):
                self._digest_add_counter(seed)
            else:
                self._digest.block_update(seed, 0, len(seed))
            self._digest.block_update(self._seed, 0, len(self._seed))
            self._digest.do_final(self._seed, 0)

    def next_bytes(self, *args) -> None:
        """NextBytes(byte[] bytes), NextBytes(byte[] bytes, int start, int len)."""
        if len(args) == 1:
            output, start, length = args[0], 0, len(args[0])
        elif len(args) == 3:
            output, start, length = args
        else:
            raise TypeError("NextBytes takes (bytes) or (bytes, start, len)")
        with self._lock:
            state_off = 0
            self._generate_state()
            for i in range(start, start + length):
                if state_off == len(self._state):
                    self._generate_state()
                    state_off = 0
                output[i] = self._state[state_off]
                state_off += 1

    def _cycle_seed(self) -> None:
        self._digest.block_update(self._seed, 0, len(self._seed))
        self._digest_add_counter(self._seed_counter)
        self._seed_counter += 1
        self._digest.do_final(self._seed, 0)

    def _generate_state(self) -> None:
        self._digest_add_counter(self._state_counter)
        self._state_counter += 1
        self._digest.block_update(self._state, 0, len(self._state))
        self._digest.block_update(self._seed, 0, len(self._seed))
        self._digest.do_final(self._state, 0)
        if self._state_counter % CYCLE_COUNT == 0:
            self._cycle_seed()

    def _digest_add_counter(self, value: int) -> None:
        self._digest.block_update((value & 0xFFFFFFFFFFFFFFFF).to_bytes(8, "little"), 0, 8)

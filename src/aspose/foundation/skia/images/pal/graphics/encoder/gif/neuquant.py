from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import IndexOutOfRangeException
else:
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')


def _cdiv(a: int, b: int) -> int:
    """C# integer division: truncates toward zero."""
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q


def _checked_index(xs, i: int) -> int:
    """C# array index check: a negative or too large index raises."""
    if 0 <= i < len(xs):
        return i
    raise IndexOutOfRangeException()


class NeuQuant:
    __netsize: int = 256
    __prime_1: int = 499
    __prime_2: int = 491
    __prime_3: int = 487
    __prime_4: int = 503
    __minpicturebytes: int = 3 * __prime_4
    __maxnetpos: int = __netsize - 1
    __netbiasshift: int = 4
    __ncycles: int = 100
    __intbiasshift: int = 16
    __intbias: int = 1 << __intbiasshift
    __gammashift: int = 10
    __gamma: int = 1 << __gammashift
    __betashift: int = 10
    __beta: int = __intbias >> __betashift
    __betagamma: int = __intbias << (__gammashift - __betashift)
    __initrad: int = __netsize >> 3
    __radiusbiasshift: int = 6
    __radiusbias: int = 1 << __radiusbiasshift
    __initradius: int = __initrad * __radiusbias
    __radiusdec: int = 30
    __alphabiasshift: int = 10
    __initalpha: int = 1 << __alphabiasshift
    __radbiasshift: int = 8
    __radbias: int = 1 << __radbiasshift
    __alpharadbshift: int = __alphabiasshift + __radbiasshift
    __alpharadbias: int = 1 << __alpharadbshift

    def __init__(self, thepic: list[int], len: int, sample: int) -> None:
        self.__alphadec: int = 0
        self.__thepicture: list[int] = thepic
        self.__lengthcount: int = len
        self.__samplefac: int = sample
        self.__network: list[list[int]] = [None] * self.__netsize
        self.__netindex: list[int] = [0] * 256
        self.__bias: list[int] = [0] * self.__netsize
        self.__freq: list[int] = [0] * self.__netsize
        self.__radpower: list[int] = [0] * self.__initrad

        for i in range(self.__netsize):
            self.__network[i] = [0, 0, 0, 0]
            p = self.__network[i]
            p[0] = p[1] = p[2] = (i << (self.__netbiasshift + 8)) // self.__netsize
            self.__freq[i] = self.__intbias // self.__netsize
            self.__bias[i] = 0

    def alterneigh(self, rad: int, i: int, b: int, g: int, r: int) -> None:
        lo = i - rad
        if lo < -1:
            lo = -1
        hi = i + rad
        if hi > self.__netsize:
            hi = self.__netsize

        j = i + 1
        k = i - 1
        m = 1
        while (j < hi) or (k > lo):
            a = self.__radpower[_checked_index(self.__radpower, m)]
            m += 1
            if j < hi:
                p = self.__network[j]
                j += 1
                try:
                    p[0] -= _cdiv(a * (p[0] - b), self.__alpharadbias)
                    p[1] -= _cdiv(a * (p[1] - g), self.__alpharadbias)
                    p[2] -= _cdiv(a * (p[2] - r), self.__alpharadbias)
                except Exception:
                    # TODO: Maybe unchecked block can be used instead of this catch.
                    pass  # prevents 1.3 miscompilation
            if k > lo:
                p = self.__network[k]
                k -= 1
                try:
                    p[0] -= _cdiv(a * (p[0] - b), self.__alpharadbias)
                    p[1] -= _cdiv(a * (p[1] - g), self.__alpharadbias)
                    p[2] -= _cdiv(a * (p[2] - r), self.__alpharadbias)
                except Exception:
                    # TODO: Maybe unchecked block can be used instead of this catch.
                    pass

    def altersingle(self, alpha: int, i: int, b: int, g: int, r: int) -> None:
        # alter hit neuron
        n = self.__network[i]
        n[0] -= _cdiv(alpha * (n[0] - b), self.__initalpha)
        n[1] -= _cdiv(alpha * (n[1] - g), self.__initalpha)
        n[2] -= _cdiv(alpha * (n[2] - r), self.__initalpha)

    def color_map(self) -> list[int]:
        map_ = [0] * (3 * self.__netsize)
        index = [0] * self.__netsize
        for i in range(self.__netsize):
            index[self.__network[i][3]] = i
        k = 0
        for i in range(self.__netsize):
            j = index[i]
            map_[k] = self.__network[j][0] & 0xFF
            k += 1
            map_[k] = self.__network[j][1] & 0xFF
            k += 1
            map_[k] = self.__network[j][2] & 0xFF
            k += 1
        return map_

    def contest(self, b: int, g: int, r: int) -> int:
        # finds closest neuron (min dist) and updates freq
        # finds best neuron (min dist-bias) and returns position
        # for frequently chosen neurons, freq[i] is high and bias[i] is negative
        # bias[i] = gamma*((1/netsize)-freq[i])
        bestd = 0x7FFFFFFF  # ~(1 << 31)
        bestbiasd = bestd
        bestpos = -1
        bestbiaspos = bestpos

        for i in range(self.__netsize):
            n = self.__network[i]
            dist = n[0] - b
            if dist < 0:
                dist = -dist
            a = n[1] - g
            if a < 0:
                a = -a
            dist += a
            a = n[2] - r
            if a < 0:
                a = -a
            dist += a
            if dist < bestd:
                bestd = dist
                bestpos = i
            biasdist = dist - (self.__bias[i] >> (self.__intbiasshift - self.__netbiasshift))
            if biasdist < bestbiasd:
                bestbiasd = biasdist
                bestbiaspos = i
            betafreq = self.__freq[i] >> self.__betashift
            self.__freq[i] -= betafreq
            self.__bias[i] += betafreq << self.__gammashift
        self.__freq[bestpos] += self.__beta
        self.__bias[bestpos] -= self.__betagamma
        return bestbiaspos

    def inxbuild(self) -> None:
        previouscol = 0
        startpos = 0
        for i in range(self.__netsize):
            p = self.__network[i]
            smallpos = i
            smallval = p[1]  # index on g
            # find smallest in i..netsize-1
            for j in range(i + 1, self.__netsize):
                q = self.__network[j]
                if q[1] < smallval:
                    # index on g
                    smallpos = j
                    smallval = q[1]  # index on g
            q = self.__network[smallpos]
            # swap p (i) and q (smallpos) entries
            if i != smallpos:
                t = q[0]
                q[0] = p[0]
                p[0] = t
                t = q[1]
                q[1] = p[1]
                p[1] = t
                t = q[2]
                q[2] = p[2]
                p[2] = t
                t = q[3]
                q[3] = p[3]
                p[3] = t
            # smallval entry is now in position i
            if smallval != previouscol:
                self.__netindex[previouscol] = (startpos + i) >> 1
                for j in range(previouscol + 1, smallval):
                    self.__netindex[j] = i
                previouscol = smallval
                startpos = i
        self.__netindex[previouscol] = (startpos + self.__maxnetpos) >> 1
        for j in range(previouscol + 1, 256):
            self.__netindex[j] = self.__maxnetpos  # really 256

    def learn(self) -> None:
        if self.__lengthcount < self.__minpicturebytes:
            self.__samplefac = 1
        self.__alphadec = 30 + _cdiv(self.__samplefac - 1, 3)
        p = self.__thepicture
        pix = 0
        lim = self.__lengthcount
        samplepixels = _cdiv(self.__lengthcount, 3 * self.__samplefac)
        delta = _cdiv(samplepixels, self.__ncycles)
        alpha = self.__initalpha
        radius = self.__initradius

        rad = radius >> self.__radiusbiasshift
        if rad <= 1:
            rad = 0
        for i in range(rad):
            self.__radpower[i] = alpha * _cdiv(
                (rad * rad - i * i) * self.__radbias, rad * rad)

        # fprintf(stderr,"beginning 1D learning: initial radius=%d\n", rad);

        if self.__lengthcount < self.__minpicturebytes:
            step = 3
        elif (self.__lengthcount % self.__prime_1) != 0:
            step = 3 * self.__prime_1
        else:
            if (self.__lengthcount % self.__prime_2) != 0:
                step = 3 * self.__prime_2
            else:
                if (self.__lengthcount % self.__prime_3) != 0:
                    step = 3 * self.__prime_3
                else:
                    step = 3 * self.__prime_4

        i = 0
        while i < samplepixels:
            b = (p[pix + 0] & 0xFF) << self.__netbiasshift
            g = (p[pix + 1] & 0xFF) << self.__netbiasshift
            r = (p[pix + 2] & 0xFF) << self.__netbiasshift
            j = self.contest(b, g, r)

            self.altersingle(alpha, j, b, g, r)
            if rad != 0:
                self.alterneigh(rad, j, b, g, r)  # alter neighbours

            pix += step
            if pix >= lim:
                pix -= self.__lengthcount

            i += 1
            if delta == 0:
                delta = 1
            if i % delta == 0:
                alpha -= _cdiv(alpha, self.__alphadec)
                radius -= _cdiv(radius, self.__radiusdec)
                rad = radius >> self.__radiusbiasshift
                if rad <= 1:
                    rad = 0
                for j in range(rad):
                    self.__radpower[j] = alpha * _cdiv(
                        (rad * rad - j * j) * self.__radbias, rad * rad)
        # fprintf(stderr,"finished 1D learning: readonly alpha=%f !\n",((float)alpha)/initalpha);

    def map(self, b: int, g: int, r: int) -> int:
        bestd = 1000  # biggest possible dist is 256*3
        best = -1
        i = self.__netindex[_checked_index(self.__netindex, g)]  # index on g
        j = i - 1  # start at netindex[g] and work outwards

        while (i < self.__netsize) or (j >= 0):
            if i < self.__netsize:
                p = self.__network[i]
                dist = p[1] - g  # inx key
                if dist >= bestd:
                    i = self.__netsize  # stop iter
                else:
                    i += 1
                    if dist < 0:
                        dist = -dist
                    a = p[0] - b
                    if a < 0:
                        a = -a
                    dist += a
                    if dist < bestd:
                        a = p[2] - r
                        if a < 0:
                            a = -a
                        dist += a
                        if dist < bestd:
                            bestd = dist
                            best = p[3]
            if j >= 0:
                p = self.__network[j]
                dist = g - p[1]  # inx key - reverse dif
                if dist >= bestd:
                    j = -1  # stop iter
                else:
                    j -= 1
                    if dist < 0:
                        dist = -dist
                    a = p[0] - b
                    if a < 0:
                        a = -a
                    dist += a
                    if dist < bestd:
                        a = p[2] - r
                        if a < 0:
                            a = -a
                        dist += a
                        if dist < bestd:
                            bestd = dist
                            best = p[3]
        return best

    def process(self) -> list[int]:
        self.learn()
        self.unbiasnet()
        self.inxbuild()
        return self.color_map()

    def unbiasnet(self) -> None:
        for i in range(self.__netsize):
            self.__network[i][0] >>= self.__netbiasshift
            self.__network[i][1] >>= self.__netbiasshift
            self.__network[i][2] >>= self.__netbiasshift
            self.__network[i][3] = i  # record colour no
import builtins

__BASE: int = 65521
__NMAX: int = 5552


def adler_32(adler: int, buf: list[int], index: int, len: int) -> int:
    """Adler-32 of buf[index:index + len], continuing from adler; a null buf gives 1."""
    if buf is None:
        return 1

    # C# reads buf[index] through buf[index + len - 1] and throws
    # IndexOutOfRangeException at the first read outside the array. Nothing
    # else is observable before that, so the whole range is tested here, once.
    # The parameter `len` shadows the builtin, so the builtin is reached as
    # builtins.len.
    if len > 0 and (index < 0 or index + len > builtins.len(buf)):
        raise IndexError("Index was outside the bounds of the array.")

    s1 = adler & 0xFFFF
    s2 = (adler >> 16) & 0xFFFF

    remaining_len = len
    while remaining_len > 0:
        k = remaining_len if remaining_len < __NMAX else __NMAX
        remaining_len -= k
        for _ in range(k):
            s1 += (buf[index] & 0xFF)
            index += 1
            s2 += s1
        # s1 and s2 are never negative, so C# % and Python % agree here.
        s1 %= __BASE
        s2 %= __BASE
    return (s2 << 16) | s1
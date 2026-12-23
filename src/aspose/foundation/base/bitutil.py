

def bits_used(value: int) -> int:
    return bits_used_uint_32(value & 0xFFFFFFFF)


def bits_used_uint_32(value: int) -> int:
    cur_bit = 0x80000000
    bits = 32
    while ((value & cur_bit) == 0) and (bits > 1):
        cur_bit >>= 1
        bits -= 1

    return bits


def byte_to_bool(input: int) -> list[bool]:
    return [(input & (1 << i)) != 0 for i in range(8)]


def count_bits_int_32(i: int) -> int:
    MASK1 = 0x55555555
    MASK2 = 0x33333333
    MASK4 = 0x0F0F0F0F
    MASK8 = 0x00FF00FF
    MASK16 = 0x0000FFFF

    i = (i & MASK1) + ((i >> 1) & MASK1)
    i = (i & MASK2) + ((i >> 2) & MASK2)
    i = (i & MASK4) + ((i >> 4) & MASK4)
    i = (i & MASK8) + ((i >> 8) & MASK8)
    i = (i & MASK16) + ((i >> 16) & MASK16)

    return i


def count_bits_int_64(i: int) -> int:
    MASK1 = 0x5555555555555555
    MASK2 = 0x3333333333333333
    MASK4 = 0x0F0F0F0F0F0F0F0F
    MASK8 = 0x00FF00FF00FF00FF
    MASK16 = 0x0000FFFF0000FFFF
    MASK32 = 0x00000000FFFFFFFF

    i = (i & MASK1) + ((i >> 1) & MASK1)
    i = (i & MASK2) + ((i >> 2) & MASK2)
    i = (i & MASK4) + ((i >> 4) & MASK4)
    i = (i & MASK8) + ((i >> 8) & MASK8)
    i = (i & MASK16) + ((i >> 16) & MASK16)
    i = (i & MASK32) + ((i >> 32) & MASK32)

    return ((i + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def invert_bit(curValue: int, bitMask: int) -> int:
    return curValue ^ bitMask


def is_set_byte(curValue: int, bitMask: int) -> bool:
    return (curValue & bitMask) != 0


def is_set_int_32(curValue: int, bitMask: int) -> bool:
    return (curValue & bitMask) != 0


def is_set_u_int_16(curValue: int, bitMask: int) -> bool:
    return (curValue & bitMask) != 0


def is_set_u_int_32(curValue: int, bitMask: int) -> bool:
    return (curValue & bitMask) != 0


def reverse_bits(b: int) -> int:
    t1 = (b * 0x0802) & 0x22110
    t2 = (b * 0x8020) & 0x88440
    return (((t1 | t2) * 0x10101) >> 16) & 0xFF


def set_bit(curValue: int, bitMask: int, newValue: bool) -> int:
    if newValue:
        return curValue | bitMask
    else:
        return curValue & ~bitMask


def swap_int_16(value: int) -> int:
    return ((swap_u_int_16(value & 0xFFFF) + 0x8000) & 0xFFFF) - 0x8000


def swap_int_32(value: int) -> int:
    return ((swap_u_int_32(value & 0xFFFFFFFF) + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def swap_int_64(value: int) -> int:
    # the result is the signed reading of the 64-bit pattern
    result = (((value & 0x00000000000000FF) << 56) |
              ((value & 0x000000000000FF00) << 40) |
              ((value & 0x0000000000FF0000) << 24) |
              ((value & 0x00000000FF000000) << 8) |
              ((value & 0x000000FF00000000) >> 8) |
              ((value & 0x0000FF0000000000) >> 24) |
              ((value & 0x00FF000000000000) >> 40) |
              ((value >> 56) & 0x00000000000000FF))
    return ((result + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000


def swap_u_int_16(value: int) -> int:
    return (((value & 0x00FF) << 8) | ((value & 0xFF00) >> 8)) & 0xFFFF


def swap_u_int_32(value: int) -> int:
    return (((value & 0x000000FF) << 24) |
            ((value & 0x0000FF00) << 8) |
            ((value & 0x00FF0000) >> 8) |
            ((value & 0xFF000000) >> 24))


def truncate_bits(value: int, position: int) -> int:
    # C# masks the shift count of an int to its low 5 bits
    return value & ((1 << (position & 31)) - 1)
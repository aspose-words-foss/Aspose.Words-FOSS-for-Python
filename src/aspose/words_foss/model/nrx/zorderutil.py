__z_index_base_behind: int = -251658240
__z_index_base: int = 251658240


def truncate_long_to_int(longValue: int) -> int:
    if longValue < -2147483648:
        return -2147483648
    if longValue > 2147483647:
        return 2147483647
    return longValue


def z_index_to_z_order(zIndex: int, isBehindText: bool) -> int:
    base = __z_index_base_behind if isBehindText else __z_index_base
    return ((zIndex - base + 2147483648) & 0xFFFFFFFF) - 2147483648


def z_order_to_z_index(zOrder: int, isBehindText: bool) -> int:
    base = __z_index_base_behind if isBehindText else __z_index_base
    return ((zOrder * 0x0400 + base + 2147483648) & 0xFFFFFFFF) - 2147483648
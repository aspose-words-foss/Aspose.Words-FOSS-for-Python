from dotnet.encoding import Encoding, TextReader


def read_input(sourceTextReader: TextReader, target: list[int], start: int, count: int) -> int:
    # Returns 0 bytes if not enough space in target
    if len(target) == 0:
        return 0

    char_array = ['\x00'] * len(target)
    bytes_read = sourceTextReader.read(char_array, start, count)

    # Returns -1 if EOF
    if bytes_read == 0:
        return -1

    for index in range(start, start + bytes_read):
        if not 0 <= index < len(target):
            raise IndexError("Index was outside the bounds of the array.")
        target[index] = ord(char_array[index]) & 0xFF

    return bytes_read


def to_byte_array(sourceString: str) -> list[int]:
    return Encoding.UTF8.get_bytes(sourceString)


def to_char_array(byteArray: list[int]) -> list[str]:
    return Encoding.UTF8.get_chars(byteArray)


def ur_shift(number: int, bits: int) -> int:
    # URShift(int, int) and URShift(long, int) share this def: a value that fits
    # in int takes the int overload (32 bits), any other the long overload (64
    # bits). The shift count is masked as C# masks it: low 5 bits for int, low 6
    # for long.
    if -0x80000000 <= number <= 0x7FFFFFFF:
        shifted = (number & 0xFFFFFFFF) >> (bits & 31)
        return ((shifted + 0x80000000) & 0xFFFFFFFF) - 0x80000000
    shifted = (number & 0xFFFFFFFFFFFFFFFF) >> (bits & 63)
    return ((shifted + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000
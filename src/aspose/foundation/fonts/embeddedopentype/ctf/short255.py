from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter

__word_code: int = 253
__one_more_byte_code_2: int = 254
__one_more_byte_code_1: int = 255
__flip_sign_code: int = 250
__lowest_code: int = 250


def read(reader: BigEndianBinaryReader) -> int:
    code = reader.read_byte()
    if code == __word_code:
        value = reader.read_int_16()
    else:
        sign = 1

        if code == __flip_sign_code:
            sign = -1
            code = reader.read_byte()

        if code == __one_more_byte_code_1 or code == __one_more_byte_code_2:
            byte2 = reader.read_byte()
            multiplier = 1 if code == __one_more_byte_code_1 else 2
            # (short) cast of an int: keeps the low 16 bits
            value = ((byte2 + __lowest_code * multiplier + 32768) & 0xFFFF) - 32768
        else:
            value = code

        # value *= sign: the compound assignment narrows to short
        value = ((value * sign + 32768) & 0xFFFF) - 32768

    return value


def write(value: int, writer: BigEndianBinaryWriter) -> None:
    # Note, that if value is less than (-1*LowestCode),
    # then we are forced to write that value using 3 bytes (FlipSignCode, OneMoreByteCode1/2 and coded value itself).
    # So in this case, seems MS Word simply writes WordCode and value 'as is', that is 3 bytes too.
    if (abs(value) > (__lowest_code * 2 + 255)) or (value <= -__lowest_code):
        writer.write_byte(__word_code)
        writer.write_int_16(value)
    else:
        if value < 0:
            writer.write_byte(__flip_sign_code & 0xFF)
            # value *= -1: the compound assignment narrows to short
            value = ((value * -1 + 32768) & 0xFFFF) - 32768

        if value < __lowest_code:
            writer.write_byte(value & 0xFF)
        elif value <= (__lowest_code + 255):
            writer.write_byte(__one_more_byte_code_1)
            writer.write_byte((value - __lowest_code) & 0xFF)
        else:
            writer.write_byte(__one_more_byte_code_2)
            writer.write_byte((value - __lowest_code * 2) & 0xFF)
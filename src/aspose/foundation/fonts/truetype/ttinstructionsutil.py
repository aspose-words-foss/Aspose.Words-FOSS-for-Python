import os
import typing

from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
from aspose.foundation.io.bigendianbinarywriter import BigEndianBinaryWriter
from aspose.foundation.collections.auto.intlist import IntList

__opcode_n_push_b: int = 0x40
__opcode_n_push_w: int = 0x41
__opcode_push_b_0: int = 0xB0
__opcode_push_b_7: int = 0xB7
__opcode_push_w_0: int = 0xB8
__opcode_push_w_7: int = 0xBF


def read_push_data(reader: BigEndianBinaryReader) -> IntList:
    def stream_length(stream: typing.IO[bytes]) -> int:
        # Stream.Length: go to the end, then back to the position it had.
        position = stream.tell()
        stream.seek(0, os.SEEK_END)
        length = stream.tell()
        stream.seek(position)
        return length

    push_values = IntList.create_allocated()
    while reader.base_stream.tell() < stream_length(reader.base_stream):
        # Read instruction OpCode.
        op_code = reader.read_byte()

        # Check OpCode.
        # If OpCode refers to push instruction - collect value format and count.
        # If not a push instruction - push block is ended.
        if op_code == __opcode_n_push_b:
            is_push_word_command = False
            push_values_count = reader.read_byte()
        elif op_code == __opcode_n_push_w:
            is_push_word_command = True
            push_values_count = reader.read_byte()
        elif __opcode_push_b_0 <= op_code <= __opcode_push_b_7:
            is_push_word_command = False
            push_values_count = op_code - __opcode_push_b_0 + 1
        elif __opcode_push_w_0 <= op_code <= __opcode_push_w_7:
            is_push_word_command = True
            push_values_count = op_code - __opcode_push_w_0 + 1
        else:
            # Not a push instruction. Push data ends here.
            reader.base_stream.seek(reader.base_stream.tell() - 1)
            break

        # Read push values.
        for _ in range(push_values_count):
            push_values.add(
                reader.read_int_16() if is_push_word_command else reader.read_byte()
            )

    return push_values


def write_n_push_w_command(writer: BigEndianBinaryWriter, n: int) -> None:
    writer.write_byte(__opcode_n_push_w & 0xFF)
    writer.write_byte(n & 0xFF)


def write_push_data(writer: BigEndianBinaryWriter, pushValues: list[int]) -> None:
    # Note: He is simple writing of all push values as words using NPushW command.
    # Output size can be decreased if we utilize other push commands.
    position = 0
    while position < len(pushValues):
        values_to_write = min(255, len(pushValues) - position)

        write_n_push_w_command(writer, values_to_write)
        for _ in range(values_to_write):
            writer.write_u_int_16(pushValues[position] & 0xFFFF)
            position += 1
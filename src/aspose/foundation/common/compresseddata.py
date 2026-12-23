import typing

from dotnet.encoding import BinaryReader, BinaryWriter, Encoding, MemoryStream

from aspose.foundation.io import streamutil

__compressed_data_signature: str = "{60b5c89b-4108-45a6-8493-673a7dd2ea68}"


def create(compressedData: list[int], length: int, isCompressed: bool) -> list[int]:
    zip_entry_header_len = 13

    header_size = len(__compressed_data_signature) + zip_entry_header_len

    with MemoryStream(header_size + len(compressedData)) as stream:
        with BinaryWriter(stream) as writer:
            writer.write_bytes(Encoding.ASCII.get_bytes(__compressed_data_signature))
            writer.write_int_64(length)
            writer.write_boolean(isCompressed)
            writer.write_int_32(len(compressedData))
            writer.write_bytes(compressedData)

            return stream.to_array()


def get_data(bytes: list[int]) -> list[int]:
    if bytes is None:
        return None

    with MemoryStream(bytes) as stream:
        if not is_compressed_data(stream):
            return bytes

    from aspose.foundation.common.zipreaderpal import ZipReaderPal

    with MemoryStream(bytes, len(__compressed_data_signature),
                      len(bytes) - len(__compressed_data_signature)) as stream:
        with ZipReaderPal.load_compressed_entry_to_memory(stream) as zip_stream:
            return zip_stream.to_array()


def get_stream(stream: typing.IO[bytes]) -> typing.IO[bytes]:
    if not is_compressed_data(stream):
        return stream

    # Otherwise create ZipStream to extract data runtime.
    saved_pos = stream.tell()

    stream.seek(stream.tell() + len(__compressed_data_signature))

    from aspose.foundation.common.zipreaderpal import ZipReaderPal

    zip_stream = ZipReaderPal.load_compressed_entry_to_memory(stream)

    stream.seek(saved_pos)

    return zip_stream


def is_compressed_data(stream: typing.IO[bytes]) -> bool:
    reader = BinaryReader(stream)

    if not streamutil.has_enough_bytes_to_read(reader, len(__compressed_data_signature)):
        return False

    saved_pos = stream.tell()
    header = Encoding.ASCII.get_string(reader.read_bytes(len(__compressed_data_signature)))
    stream.seek(saved_pos)

    return header == __compressed_data_signature
from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import StringBuilder
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class Ole10Header:
    def __init__(self, reader: BinaryReader) -> None:
        self.TotalLength: int = 0
        self.Header1: int = 0
        self.DisplayName: str = None
        self.FileName1: str = None
        self.Header2: int = 0
        self.FileName2: str = None
        self.ContentLength: int = 0

        self.TotalLength = reader.read_int_32()
        self.Header1 = reader.read_u_int_16()
        if self.Header1 == 0x0002:
            self.DisplayName = self.read_asciiz_string(reader)

            self.FileName1 = self.read_asciiz_string(reader)

            # There should be 2bytes of 0. Skip it.
            reader.read_u_int_16()

            # Read second header, should be 03 00 or 01 00 (have no idea what does this header mean).
            self.Header2 = reader.read_u_int_16()

            if self.Header2 == 0x0001:
                # WORDSNET-10087 Ole10NativeStream ends with filename2 if header2 is 0x0001, so there is no content.
                # read 2 more bytes, which should be 01 00
                reader.read_u_int_16()

                # Read file name 2.
                # I think it is ok to read it as a null-terminated string, instead of using the preceding length.
                self.FileName2 = self.read_asciiz_string(reader)
                reader.read_u_int_16()
            elif self.Header2 == 0x0003:
                # Read length of the filename that goes next.
                reader.read_int_32()

                # Read file name 2.
                # I think it is ok to read it as a null-terminated string, instead of using the preceding length.
                self.FileName2 = self.read_asciiz_string(reader)

                # Read file length.
                self.ContentLength = reader.read_int_32()
            else:
                # If we read unknown header, stop reading and write nothing into the output stream.
                pass

    @staticmethod
    def read_asciiz_string(reader: BinaryReader) -> str:
        sb = StringBuilder()

        while True:
            ch = reader.read_char()

            if ch == '\0':
                break
            else:
                sb.append(ch)

        return sb.to_string()
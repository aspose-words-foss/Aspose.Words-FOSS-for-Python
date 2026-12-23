from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader


class JpegReader:
    MarkerSoi: int = 0xFFD8
    MarkerEoi: int = 0xFFD9
    MarkerExif: int = 0xFFE1
    NoMarker: int = 0

    def __init__(self, reader: BigEndianBinaryReader) -> None:
        self.__reader: BigEndianBinaryReader = reader
        self.__current_marker: int = 0

    @property
    def current_marker(self) -> int:
        return self.__current_marker

    @current_marker.setter
    def current_marker(self, value: int) -> None:
        self.__current_marker = value

    def go_to_next_marker(self) -> bool:
        # All JPEG markers are 2 bytes length. The leading byte is always 0xFF, and the trailing byte is not equal
        # to 0x00 or 0xFF. Areas before markers may be filled with 0xFF bytes.

        # WORDSNET-6573 Normally, at the moment the reader is positioned right before the next marker.
        # But if JPEG file is broken and contains invalid segment sizes, we can find ourselves anywhere in the middle
        # of a segment. In this case, we search for the nearest following marker to recover image processing.

        leading_byte = 0
        trailing_byte = 0
        marker_found = False

        while not marker_found:
            # Find the next possible leading byte.
            while leading_byte != 0xFF:
                if self.is_end_of_stream:
                    break

                leading_byte = self.__reader.read_byte()

            if self.is_end_of_stream:
                break

            # A possible leading byte found. Read and check the trailing byte.
            trailing_byte = self.__reader.read_byte()
            if trailing_byte == 0 or trailing_byte == 0xFF:
                # The trailing byte is invalid, and the 2-byte sequence is not a marker. Let's advance one byte
                # and continue searching.
                leading_byte = trailing_byte
                trailing_byte = 0
            else:
                # The trailing byte is valid. We found a marker.
                marker_found = True

        marker = (0xFF00 | (trailing_byte & 0xFF)) if marker_found else JpegReader.NoMarker
        self.current_marker = marker & 0xFFFF
        return not self.is_end_of_stream

    @property
    def is_end_of_stream(self) -> bool:
        return self.__reader.is_end_of_stream

    @property
    def is_eoi_marker(self) -> bool:
        return self.current_marker == JpegReader.MarkerEoi

    @property
    def marker_found(self) -> bool:
        return self.current_marker != JpegReader.NoMarker
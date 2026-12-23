from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader


class SiteClassInfo:
    def __init__(self, reader: BinaryReader) -> None:
        version = reader.read_u_int_16()

        cb_class_table = reader.read_u_int_16()

        # Ignore data in this class for a while.
        stream = reader.base_stream
        stream.seek(stream.tell() + cb_class_table)
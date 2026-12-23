from __future__ import annotations
import uuid

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import MemoryStream
    from aspose.words_foss.rw.ole.moniker.monikerbase import MonikerBase
else:
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    MonikerBase = _lazy_import(globals(), 'MonikerBase', 'aspose.words_foss.rw.ole.moniker.monikerbase', 'MonikerBase')


def read(reader: BinaryReader, length: int) -> MonikerBase:
    if length == 0:
        return None

    start_pos = ((reader.base_stream.tell() + 2**31) & 0xFFFFFFFF) - 2**31

    cls_id = str(uuid.UUID(bytes_le=bytes(reader.read_bytes(16))))
    moniker = MonikerBase.create(cls_id)
    moniker.read(reader)

    # Adjust length because it occurred that moniker can have some extra undocumented data, FileMoniker for example.
    reader.base_stream.seek(start_pos + length - 4)

    return moniker


def write(writer: BinaryWriter, moniker: MonikerBase) -> None:
    temp_stream = MemoryStream()
    temp_writer = BinaryWriter(temp_stream)

    moniker.write(temp_writer)

    moniker_length = ((temp_stream.length + 2**31) & 0xFFFFFFFF) - 2**31

    # MonikerSize
    writer.write_int_32(moniker_length + 16 + 4)  # 16: ClsId, 4: monikerLength size
    moniker_bytes = temp_stream.to_array()
    writer.write_bytes(list(uuid.UUID(moniker.cls_id).bytes_le))
    writer.write_bytes(moniker_bytes, 0, len(moniker_bytes))
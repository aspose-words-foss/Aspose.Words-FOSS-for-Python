from __future__ import annotations

import uuid
from typing import overload

from aspose.words_foss.model.drawing.ole.olecontrol import OleControl
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from aspose.words_foss.model.drawing.ole.core.htmlolecontroltype import HtmlOleControlType
    from aspose.words_foss.rw.ole.ole2.objinfostream import ObjInfoStream
    from aspose.words_foss.rw.ole.ole2.ocxdatastream import OcxDataStream
    from aspose.words_foss.rw.ole.ole2.odtpersist1 import OdtPersist1
    from aspose.words_foss.rw.ole.ole2.ole2streambase import Ole2StreamBase
else:
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    HtmlOleControlType = _lazy_import(globals(), 'HtmlOleControlType', 'aspose.words_foss.model.drawing.ole.core.htmlolecontroltype', 'HtmlOleControlType')
    ObjInfoStream = _lazy_import(globals(), 'ObjInfoStream', 'aspose.words_foss.rw.ole.ole2.objinfostream', 'ObjInfoStream')
    OcxDataStream = _lazy_import(globals(), 'OcxDataStream', 'aspose.words_foss.rw.ole.ole2.ocxdatastream', 'OcxDataStream')
    OdtPersist1 = _lazy_import(globals(), 'OdtPersist1', 'aspose.words_foss.rw.ole.ole2.odtpersist1', 'OdtPersist1')
    Ole2StreamBase = _lazy_import(globals(), 'Ole2StreamBase', 'aspose.words_foss.rw.ole.ole2.ole2streambase', 'Ole2StreamBase')


class HtmlOleControl(OleControl):
    @overload
    def __init__(self, name: str, type: HtmlOleControlType, html: str, /) -> None: ...
    @overload
    def __init__(self, name: str, /) -> None: ...
    def __init__(self, name: str, type: HtmlOleControlType = ..., html: str = ..., /) -> None:
        super().__init__(name)
        if type is ...:
            self.__type = HtmlOleControlType(0)
        else:
            self.__type = type
        if html is ...:
            self.__html = None
        else:
            self.__html = html

    @staticmethod
    def clsid_to_type(clsid: str) -> HtmlOleControlType:
        if clsid == OleControl._html_select_clsid:
            return HtmlOleControlType.Select
        if clsid == OleControl.HtmlOptionClsid:
            return HtmlOleControlType.Option
        if clsid == OleControl._html_submit_button_clsid:
            return HtmlOleControlType.SubmitButton
        if clsid == OleControl._html_hidden_clsid:
            return HtmlOleControlType.Hidden
        if clsid == OleControl._html_text_clsid:
            return HtmlOleControlType.Text
        return HtmlOleControlType.Unknown

    @property
    def clsid_virtual(self) -> str:
        current = self.type_
        if current == HtmlOleControlType.Select:
            return OleControl._html_select_clsid
        if current == HtmlOleControlType.Option:
            return OleControl.HtmlOptionClsid
        if current == HtmlOleControlType.SubmitButton:
            return OleControl._html_submit_button_clsid
        if current == HtmlOleControlType.Hidden:
            return OleControl._html_hidden_clsid
        if current == HtmlOleControlType.Text:
            return OleControl._html_text_clsid
        return str(uuid.UUID(int=0))

    @property
    def html(self) -> str:
        return self.__html

    @html.setter
    def html(self, value: str) -> None:
        self.__html = value

    @overload
    def read(self, storage: MemoryStorage, /) -> None: ...
    @overload
    def read(self, reader: BinaryReader, /) -> None: ...
    def read(self, storage: MemoryStorage | BinaryReader, /) -> None:
        if isinstance(storage, BinaryReader):
            OleControl.read(self, storage)
            return
        data_stream = storage.fetch_stream(Ole2StreamBase.OcxDataStreamName)
        reader = BinaryReader(data_stream)
        clsid = uuid.UUID(bytes_le=bytes(reader.read_bytes(16)))
        self.__type = HtmlOleControl.clsid_to_type(str(clsid))
        html_length = streams.length(reader.base_stream) - reader.base_stream.tell()
        html_bytes = reader.read_bytes(((html_length + 2**31) & 0xFFFFFFFF) - 2**31)
        self.__html = Encoding.unicode.get_string(html_bytes)

    @property
    def type_(self) -> HtmlOleControlType:
        return self.__type

    @type_.setter
    def type_(self, value: HtmlOleControlType) -> None:
        self.__type = value

    @overload
    def write(self, writer: BinaryWriter, /) -> int: ...
    @overload
    def write(self, storage: MemoryStorage, /) -> None: ...
    def write(self, writer: BinaryWriter | MemoryStorage, /) -> int | None:
        if not isinstance(writer, BinaryWriter):
            storage = writer
            stream = MemoryStream()
            self.write(BinaryWriter(stream))
            ocx_data = OcxDataStream()
            ocx_data.data = stream.to_array()
            ocx_data.write(storage)
            # As we write HtmlOleControl to the OcxData stream, we must update ObjInfo stream flags accordingly.
            # See OdtPersist1 for details.
            obj_info_stream = ObjInfoStream.read(storage)
            obj_info_stream.flags_1 |= OdtPersist1.Stream
            obj_info_stream.write(storage)
            return None
        original_position = writer.base_stream.tell()
        clsid = uuid.UUID(self.clsid_virtual)
        writer.write_bytes(list(clsid.bytes_le))
        writer.write_bytes(Encoding.unicode.get_bytes(self.html))
        written_size = writer.base_stream.tell() - original_position
        return written_size & 0xFFFFFFFF
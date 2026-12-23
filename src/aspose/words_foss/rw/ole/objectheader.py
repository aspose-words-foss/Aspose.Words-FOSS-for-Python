from __future__ import annotations


from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from aspose.words_foss.model.drawing.ole.core.oleobjecttype import OleObjectType
    from aspose.words_foss.rw.ole import oleutil
else:
    OleObjectType = _lazy_import(globals(), 'OleObjectType', 'aspose.words_foss.model.drawing.ole.core.oleobjecttype', 'OleObjectType')
    oleutil = _lazy_import(globals(), 'oleutil', 'aspose.words_foss.rw.ole', 'oleutil')


class ObjectHeader:
    def __init__(self, oleObjectType: OleObjectType, className: str, topicName: str, itemName: str) -> None:
        self.__ole_object_type: OleObjectType = oleObjectType
        self.__class_name: str = className
        self.__topic_name: str = topicName
        self.__item_name: str = itemName

    @property
    def class_name(self) -> str:
        return self.__class_name

    @property
    def item_name(self) -> str:
        return self.__item_name

    @property
    def ole_object_type(self) -> OleObjectType:
        return self.__ole_object_type

    @staticmethod
    def read(reader: BinaryReader) -> ObjectHeader:
        # Ignore oleVersion.
        reader.read_int_32()
        form_id = reader.read_int_32()

        if form_id == 0x01:
            ole_object_type = OleObjectType.Linked
        elif form_id == 0x02 or form_id == 0x03:
            ole_object_type = OleObjectType.Embedded
        else:
            return None

        class_name = oleutil.read_length_prefixed_ansi_string(reader)
        topic_name = ""
        item_name = ""

        if ole_object_type == OleObjectType.Linked:
            topic_name = oleutil.read_length_prefixed_ansi_string(reader)
            item_name = oleutil.read_length_prefixed_ansi_string(reader)
        else:
            # If the ObjectHeader structure is contained by an EmbeddedObject structure, the TopicName and ItemName fields SHOULD
            # contain an empty string and MUST be ignored on processing.
            reader.read_int_32()
            reader.read_int_32()

        return ObjectHeader(ole_object_type, class_name, topic_name, item_name)

    @property
    def topic_name(self) -> str:
        return self.__topic_name

    def write(self, writer: BinaryWriter) -> None:
        writer.write_int_32(oleutil.OleVersion)
        writer.write_int_32(0x01 if self.__ole_object_type == OleObjectType.Linked else 0x02)

        oleutil.write_length_prefixed_ansi_string_core(writer, self.__class_name)
        oleutil.write_length_prefixed_ansi_string(writer, self.__topic_name)
        oleutil.write_length_prefixed_ansi_string(writer, self.__item_name)
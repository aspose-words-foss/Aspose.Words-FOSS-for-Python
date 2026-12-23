from __future__ import annotations
from aspose.words_foss.model.nrx import subdoctype
from aspose.foundation.base import debug, enumutilpal
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from aspose.words_foss.model.nrx.subdoctype import SubDocType
else:
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')


class Hlinks:
    __sub_doc_type_count: int = enumutilpal.get_effective_array_length(
        type(subdoctype.SubDocType.Comment), 7
    )

    def __init__(self, data: list[int]) -> None:
        self.__map_by_sub_doc_type: list[object] = [None] * Hlinks.__sub_doc_type_count
        reader = BinaryReader(MemoryStream(data))

        # Item count.
        item_count = reader.read_int_32()
        c_elements = item_count // 6 if item_count >= 0 else -((-item_count) // 6)

        # This array can have elements for few SubDocument. Elements must be sorted by dwAppValue descending.
        # Break in this order means that next SubDocument should be selected.
        last_dw_app = 2147483647  # int.MaxValue
        sub_doc_type_index = 0

        for _ in range(c_elements):
            # Skip unused dwHash.
            Hlinks.read_vt_i_4(reader)
            dw_app = Hlinks.read_vt_i_4(reader)
            dw_office_art = Hlinks.read_vt_i_4(reader)
            # Skip unused dwInfo.
            Hlinks.read_vt_i_4(reader)

            hlink1 = Hlinks.read_vt_string(reader)
            # Skip unused hlink2.
            Hlinks.read_vt_string(reader)

            # There are can be several type of links: links to field, links to OfficeArt shape, links to picture etc.
            # Current implementation deals with links to field only.
            if dw_office_art == 0:  # dwInfo == 5
                # Order is broken, select next SubDocument.
                if dw_app >= last_dw_app:
                    sub_doc_type_index += 1

                cur_dictionary = self.__map_by_sub_doc_type[sub_doc_type_index]
                if cur_dictionary is None:
                    cur_dictionary = IntToObjDictionary()
                    self.__map_by_sub_doc_type[sub_doc_type_index] = cur_dictionary

                cur_dictionary.add(dw_app, hlink1)

                last_dw_app = dw_app
            else:
                # Linked with something else. Ignore now.
                pass

    def get_link(self, subDocType: SubDocType, index: int) -> str:
        position = int(subDocType)
        if not 0 <= position < len(self.__map_by_sub_doc_type):
            raise IndexError("list index out of range")

        cur_dictionary = self.__map_by_sub_doc_type[position]
        if cur_dictionary is not None:
            return cur_dictionary[index]

        return None

    @staticmethod
    def read_vt_i_4(reader: BinaryReader) -> int:
        vt_type = reader.read_int_16()

        padding = reader.read_int_16()

        value = reader.read_int_32()
        return value

    @staticmethod
    def read_vt_string(reader: BinaryReader) -> str:
        vt_type = reader.read_int_16()

        padding = reader.read_int_16()

        cch = reader.read_int_32()

        data = reader.read_bytes(cch * 2)

        # padding.
        if cch % 2 != 0:
            stream = reader.base_stream
            stream.seek(stream.tell() + 2)

        value = Encoding.unicode.get_string(data, 0, len(data) - 2)
        return value
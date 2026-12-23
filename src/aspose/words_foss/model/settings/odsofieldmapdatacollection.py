from __future__ import annotations
from typing import Iterator

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.settings import mailmergeenum
    from aspose.words_foss.model.settings.odsofieldmapdata import OdsoFieldMapData
    from aspose.words_foss.model.settings.odsofieldmappingtype import OdsoFieldMappingType
    from aspose.words_foss.model.settings.predefinedmergefieldname import PredefinedMergeFieldName
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    mailmergeenum = _lazy_import(globals(), 'mailmergeenum', 'aspose.words_foss.model.settings', 'mailmergeenum')
    OdsoFieldMapData = _lazy_import(globals(), 'OdsoFieldMapData', 'aspose.words_foss.model.settings.odsofieldmapdata', 'OdsoFieldMapData')
    OdsoFieldMappingType = _lazy_import(globals(), 'OdsoFieldMappingType', 'aspose.words_foss.model.settings.odsofieldmappingtype', 'OdsoFieldMappingType')
    PredefinedMergeFieldName = _lazy_import(globals(), 'PredefinedMergeFieldName', 'aspose.words_foss.model.settings.predefinedmergefieldname', 'PredefinedMergeFieldName')


class OdsoFieldMapDataCollection:
    ValidMapLength: int = 30

    def __init__(self) -> None:
        self.__items: list[OdsoFieldMapData] = []

    def add(self, value: OdsoFieldMapData) -> int:
        argumentutil.check_not_null(value, "value")
        self.__items.append(value)
        return len(self.__items) - 1

    def clear(self) -> None:
        self.__items.clear()

    @property
    def count(self) -> int:
        return len(self.__items)

    def get_enumerator(self) -> Iterator[OdsoFieldMapData]:
        return iter(self.__items)

    def __iter__(self) -> Iterator[OdsoFieldMapData]:
        return iter(self.get_enumerator())

    def make_valid(self) -> None:
        if self.count == 0:
            return

        # We will temporarily place all data into this array.
        valid_map = [None] * self.ValidMapLength

        for field_map_data in self:
            # Take every item from the original collection and attempt to find its prescribed position from its name and place in the temp array.
            if field_map_data.type_ != OdsoFieldMappingType.Null:
                predefined = mailmergeenum.string_to_predefined_merge_field_name(field_map_data.mapped_name)
                if predefined != PredefinedMergeFieldName.Invalid:
                    index = int(predefined)
                    if not 0 <= index < len(valid_map):
                        raise IndexError("Index was outside the bounds of the array.")
                    valid_map[index] = field_map_data

        # Remaining null elements in the temp array should be filled with empty mappings.
        for i in range(len(valid_map)):
            if valid_map[i] is None:
                valid_map[i] = OdsoFieldMapData()

        # Now copy the valid temp array into this collection.
        self.clear()
        for field_map_data in valid_map:
            self.add(field_map_data)

    def remove_at(self, index: int) -> None:
        if not 0 <= index < len(self.__items):
            raise IndexError("Index was out of range. Must be non-negative and less than the size of the collection.")
        del self.__items[index]

    def __getitem__(self, index: int) -> OdsoFieldMapData:
        if not 0 <= index < len(self.__items):
            raise IndexError("Index was out of range. Must be non-negative and less than the size of the collection.")
        return self.__items[index]

    def __setitem__(self, index: int, value: OdsoFieldMapData) -> None:
        argumentutil.check_not_null(value, "value")
        if not 0 <= index < len(self.__items):
            raise IndexError("Index was out of range. Must be non-negative and less than the size of the collection.")
        self.__items[index] = value
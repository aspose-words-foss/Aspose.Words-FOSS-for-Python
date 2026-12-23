from __future__ import annotations
import copy
import datetime

from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
from aspose.words_foss.model.revisions.revisionbase import RevisionBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
else:
    ListLevel = _lazy_import(globals(), 'ListLevel', 'aspose.words_foss.model.lists.listlevel', 'ListLevel')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')


def _wrap_int32(value: int) -> int:
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def _bool_hash(value: bool) -> int:
    return 1231 if value else 1237


class ParagraphNumberRevision(RevisionBase, IComplexAttr):
    def __init__(self) -> None:
        super().__init__("", datetime.datetime.min)
        self.__is_insertion = False
        self.__was_numbered = False
        self.__number_styles = [NumberStyle(0)] * ListLevel.MaxLevels
        self.__number_values = [0] * ListLevel.MaxLevels
        self.__number_locations = [0] * ListLevel.MaxLevels
        self.__number_format = ""

    def deep_clone_complex_attr(self) -> IComplexAttr:
        # RK This is supposed to create a deep clone, but I don't see a point of cloning number locations, styles and values
        # because we never change those in the model. If we start changing them, then we need to clone them here.
        return copy.copy(self)

    def get_hash_code(self) -> int:
        hash_code = _bool_hash(self.__is_insertion)
        hash_code = _wrap_int32((hash_code * 397) ^ _bool_hash(self.__was_numbered))
        for value in self.__number_locations:
            hash_code = _wrap_int32((hash_code * 397) ^ int(value))
        for value in self.__number_styles:
            hash_code = _wrap_int32((hash_code * 397) ^ int(value))
        for value in self.__number_values:
            hash_code = _wrap_int32((hash_code * 397) ^ int(value))
        if self.__number_format is not None:
            hash_code = _wrap_int32((hash_code * 397) ^ hash(self.__number_format))
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def is_active(self) -> bool:
        return self.is_insertion or self.is_numbering

    @property
    def is_inherited_complex_attr(self) -> bool:
        return False

    @property
    def is_insertion(self) -> bool:
        return self.__is_insertion

    @is_insertion.setter
    def is_insertion(self, value: bool) -> None:
        self.__is_insertion = value

    @property
    def is_numbering(self) -> bool:
        if self.__was_numbered:
            # RK Theoretically, a number revision is a "numbering change" if WasNumbered is true.
            # However, in some documents (especially loaded from DOC) it seems we need to check
            # if other properties were changed too. Therefore this code is somewhat a hack
            # that checks for "changes" by comparing with default (bullet formatting).
            for number_style in self.__number_styles:
                if number_style != NumberStyle.Bullet:
                    return True
        return False

    @property
    def number_format(self) -> str:
        return self.__number_format

    @number_format.setter
    def number_format(self, value: str) -> None:
        self.__number_format = value

    @property
    def number_locations(self) -> list[int]:
        return self.__number_locations

    @property
    def number_styles(self) -> list[NumberStyle]:
        return self.__number_styles

    @property
    def number_values(self) -> list[int]:
        return self.__number_values

    @property
    def was_numbered(self) -> bool:
        return self.__was_numbered

    @was_numbered.setter
    def was_numbered(self, value: bool) -> None:
        self.__was_numbered = value
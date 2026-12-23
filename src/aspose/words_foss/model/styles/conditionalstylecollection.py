from __future__ import annotations
from typing import Iterator

from aspose.foundation.base import enumutilpal
from aspose.words_foss.model.styles.conditionalstyletype import ConditionalStyleType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.model.styles.tablestyleoverridetype import TableStyleOverrideType
else:
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    TableStyleOverrideType = _lazy_import(globals(), 'TableStyleOverrideType', 'aspose.words_foss.model.styles.tablestyleoverridetype', 'TableStyleOverrideType')


class ConditionalStyleCollection:
    __count: int = enumutilpal.get_effective_array_length(type(ConditionalStyleType.OddRowBanding), 12)

    def __init__(self, parentStyle: "TableStyle") -> None:
        self.__parent_style: "TableStyle" = parentStyle
        self.__items: IntToObjDictionary["ConditionalStyle"] = IntToObjDictionary()

    def add(self, conditionalStyle: "ConditionalStyle") -> None:
        self.__items.add(int(conditionalStyle.override_type), conditionalStyle)
        conditionalStyle.set_parent_style(self.__parent_style)

    @property
    def bottom_left_cell(self) -> "ConditionalStyle":
        return self[ConditionalStyleType.BottomLeftCell]

    @property
    def bottom_right_cell(self) -> "ConditionalStyle":
        return self[ConditionalStyleType.BottomRightCell]

    def clear(self) -> None:
        self.__items.clear()

    def clear_formatting(self) -> None:
        # Let's clear only formatting included in public API, i.e. not clear formatting of whole table and for
        # TableStyleOverrideType.None value that means whole table too.

        none_style = self.__items[int(TableStyleOverrideType.None_)]
        table_style = self.__items[int(TableStyleOverrideType.WholeTable)]

        self.__items.clear()

        if none_style is not None:
            self.__items.add(int(TableStyleOverrideType.None_), none_style)
        if table_style is not None:
            self.__items.add(int(TableStyleOverrideType.WholeTable), table_style)

    @staticmethod
    def conditional_style_type_to_override_type(value: ConditionalStyleType) -> TableStyleOverrideType:
        if value == ConditionalStyleType.FirstRow:
            return TableStyleOverrideType.FirstRow
        if value == ConditionalStyleType.FirstColumn:
            return TableStyleOverrideType.FirstColumn
        if value == ConditionalStyleType.LastRow:
            return TableStyleOverrideType.LastRow
        if value == ConditionalStyleType.LastColumn:
            return TableStyleOverrideType.LastColumn
        if value == ConditionalStyleType.OddRowBanding:
            return TableStyleOverrideType.OddRowBanding
        if value == ConditionalStyleType.OddColumnBanding:
            return TableStyleOverrideType.OddColumnBanding
        if value == ConditionalStyleType.EvenRowBanding:
            return TableStyleOverrideType.EvenRowBanding
        if value == ConditionalStyleType.EvenColumnBanding:
            return TableStyleOverrideType.EvenColumnBanding
        if value == ConditionalStyleType.TopLeftCell:
            return TableStyleOverrideType.TopLeftCell
        if value == ConditionalStyleType.TopRightCell:
            return TableStyleOverrideType.TopRightCell
        if value == ConditionalStyleType.BottomLeftCell:
            return TableStyleOverrideType.BottomLeftCell
        if value == ConditionalStyleType.BottomRightCell:
            return TableStyleOverrideType.BottomRightCell
        return TableStyleOverrideType.None_

    def contains_conditional_style(self, type: ConditionalStyleType) -> bool:
        return self.contains_table_style_override(self.conditional_style_type_to_override_type(type))

    def contains_table_style_override(self, type: TableStyleOverrideType) -> bool:
        return self.__items.contains_key(int(type))

    @property
    def count(self) -> int:
        return self.__count

    @property
    def defined_styles(self) -> list["ConditionalStyle"]:
        return list(self.__items.values)

    @property
    def even_column_banding(self) -> "ConditionalStyle":
        return self[ConditionalStyleType.EvenColumnBanding]

    @property
    def even_row_banding(self) -> "ConditionalStyle":
        return self[ConditionalStyleType.EvenRowBanding]

    @property
    def first_column(self) -> "ConditionalStyle":
        return self[ConditionalStyleType.FirstColumn]

    @property
    def first_row(self) -> "ConditionalStyle":
        return self[ConditionalStyleType.FirstRow]

    def get_enumerator(self) -> Iterator["ConditionalStyle"]:
        return ConditionalStyleCollection.ConditionalStylesEnumerator(self)

    def __iter__(self) -> Iterator["ConditionalStyle"]:
        return iter(self.get_enumerator())

    @property
    def last_column(self) -> "ConditionalStyle":
        return self[ConditionalStyleType.LastColumn]

    @property
    def last_row(self) -> "ConditionalStyle":
        return self[ConditionalStyleType.LastRow]

    @property
    def odd_column_banding(self) -> "ConditionalStyle":
        return self[ConditionalStyleType.OddColumnBanding]

    @property
    def odd_row_banding(self) -> "ConditionalStyle":
        return self[ConditionalStyleType.OddRowBanding]

    @property
    def top_left_cell(self) -> "ConditionalStyle":
        return self[ConditionalStyleType.TopLeftCell]

    @property
    def top_right_cell(self) -> "ConditionalStyle":
        return self[ConditionalStyleType.TopRightCell]

    def __getitem__(self, conditionalStyleType: ConditionalStyleType | TableStyleOverrideType | int) -> "ConditionalStyle":
        if isinstance(conditionalStyleType, ConditionalStyleType):
            overrideType = self.conditional_style_type_to_override_type(conditionalStyleType)
            return self[overrideType]
        if isinstance(conditionalStyleType, TableStyleOverrideType):
            from aspose.words_foss.model.styles.conditionalstyle import ConditionalStyle

            key = int(conditionalStyleType)
            if not self.__items.contains_key(key):
                result = ConditionalStyle(conditionalStyleType, self.__parent_style)
                self.__items.add(key, result)
            else:
                result = self.__items[key]
            return result
        types = list(ConditionalStyleType)
        index = int(conditionalStyleType)
        if not (0 <= index < len(types)):
            from dotnet.exceptions import IndexOutOfRangeException

            raise IndexOutOfRangeException()
        return self[types[index]]

    class ConditionalStylesEnumerator:
        def __init__(self, collection: "ConditionalStyleCollection") -> None:
            self.__collection: "ConditionalStyleCollection" = collection
            self.__index: int = -1
            self.reset()

        @property
        def current(self) -> "ConditionalStyle | object":
            return self.__collection[self.__index]

        def dispose(self) -> None:
            # Nothing to dispose.
            pass

        def move_next(self) -> bool:
            if self.__index >= (self.__collection.count - 1):
                return False

            self.__index += 1
            return True

        def reset(self) -> None:
            self.__index = -1

        def __iter__(self):
            return self

        def __next__(self):
            if self.move_next():
                return self.current
            raise StopIteration

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()


from inspect import getattr_static as _static

ConditionalStyleCollection.__init__ = _api.keywords(_static(ConditionalStyleCollection, '__init__'), False, [['parentStyle']])
ConditionalStyleCollection.__getitem__ = _api.keywords(_static(ConditionalStyleCollection, '__getitem__'), False, [['conditionalStyleType']])

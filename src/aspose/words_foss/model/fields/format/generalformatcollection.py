from __future__ import annotations

from typing import Iterator

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base.enumeratorwrapperpalgeneric import EnumeratorWrapperPalGeneric
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.words_foss.model.fields.fieldcode.fieldcode import FieldCode
    from aspose.words_foss.model.fields.format.fieldformat import FieldFormat
    from aspose.words_foss.model.fields.fieldcode.fieldswitch import FieldSwitch
    from aspose.words_foss.model.fields.format.generalformat import GeneralFormat
    from aspose.words_foss.model.fields.format import generalformatutil
else:
    EnumeratorWrapperPalGeneric = _lazy_import(globals(), 'EnumeratorWrapperPalGeneric', 'aspose.foundation.base.enumeratorwrapperpalgeneric', 'EnumeratorWrapperPalGeneric')
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    FieldFormat = _lazy_import(globals(), 'FieldFormat', 'aspose.words_foss.model.fields.format.fieldformat', 'FieldFormat')
    GeneralFormat = _lazy_import(globals(), 'GeneralFormat', 'aspose.words_foss.model.fields.format.generalformat', 'GeneralFormat')
    generalformatutil = _lazy_import(globals(), 'generalformatutil', 'aspose.words_foss.model.fields.format', 'generalformatutil')


class GeneralFormatCollection:
    def __init__(self, fieldCode: FieldCode) -> None:
        self.__field_code: FieldCode = fieldCode

    def add(self, item: GeneralFormat) -> None:
        self.__field_code.set_switch(
            FieldFormat.GeneralFormatSwitch,
            generalformatutil.general_format_to_string(item),
            self.count,
        )

    def add_or_remove(self, format: GeneralFormat, isAdd: bool) -> None:
        if self.has_format(format) == isAdd:
            return

        if isAdd:
            self.add(format)
        else:
            self.remove(format)

    @property
    def count(self) -> int:
        count = 0

        for format in self:
            count += 1

        return count

    def get_enumerator(self) -> Iterator[GeneralFormat]:
        return GeneralFormatCollection.GeneralFormatEnumerator(
            iter(self.__field_code.switches)
        )

    def __iter__(self) -> Iterator[GeneralFormat]:
        return iter(self.get_enumerator())

    def get_numeric_format(self) -> GeneralFormat:
        for format in self:
            if generalformatutil.is_numeric_format(format):
                return format

        return GeneralFormat.None_

    def get_numeric_format_string(self) -> str:
        return generalformatutil.general_format_to_string(self.get_numeric_format())

    def has_format(self, format: GeneralFormat) -> bool:
        for i in range(self.count):
            if self[i] == format:
                return True

        return False

    @staticmethod
    def is_valid_switch(fieldSwitch: FieldSwitch) -> bool:
        return fieldSwitch.has_name(FieldFormat.GeneralFormatSwitch) and fieldSwitch.has_argument

    def remove(self, item: GeneralFormat) -> None:
        indices = IntList()

        for i in range(self.count):
            if self[i] == item:
                indices.add(i)

        for i in range(indices.count - 1, -1, -1):
            self.remove_at(indices[i])

    def remove_at(self, index: int) -> None:
        self.__field_code.set_switch(FieldFormat.GeneralFormatSwitch, None, index)

    def __getitem__(self, index: int) -> GeneralFormat:
        switch_index = 0

        for field_switch in self.__field_code.switches:
            if GeneralFormatCollection.is_valid_switch(field_switch):
                if switch_index == index:
                    return generalformatutil.string_to_general_format(
                        field_switch.argument.get_normalized_text()
                    )

                switch_index += 1

        return GeneralFormat.None_

    class GeneralFormatEnumerator:
        def __init__(self, switchEnumerator: Iterator[FieldSwitch]) -> None:
            self.__switch_enumerator: EnumeratorWrapperPalGeneric[FieldSwitch] = EnumeratorWrapperPalGeneric(
                switchEnumerator
            )

        @property
        def current(self) -> GeneralFormat | object:
            field_switch = self.__switch_enumerator.current
            return generalformatutil.string_to_general_format(
                field_switch.argument.get_normalized_text()
            )

        def dispose(self) -> None:
            # Nothing to dispose.
            pass

        def move_next(self) -> bool:
            while self.__switch_enumerator.move_next():
                current_switch = self.__switch_enumerator.current
                if GeneralFormatCollection.is_valid_switch(current_switch):
                    return True

            return False

        def reset(self) -> None:
            self.__switch_enumerator.reset()

        def __iter__(self) -> Iterator[GeneralFormat]:
            return self

        def __next__(self) -> GeneralFormat:
            if self.move_next():
                return self.current
            raise StopIteration

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()


from inspect import getattr_static as _static

GeneralFormatCollection.__init__ = _api.keywords(_static(GeneralFormatCollection, '__init__'), False, [['fieldCode']])

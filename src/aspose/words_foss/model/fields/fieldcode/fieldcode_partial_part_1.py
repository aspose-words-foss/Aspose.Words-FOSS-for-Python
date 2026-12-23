from __future__ import annotations

import math
from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from dotnet.exceptions import InvalidOperationException
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')

if TYPE_CHECKING:
    from aspose.foundation.common.nullableint32 import NullableInt32
    from aspose.words_foss.model.fields.fieldcode.fieldargument import FieldArgument
    from aspose.words_foss.model.fields.fieldcode.fieldswitch import FieldSwitch
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.fields.fieldcode.strings.richstring import RichString


class FieldCode_partial_part_1:
    @property
    def bidi(self) -> bool:
        return self._FieldCode__bidi

    @bidi.setter
    def bidi(self, value: bool) -> None:
        if self._FieldCode__language_node is None:
            return
        self._FieldCode__bidi = value
        self._FieldCode__language_node.font.bidi = value

    @property
    def elements(self) -> list[object]:
        return self._FieldCode__elements

    def ensure_trailing_space_if_needed(self) -> None:
        from aspose.words_foss.model.fields.fieldcode import fieldcodeupdater
        from aspose.words_foss.model.fields.format.fieldformat import FieldFormat

        if not self.is_hyperlink_like_field():
            return

        switches = self._FieldCode__switches
        last_switch = switches[len(switches) - 1]
        if not last_switch.has_name(FieldFormat.GeneralFormatSwitch):
            return

        if not last_switch.has_argument:
            return

        field_code_end = self._FieldCode__field.field_code_end
        if last_switch.argument.range.end.node is not field_code_end:
            return

        fieldcodeupdater.append_trailing_space(self)

    def finalize_update(self) -> None:
        self.parse_field()
        self.ensure_trailing_space_if_needed()

    def get_argument(self, index: int) -> FieldArgument:
        if self.has_argument(index):
            return self._FieldCode__arguments[index]
        return None

    @overload
    def get_argument_as_string(self, index: int, /) -> str: ...
    @overload
    def get_argument_as_string(self, index: int, trimDoubleQuotes: bool, /) -> str: ...
    @overload
    def get_argument_as_string(self, index: int, trimDoubleQuotes: bool, replaceNullWithEmptyString: bool, /) -> str: ...
    def get_argument_as_string(self, index: int, trimDoubleQuotes: bool = ..., replaceNullWithEmptyString: bool = ..., /) -> str:
        if trimDoubleQuotes is ...:
            trimDoubleQuotes = True
        if replaceNullWithEmptyString is ...:
            replaceNullWithEmptyString = False
        argument = self.get_argument(index)
        if argument is None:
            return '' if replaceNullWithEmptyString else None
        return argument.get_normalized_text(trimDoubleQuotes)

    @overload
    def get_argument_range(self, argumentIndex: int, /) -> NodeRange: ...
    @overload
    def get_argument_range(self, argument: FieldArgument, /) -> NodeRange: ...
    def get_argument_range(self, argumentIndex: int | FieldArgument, /) -> NodeRange:
        if isinstance(argumentIndex, int):
            argument = self.get_argument(argumentIndex)
        else:
            argument = argumentIndex
        # WORDSNET-22419 NullReferenceException occurs during UpdateFields.
        # Field argument may be missing, though such field is incorrect.
        if argument is not None:
            return argument.range
        from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
        from aspose.words_foss.model.text.run import Run

        fake_run = Run(self._FieldCode__field.document)
        return NodeRange(fake_run, True, fake_run, False)

    @overload
    def get_switch(self, index: int, /) -> FieldSwitch: ...
    @overload
    def get_switch(self, switchName: str, /) -> FieldSwitch: ...
    def get_switch(self, index: int | str, /) -> FieldSwitch:
        if isinstance(index, str):
            # WORDSNET-3786: get the last switch with the given name.
            result = None
            for field_switch in self._FieldCode__switches:
                if field_switch.has_name(index):
                    result = field_switch
            return result
        if 0 <= index < len(self._FieldCode__switches):
            return self._FieldCode__switches[index]
        return None

    def get_switch_argument(self, switchName: str) -> FieldArgument:
        field_switch = self.get_switch(switchName)
        if field_switch is not None:
            return field_switch.argument
        return None

    def get_switch_argument_as_double(self, switchName: str) -> float:
        if not self.has_switch(switchName):
            return -1.0
        value = formatterpal.try_parse_double_current(self.get_switch_argument_as_string(switchName))
        return value if not math.isnan(value) else -1.0

    def get_switch_argument_as_int_32(self, switchName: str) -> NullableInt32:
        if not self.has_switch(switchName):
            raise InvalidOperationException()
        return formatterpal.parse_nullable_int(self.get_switch_argument_as_string(switchName))

    @overload
    def get_switch_argument_as_rich_string(self, switchName: str, /) -> RichString: ...
    @overload
    def get_switch_argument_as_rich_string(self, switchName: str, replaceNullWithEmptyString: bool, /) -> RichString: ...
    def get_switch_argument_as_rich_string(self, switchName: str, replaceNullWithEmptyString: bool = ..., /) -> RichString:
        from aspose.words_foss.model.fields.fieldcode.strings.richstring import RichString

        if replaceNullWithEmptyString is ...:
            replaceNullWithEmptyString = False
        argument = self.get_switch_argument(switchName)
        result = argument.get_normalized_rich_text() if argument is not None else None
        if result is not None:
            return result
        return RichString.Empty if replaceNullWithEmptyString else None

    @overload
    def get_switch_argument_as_string(self, switchName: str, /) -> str: ...
    @overload
    def get_switch_argument_as_string(self, switchName: str, replaceNullWithEmptyString: bool, /) -> str: ...
    def get_switch_argument_as_string(self, switchName: str, replaceNullWithEmptyString: bool = ..., /) -> str:
        if replaceNullWithEmptyString is ...:
            replaceNullWithEmptyString = False
        argument = self.get_switch_argument(switchName)
        result = argument.get_normalized_text() if argument is not None else None
        if result is not None:
            return result
        return '' if replaceNullWithEmptyString else None

    def get_switch_argument_range(self, switchName: str) -> NodeRange:
        return self.get_argument_range(self.get_switch_argument(switchName))

    def get_switch_arguments(self, switchName: str) -> list[FieldArgument]:
        result: list[FieldArgument] = []
        for field_switch in self._FieldCode__switches:
            if field_switch.has_name(switchName) and field_switch.has_argument:
                result.append(field_switch.argument)
        return result

    def get_switch_arguments_as_strings(self, switchName: str) -> list[str]:
        result: list[str] = []
        for argument in self.get_switch_arguments(switchName):
            argument_text = argument.get_normalized_text()
            if argument_text is not None:
                result.append(argument_text)
        return result

    def has_argument(self, index: int) -> bool:
        return 0 <= index < len(self._FieldCode__arguments)

    @property
    def has_parse_error(self) -> bool:
        return self.parse_error_message is not None

    def has_switch(self, switchName: str) -> bool:
        return self.get_switch(switchName) is not None

    def initialize_update(self) -> None:
        self.isolate_elements()

    def is_hyperlink_like_field(self) -> bool:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldpageref import FieldPageRef
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldref import FieldRef
        from aspose.words_foss.model.fields.fieldtype import FieldType

        field = self._FieldCode__field
        if field is None:
            return False

        if len(self._FieldCode__switches) == 0:
            return False

        field_type = field.type_
        if field_type == FieldType.FieldRef:
            return self.has_switch(FieldRef.InsertHyperlinkSwitch)
        if field_type == FieldType.FieldPageRef:
            return self.has_switch(FieldPageRef.InsertHyperlinkSwitch)
        return False

    def isolate_elements(self) -> None:
        from aspose.words_foss.model.fields.fieldcode.fieldcode import FieldCode

        isolator = FieldCode.FieldCodeIsolator(self)
        isolator.isolate_elements()

    @property
    def language_id(self) -> int:
        return self._FieldCode__language_id

    @language_id.setter
    def language_id(self, value: int) -> None:
        if self._FieldCode__language_node is None:
            return
        self._FieldCode__language_id = value
        self._FieldCode__language_node.font.locale_id = value

    @property
    def language_id_bi(self) -> int:
        return self._FieldCode__language_id_bi

    @language_id_bi.setter
    def language_id_bi(self, value: int) -> None:
        if self._FieldCode__language_node is None:
            return
        self._FieldCode__language_id_bi = value
        self._FieldCode__language_node.font.locale_id_bi = value

    def set_argument(self, argumentIndex: int, argumentText: str) -> None:
        from aspose.words_foss.model.fields.fieldcode import fieldcodeupdater
        from aspose.words_foss.model.fields import fieldutil

        self.initialize_update()


        is_verbatim_argument = (
            fieldutil.get_verbatim_argument_index(self._FieldCode__field.type_) == argumentIndex
        )

        argument = self.get_argument(argumentIndex)
        if argument is not None:
            if argumentText is None and argumentIndex == len(self._FieldCode__arguments) - 1:
                fieldcodeupdater.remove_argument(argument)
            else:
                fieldcodeupdater.update_argument(self, argument, argumentText, is_verbatim_argument)

            self.finalize_update()
        elif argumentText is not None:
            arguments = [None] * (argumentIndex - len(self._FieldCode__arguments) + 1)
            arguments[len(arguments) - 1] = argumentText
            fieldcodeupdater.append_arguments(self, arguments, is_verbatim_argument)

            self.finalize_update()

    @overload
    def set_switch(self, switchName: str, set: bool, /) -> None: ...
    @overload
    def set_switch(self, switchName: str, switchArgument: int, /) -> None: ...
    @overload
    def set_switch(self, switchName: str, switchArgument: float, /) -> None: ...
    @overload
    def set_switch(self, switchName: str, switchArgument: str, /) -> None: ...
    @overload
    def set_switch(self, switchName: str, switchArgument: str, switchIndex: int, /) -> None: ...
    def set_switch(self, switchName: str, set: bool | int | float | str, switchIndex: int = ..., /) -> None:
        if switchIndex is not ...:
            self.set_switch_internal(switchName, set, switchIndex)
            return

        if isinstance(set, bool):
            from aspose.words_foss.model.fields.fieldcode import fieldcodeupdater

            self.initialize_update()


            switch_removed = False
            for field_switch in self._FieldCode__switches:
                if not field_switch.has_name(switchName):
                    continue

                if set:
                    return

                fieldcodeupdater.remove_switch(field_switch)
                switch_removed = True

            if switch_removed:
                self.finalize_update()
            elif set:
                fieldcodeupdater.append_switch(self, switchName, None)
                self.finalize_update()
            return

        if isinstance(set, int):
            self.set_switch_internal(switchName, str(set), -1)
        elif isinstance(set, float):
            self.set_switch_internal(switchName, formatterpal.double_to_str(set), -1)
        else:
            self.set_switch_internal(switchName, set, -1)

    def set_switch_as_double(self, switchName: str, switchArgument: str) -> None:
        val = formatterpal.try_parse_double_invariant(switchArgument)
        self.set_switch(switchName, val)

    def set_switch_as_int_32(self, switchName: str, switchArgument: str) -> None:
        val = formatterpal.try_parse_int(switchArgument)
        self.set_switch(switchName, val)

    def set_switch_internal(self, switchName: str, switchArgument: str, switchIndex: int) -> None:
        from aspose.words_foss.model.fields.fieldcode import fieldcodeupdater


        self.initialize_update()

        set_single_switch = switchIndex != -1
        switch_found = False

        index = 0
        for field_switch in self._FieldCode__switches:
            if not field_switch.has_name(switchName):
                continue

            if set_single_switch and switchIndex != index:
                index += 1
                continue

            if switchArgument is not None:
                fieldcodeupdater.update_argument(self, field_switch.argument, switchArgument, False)
            else:
                fieldcodeupdater.remove_switch(field_switch)

            switch_found = True

            if set_single_switch:
                break

        if switch_found:
            self.finalize_update()
        elif switchArgument is not None:
            fieldcodeupdater.append_switch(self, switchName, switchArgument)
            self.finalize_update()
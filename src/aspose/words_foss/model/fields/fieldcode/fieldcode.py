from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.fields.fieldcode.fieldcode_partial_part_1 import FieldCode_partial_part_1
from aspose.words_foss.model.fields.fieldcode.ifieldcode import IFieldCode
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition
    from aspose.words_foss.model.fields.fieldcode.fieldargument import FieldArgument
    from aspose.words_foss.model.fields.fieldcode.fieldswitch import FieldSwitch
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    DocumentPosition = _lazy_import(globals(), 'DocumentPosition', 'aspose.words_foss.model.nodes.navigation.documentposition', 'DocumentPosition')
    FieldArgument = _lazy_import(globals(), 'FieldArgument', 'aspose.words_foss.model.fields.fieldcode.fieldargument', 'FieldArgument')
    FieldSwitch = _lazy_import(globals(), 'FieldSwitch', 'aspose.words_foss.model.fields.fieldcode.fieldswitch', 'FieldSwitch')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldcode.fieldcodeparser import FieldCodeParser
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.node import Node


class FieldCode(FieldCode_partial_part_1, IFieldCodeTokenInfoProvider, IFieldCode):

    class FieldCodeIsolator:

        class RangeAffect:
            UnAffected: FieldCode.FieldCodeIsolator.RangeAffect

            def __init__(self, isStartAffected: bool, isEndAffected: bool) -> None:
                self.__is_start_affected = isStartAffected
                self.__is_end_affected = isEndAffected

            @classmethod
            def _static_init(cls) -> None:
                cls.UnAffected = cls(False, False)

            @property
            def is_affected(self) -> bool:
                return self.__is_start_affected or self.__is_end_affected

            @property
            def is_end_affected(self) -> bool:
                return self.__is_end_affected

            @property
            def is_start_affected(self) -> bool:
                return self.__is_start_affected

        class ElementAffect:

            def __init__(self) -> None:
                self.__argument_affect = FieldCode.FieldCodeIsolator.RangeAffect.UnAffected
                self.__switch_argument_affect = FieldCode.FieldCodeIsolator.RangeAffect.UnAffected
                self.__switch_affect = FieldCode.FieldCodeIsolator.RangeAffect.UnAffected

            @property
            def argument_affect(self) -> FieldCode.FieldCodeIsolator.RangeAffect:
                return self.__argument_affect

            @argument_affect.setter
            def argument_affect(self, value: FieldCode.FieldCodeIsolator.RangeAffect) -> None:
                self.__argument_affect = value

            @property
            def switch_affect(self) -> FieldCode.FieldCodeIsolator.RangeAffect:
                return self.__switch_affect

            @switch_affect.setter
            def switch_affect(self, value: FieldCode.FieldCodeIsolator.RangeAffect) -> None:
                self.__switch_affect = value

            @property
            def switch_argument_affect(self) -> FieldCode.FieldCodeIsolator.RangeAffect:
                return self.__switch_argument_affect

            @switch_argument_affect.setter
            def switch_argument_affect(self, value: FieldCode.FieldCodeIsolator.RangeAffect) -> None:
                self.__switch_argument_affect = value

        class Affects:

            def __init__(self, elementsCount: int) -> None:
                self.__elements_affect = [None] * elementsCount
                self.__current_switch_affect = FieldCode.FieldCodeIsolator.RangeAffect.UnAffected

            @property
            def current_switch_affect(self) -> FieldCode.FieldCodeIsolator.RangeAffect:
                return self.__current_switch_affect

            @current_switch_affect.setter
            def current_switch_affect(self, value: FieldCode.FieldCodeIsolator.RangeAffect) -> None:
                self.__current_switch_affect = value

            @property
            def elements_affect(self) -> list[FieldCode.FieldCodeIsolator.ElementAffect]:
                return self.__elements_affect

        def __init__(self, fieldCode: FieldCode) -> None:
            self.__field_code = fieldCode

        def find_affects(self, isolatedElementIndex: int, isolatedRange: NodeRange, isSwitchArgument: bool) -> FieldCode.FieldCodeIsolator.Affects:
            elements = self.__field_code._FieldCode__elements
            result = FieldCode.FieldCodeIsolator.Affects(isolatedElementIndex)

            # If switch argument range is isolated, switch range may affected to.
            if isSwitchArgument:
                field_switch = elements[isolatedElementIndex]
                result.current_switch_affect = self.get_range_affect(field_switch.range, isolatedRange)

            for i in range(isolatedElementIndex):
                result.elements_affect[i] = FieldCode.FieldCodeIsolator.ElementAffect()

                leading_switch = elements[i] if isinstance(elements[i], FieldSwitch) else None
                if leading_switch is not None:
                    result.elements_affect[i].switch_affect = self.get_range_affect(leading_switch.range, isolatedRange)
                    if leading_switch.has_argument:
                        result.elements_affect[i].switch_argument_affect = self.get_range_affect(leading_switch.argument.range, isolatedRange)

                leading_argument = elements[i] if isinstance(elements[i], FieldArgument) else None
                if leading_argument is not None:
                    result.elements_affect[i].argument_affect = self.get_range_affect(leading_argument.range, isolatedRange)

            return result

        @staticmethod
        def get_range_affect(leadingRange: NodeRange, isolatedRange: NodeRange) -> FieldCode.FieldCodeIsolator.RangeAffect:
            is_start_affected = leadingRange.start.node is isolatedRange.start.node
            is_end_affected = leadingRange.end.node is isolatedRange.start.node
            return FieldCode.FieldCodeIsolator.RangeAffect(is_start_affected, is_end_affected)

        def isolate_elements(self) -> None:
            if self.__field_code.field.is_updating:
                for field_argument in self.__field_code.arguments:
                    field_argument.ensure_text()
                for field_switch in self.__field_code.switches:
                    if field_switch.has_argument:
                        field_switch.argument.ensure_text()

            # Isolate elements in backward direction, so we need care about only range boundaries nodes changed, but offset remains unchanged.
            elements = self.__field_code._FieldCode__elements
            for element_index in range(len(elements) - 1, -1, -1):
                self.try_isolate_switch_argument(element_index)
                self.try_isolate_switch(element_index)
                self.try_isolate_argument(element_index)

        def isolate_range(self, isolatedRange: NodeRange, isolatedElementIndex: int, isSwitchArgument: bool) -> None:
            affects = self.find_affects(isolatedElementIndex, isolatedRange, isSwitchArgument)

            node = isolatedRange.isolate()
            if node is None:
                return

            self.recover_affects(affects, isolatedElementIndex, node)

        def recover_affects(self, affects: FieldCode.FieldCodeIsolator.Affects, isolatedElementIndex: int, node: Node) -> None:
            elements = self.__field_code._FieldCode__elements

            if affects.current_switch_affect.is_affected:
                field_switch = elements[isolatedElementIndex]
                recovered_range = self.recover_range(field_switch.range, affects.current_switch_affect, node)
                self.__field_code.update_switch(isolatedElementIndex, field_switch.clone(recovered_range))

            for j in range(isolatedElementIndex):
                element_affect = affects.elements_affect[j]

                if element_affect.switch_argument_affect.is_affected:
                    field_switch = elements[j]
                    recovered_range = self.recover_range(field_switch.argument.range, element_affect.switch_argument_affect, node)
                    recovered_switch_argument = field_switch.argument.clone(recovered_range)
                    self.__field_code.update_switch(j, field_switch.clone(recovered_switch_argument))

                if element_affect.switch_affect.is_affected:
                    field_switch = elements[j]
                    recovered_range = self.recover_range(field_switch.range, element_affect.switch_affect, node)
                    self.__field_code.update_switch(j, field_switch.clone(recovered_range))

                if element_affect.argument_affect.is_affected:
                    field_argument = elements[j]
                    recovered_range = self.recover_range(field_argument.range, element_affect.argument_affect, node)
                    self.__field_code.update_argument(j, field_argument.clone(recovered_range))

        @staticmethod
        def recover_range(range: NodeRange, rangeAffect: FieldCode.FieldCodeIsolator.RangeAffect, node: Node) -> NodeRange:
            return NodeRange(
                DocumentPosition(node, range.start.offset) if rangeAffect.is_start_affected else range.start,
                DocumentPosition(node, range.end.offset) if rangeAffect.is_end_affected else range.end)

        def try_isolate_argument(self, elementIndex: int) -> None:
            field_argument = self.__field_code._FieldCode__elements[elementIndex]
            if not isinstance(field_argument, FieldArgument):
                return

            self.isolate_range(field_argument.range, elementIndex, False)

        def try_isolate_switch(self, elementIndex: int) -> None:
            field_switch = self.__field_code._FieldCode__elements[elementIndex]
            if not isinstance(field_switch, FieldSwitch):
                return

            self.isolate_range(field_switch.range, elementIndex, False)

        def try_isolate_switch_argument(self, elementIndex: int) -> None:
            field_switch = self.__field_code._FieldCode__elements[elementIndex]
            if not isinstance(field_switch, FieldSwitch) or not field_switch.has_argument:
                return

            self.isolate_range(field_switch.argument.range, elementIndex, True)

    @overload
    def __init__(self, fieldCode: str, tokenInfoProvider: IFieldCodeTokenInfoProvider, /) -> None: ...
    @overload
    def __init__(self, field: Field, /) -> None: ...
    def __init__(self, fieldCode: str | Field, tokenInfoProvider: IFieldCodeTokenInfoProvider = ..., /) -> None:
        self.__field = None
        self.__token_info_provider = None
        self.__verbatim_argument_index = 0
        self.__ignore_switches_in_field_type = False
        self.__arguments = []
        self.__switches = []
        self.__elements = []
        self.__language_id = 0
        self.__language_id_bi = 0
        self.__bidi = False
        self.__language_node = None
        self.__update_supported = False
        self.__field_type = None
        self.__language_id_far_east = 0
        self.__parse_error_message = None

        from aspose.words_foss.model.fields import fieldutil

        if isinstance(fieldCode, str):
            self.__token_info_provider = tokenInfoProvider
            self.__verbatim_argument_index = fieldutil.get_verbatim_argument_index(fieldCode)
            self.__ignore_switches_in_field_type = fieldutil.ignore_switches_in_field_type(fieldCode)

            from aspose.words_foss.model.fields.fieldcode.fieldcodeparser import FieldCodeParser

            with FieldCodeParser(fieldCode, self) as parser:
                self.parse(parser)

            from aspose.words_foss.model.text.runpr import RunPr

            self.__language_id = RunPr.ProcessOrUserDefaultLanguageId
        else:
            self.__field = fieldCode
            self.__token_info_provider = fieldCode if isinstance(fieldCode, IFieldCodeTokenInfoProvider) else None
            self.__verbatim_argument_index = fieldutil.get_verbatim_argument_index(fieldCode.type_)
            self.__ignore_switches_in_field_type = fieldutil.ignore_switches_in_field_type(fieldCode.type_)

            self.parse_field()

            self.__update_supported = True

    def add_argument(self, argument: FieldArgument) -> None:
        self.__arguments.append(argument)
        self.__elements.append(argument)

    @overload
    def add_switch(self, range: NodeRange, switchName: str, /) -> None: ...
    @overload
    def add_switch(self, range: NodeRange, switchName: str, switchArgument: FieldArgument, /) -> None: ...
    def add_switch(self, range: NodeRange, switchName: str, switchArgument: FieldArgument = ..., /) -> None:
        if switchArgument is ...:
            switchArgument = None
        field_switch = FieldSwitch(range, switchName, switchArgument)
        self.__switches.append(field_switch)
        self.__elements.append(field_switch)

    @property
    def arguments(self) -> list[FieldArgument]:
        return self.__arguments

    @property
    def field(self) -> Field:
        return self.__field

    @property
    def field_type(self) -> str:
        return self.__field_type

    @field_type.setter
    def field_type(self, value: str) -> None:
        self.__field_type = value

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if FieldSwitch.is_formatting_switch(switchName):
            # The three formatting switches are common for all fields and may appear in any of them.
            return FieldSwitchType.HasArgument

        if self.__token_info_provider is not None:
            return self.__token_info_provider.get_switch_type(switchName.lower())
        return FieldSwitchType.Unknown

    def has_formatting_switch(self) -> bool:
        for field_switch in self.__switches:
            if field_switch.is_formatting:
                return True

        return False

    def has_picture_switch(self) -> bool:
        for field_switch in self.__switches:
            if field_switch.is_picture:
                return True

        return False

    def ignore_symbolic_quotes_argument(self, switchName: str) -> bool:
        from aspose.words_foss.model.fields import fieldutil

        field_type = fieldutil.get_field_type(self.field_type)
        if switchName is not None:
            return fieldutil.ignore_symbolic_quotes(field_type, switchName)
        return fieldutil.ignore_symbolic_quotes(field_type, len(self.__arguments))

    @property
    def is_verbatim_argument(self) -> bool:
        return len(self.__arguments) == self.__verbatim_argument_index

    @property
    def language_id_far_east(self) -> int:
        return self.__language_id_far_east

    @language_id_far_east.setter
    def language_id_far_east(self, value: int) -> None:
        self.__language_id_far_east = value

    def parse(self, parser: FieldCodeParser) -> None:
        parser.move_to_first_token(self.__ignore_switches_in_field_type)
        self.field_type = parser.current_token

        switch_name = None
        switch_range = None

        while parser.move_to_next_token(self.is_verbatim_argument and switch_name is None, self.ignore_symbolic_quotes_argument(switch_name)):
            if parser.is_switch:
                if switch_name is not None:
                    if FieldSwitch.is_formatting_switch(switch_name):
                        self.parse_error_message = "Error! Switch argument not specified."

                    self.add_switch(switch_range, switch_name)
                    switch_name = None
                    switch_range = None

                if self.get_switch_type(parser.current_token) != FieldSwitchType.Unknown:
                    switch_name = parser.current_token
                    switch_range = parser.get_current_node_range()

                    if FieldSwitch.is_picture_switch(switch_name):
                        if self.has_picture_switch():
                            self.parse_error_message = "Error! Too many picture switches defined."
                        elif self.has_formatting_switch():
                            self.parse_error_message = "Error! Picture switch must be first formatting switch."
            else:
                is_field_argument = (switch_name is None) or (self.get_switch_type(switch_name) != FieldSwitchType.HasArgument)

                argument = FieldArgument(
                    self.__field,
                    parser.current_token,
                    parser.current_rich_token,
                    parser.get_current_node_range(),
                    parser.get_complete_field_node_range(),
                    parser.is_current_token_in_double_quotes)

                if is_field_argument:
                    if switch_name is not None:
                        self.add_switch(switch_range, switch_name)
                        switch_name = None
                        switch_range = None

                    # This is a field argument.
                    self.add_argument(argument)
                else:
                    # This is a switch argument.
                    self.add_switch(switch_range, switch_name, argument)
                    switch_name = None
                    switch_range = None

                # Notify field update context (if any) about that the argument is added.
                if (self.__field is not None) and self.__field.is_updating:
                    self.__field.update_context.notify_argument_added(argument)

        if switch_name is not None:
            self.add_switch(switch_range, switch_name)

    @property
    def parse_error_message(self) -> str:
        return self.__parse_error_message

    @parse_error_message.setter
    def parse_error_message(self, value: str) -> None:
        self.__parse_error_message = value

    def parse_field(self) -> None:
        self.__arguments.clear()
        self.__switches.clear()
        self.__elements.clear()

        from aspose.words_foss.model.fields.fieldcode.fieldcodeparser import FieldCodeParser

        with FieldCodeParser(self.__field, self) as parser:
            self.parse(parser)

            # Remember the field language.
            self.__language_id = parser.language_id
            self.language_id_far_east = parser.language_id_far_east
            self.__language_id_bi = parser.language_id_bi
            self.__bidi = parser.bidi
            self.__language_node = parser.language_node

    @property
    def switches(self) -> list[FieldSwitch]:
        return self.__switches

    def update_argument(self, elementIndex: int, fieldArgument: FieldArgument) -> None:
        index = self.__arguments.index(self.__elements[elementIndex])
        self.__arguments[index] = fieldArgument
        self.__elements[elementIndex] = fieldArgument

    def update_switch(self, elementIndex: int, fieldSwitch: FieldSwitch) -> None:
        index = self.__switches.index(self.__elements[elementIndex])
        self.__switches[index] = fieldSwitch
        self.__elements[elementIndex] = fieldSwitch


FieldCode.FieldCodeIsolator.RangeAffect._static_init()
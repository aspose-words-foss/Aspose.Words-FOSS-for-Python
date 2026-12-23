from __future__ import annotations
from aspose.words_foss.model.formatting.attrcollectionextension import clone
from dotnet.encoding import Encoding
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.text.runpr import RunPr
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')


class FieldSymbol(Field, IFieldCodeTokenInfoProvider):
    __character_code_argument_index: int = 0
    __is_ansi_switch: str = "\\a"
    __font_name_switch: str = "\\f"
    __dont_affects_line_spacing_switch: str = "\\h"
    __is_shift_jis_switch: str = "\\j"
    __font_size_switch: str = "\\s"
    __is_unicode_switch: str = "\\u"
    __erroneous_result: str = "###"
    __ansi_encoding: Encoding = Encoding.get_encoding(1252)

    @property
    def character_code(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__character_code_argument_index)

    @character_code.setter
    def character_code(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__character_code_argument_index, value)

    @property
    def dont_affects_line_spacing(self) -> bool:
        return self.field_code_cache.has_switch(self.__dont_affects_line_spacing_switch)

    @dont_affects_line_spacing.setter
    def dont_affects_line_spacing(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__dont_affects_line_spacing_switch, value)

    @property
    def font_name(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__font_name_switch)

    @font_name.setter
    def font_name(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__font_name_switch, value)

    @property
    def font_size(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__font_size_switch)

    @font_size.setter
    def font_size(self, value: str) -> None:
        self.field_code_cache.set_switch_as_double(self.__font_size_switch, value)

    @property
    def font_size_as_double(self) -> float:
        return self.field_code_cache.get_switch_argument_as_double(self.__font_size_switch)

    def get_fake_result(self) -> NodeRange:
        source_node = self.get_result_format_source_node()
        result_format = clone(source_node.run_pr) if source_node is not None else None
        result_paragraph_format = (
            clone(source_node.parent_paragraph.para_pr)
            if source_node is not None and source_node.parent_paragraph is not None
            else None
        )

        run = Run(self.document, self.get_result_text(), result_format)
        para = Paragraph(self.document, result_paragraph_format, RunPr())
        para.append_child(run)

        if stringutil.has_chars(self.font_name):
            run.font.name = self.font_name
        if self.font_size_as_double > 0.0:
            run.font.size = self.font_size_as_double

        return NodeRange(run, run)

    def get_int_character_code(self) -> int:
        if self.is_hex:
            return formatterpal.try_parse_hex(self.character_code[2:])
        return formatterpal.try_parse_int(self.character_code)

    def get_result_format_source_node(self) -> Inline:
        for node in self.get_field_code_range():
            if isinstance(node, Inline):
                return node


        return None

    def get_result_text(self) -> str:
        # WORDSNET-11095 Field can have incorrect syntax, without character code.
        if not self.field_code_cache.has_argument(0):
            return self.__erroneous_result

        int_char_code = self.get_int_character_code()

        # This condition includes int.MinValue (parsing error), negative values, and zero.
        if int_char_code <= 0:
            return self.__erroneous_result

        if not self.is_unicode:
            # WORDSNET-12021 The symbol is considered ANSI unless the /u char is specified explicitly.
            if int_char_code > 0xFF:
                return self.__erroneous_result

            return "".join(self.__ansi_encoding.get_chars([int_char_code]))
        else:
            # Since the .NET string is Unicode string, we can simply cast the character code.
            return chr(int_char_code & 0xFFFF)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName in (
            self.__is_ansi_switch,
            self.__dont_affects_line_spacing_switch,
            self.__is_shift_jis_switch,
            self.__is_unicode_switch,
        ):
            return FieldSwitchType.Flag
        if switchName in (self.__font_name_switch, self.__font_size_switch):
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @property
    def is_ansi(self) -> bool:
        return self.field_code_cache.has_switch(self.__is_ansi_switch)

    @is_ansi.setter
    def is_ansi(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__is_ansi_switch, value)

    @property
    def is_hex(self) -> bool:
        return self.character_code.startswith("0x") or self.character_code.startswith("0X")

    @property
    def is_shift_jis(self) -> bool:
        return self.field_code_cache.has_switch(self.__is_shift_jis_switch)

    @is_shift_jis.setter
    def is_shift_jis(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__is_shift_jis_switch, value)

    @property
    def is_unicode(self) -> bool:
        return self.field_code_cache.has_switch(self.__is_unicode_switch)

    @is_unicode.setter
    def is_unicode(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__is_unicode_switch, value)
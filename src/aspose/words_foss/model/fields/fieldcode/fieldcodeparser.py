from __future__ import annotations
from aspose.words_foss.model.fields.fieldcode.fieldcodeparser_partial_part_1 import FieldCodeParser_partial_part_1
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.fieldcode.fieldcodetokenbuilder import FieldCodeTokenBuilder
    from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
    from aspose.words_foss.model.fields.fieldcode.ifieldcodetokenizer import IFieldCodeTokenizer
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.fields.fieldcode.textfieldcodetokenizer import TextFieldCodeTokenizer
else:
    FieldCodeTokenBuilder = _lazy_import(globals(), 'FieldCodeTokenBuilder', 'aspose.words_foss.model.fields.fieldcode.fieldcodetokenbuilder', 'FieldCodeTokenBuilder')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    TextFieldCodeTokenizer = _lazy_import(globals(), 'TextFieldCodeTokenizer', 'aspose.words_foss.model.fields.fieldcode.textfieldcodetokenizer', 'TextFieldCodeTokenizer')


class FieldCodeParser(FieldCodeParser_partial_part_1):
    __language_not_set: int = -1

    @overload
    def __init__(self, field: "Field", tokenInfoProvider: IFieldCodeTokenInfoProvider, /) -> None: ...
    @overload
    def __init__(self, fieldCode: str, tokenInfoProvider: IFieldCodeTokenInfoProvider, /) -> None: ...
    @overload
    def __init__(self, argument: "FieldArgument", /) -> None: ...
    @overload
    def __init__(self, fieldStart: "FieldStart", fieldCodeEnd: FieldChar, /) -> None: ...
    @overload
    def __init__(self, tokenizer: IFieldCodeTokenizer, /) -> None: ...
    @overload
    def __init__(self, tokenizer: IFieldCodeTokenizer, updateContext: "FieldUpdateContext", tokenInfoProvider: IFieldCodeTokenInfoProvider, /) -> None: ...
    def __init__(self, field: "Field | str | FieldArgument | FieldStart | IFieldCodeTokenizer", tokenInfoProvider: "IFieldCodeTokenInfoProvider | FieldChar | FieldUpdateContext" = ..., tokenInfoProvider_3: IFieldCodeTokenInfoProvider = ..., /) -> None:
        from aspose.words_foss.model.fields.field import Field
        from aspose.words_foss.model.fields.fieldcode.fieldargument import FieldArgument
        from aspose.words_foss.model.fields.fieldcode.noderangefieldcodetokenizer import NodeRangeFieldCodeTokenizer

        update_context = None
        token_info_provider = None
        language_default = False
        single_field_result = False
        if tokenInfoProvider_3 is not ...:
            # (tokenizer, updateContext, tokenInfoProvider)
            tokenizer = field
            update_context = tokenInfoProvider
            token_info_provider = tokenInfoProvider_3
        elif tokenInfoProvider is ...:
            if isinstance(field, FieldArgument):
                # (argument)
                tokenizer = NodeRangeFieldCodeTokenizer(field, True)
                single_field_result = field.is_single_field_result
            else:
                # (tokenizer)
                tokenizer = field
            language_default = True
        elif isinstance(field, str):
            # (fieldCode, tokenInfoProvider)
            tokenizer = TextFieldCodeTokenizer(field, True)
            token_info_provider = tokenInfoProvider
        elif isinstance(field, Field):
            # (field, tokenInfoProvider)
            tokenizer = NodeRangeFieldCodeTokenizer(field, True)
            update_context = field.update_context
            token_info_provider = tokenInfoProvider
        else:
            # (fieldStart, fieldCodeEnd)
            tokenizer = NodeRangeFieldCodeTokenizer(field, tokenInfoProvider, True)
            language_default = True

        self.__argument_builder: FieldCodeTokenBuilder = FieldCodeTokenBuilder()
        self.__switch_builder: FieldCodeTokenBuilder = FieldCodeTokenBuilder()
        self.__is_in_token: bool = False
        self.__is_in_double_quotes: bool = False
        self.__opening_double_quote_position: DocumentPosition = None
        self.__is_in_child_field_result: bool = False
        self.__ignore_switches: bool = False
        self.__is_eof: bool = False
        self.__is_languages_initialized: bool = False
        self.__bidi: bool = False
        self.__is_switch: bool = False
        self.__is_current_token_in_double_quotes: bool = False
        self.__language_node = None
        self.__tokenizer: IFieldCodeTokenizer = tokenizer
        self.__token_info_provider: IFieldCodeTokenInfoProvider = token_info_provider
        self.__update_context: "FieldUpdateContext" = update_context

        if language_default:
            self.__language_id = RunPr.ProcessOrUserDefaultLanguageId
            self.__language_id_far_east = RunPr.ProcessOrUserDefaultLanguageId
            self.__language_id_bi = RunPr.ProcessOrUserDefaultLanguageId
        else:
            self.__language_id = self.__language_not_set
            self.__language_id_far_east = self.__language_not_set
            self.__language_id_bi = self.__language_not_set

        if single_field_result:
            self.__is_in_child_field_result = True
            self.__is_in_token = True

    @property
    def bidi(self) -> bool:
        return self.__bidi

    @bidi.setter
    def bidi(self, value: bool) -> None:
        self.__bidi = value

    @property
    def current_builder(self) -> FieldCodeTokenBuilder:
        return self.__argument_builder if not self.__is_switch else self.__switch_builder

    @property
    def is_current_token_in_double_quotes(self) -> bool:
        return self.__is_current_token_in_double_quotes

    @is_current_token_in_double_quotes.setter
    def is_current_token_in_double_quotes(self, value: bool) -> None:
        self.__is_current_token_in_double_quotes = value

    @staticmethod
    def is_ignore_symbolic_quotes_argument(argument: "FieldArgument") -> bool:
        from aspose.words_foss.model.fields import fieldutil

        field = argument.field
        if not field.has_field_code_cache:
            return False

        arguments = field.field_code_cache.arguments
        argument_index = arguments.index(argument) if argument in arguments else -1
        if argument_index == -1:
            return False

        return fieldutil.ignore_symbolic_quotes(field.type_, argument_index)

    @property
    def is_switch(self) -> bool:
        return self.__is_switch

    @is_switch.setter
    def is_switch(self, value: bool) -> None:
        self.__is_switch = value

    @staticmethod
    def is_verbatim_argument(argument: "FieldArgument") -> bool:
        from aspose.words_foss.model.fields import fieldutil

        field = argument.field
        if not field.has_field_code_cache:
            return False

        arguments = field.field_code_cache.arguments
        argument_index = arguments.index(argument) if argument in arguments else -1
        if argument_index == -1:
            return False

        return argument_index == fieldutil.get_verbatim_argument_index(field.type_)

    @property
    def language_id(self) -> int:
        return self.__language_id

    @language_id.setter
    def language_id(self, value: int) -> None:
        self.__language_id = value

    @property
    def language_id_bi(self) -> int:
        return self.__language_id_bi

    @language_id_bi.setter
    def language_id_bi(self, value: int) -> None:
        self.__language_id_bi = value

    @property
    def language_id_far_east(self) -> int:
        return self.__language_id_far_east

    @language_id_far_east.setter
    def language_id_far_east(self, value: int) -> None:
        self.__language_id_far_east = value

    @property
    def language_node(self) -> Inline:
        return self.__language_node

    @language_node.setter
    def language_node(self, value: Inline) -> None:
        self.__language_node = value

    def set_languages(self) -> None:
        # SPEED Request the value if it is not set yet.
        if self.__is_languages_initialized:
            return

        self.language_id = self.__tokenizer.current_locale_id
        self.language_id_far_east = self.__tokenizer.current_locale_id_far_east
        self.language_id_bi = self.__tokenizer.current_locale_id_bi
        self.bidi = self.__tokenizer.current_bidi

        node = self.__tokenizer.current_node
        self.language_node = node if isinstance(node, Inline) else None

        self.__is_languages_initialized = True

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.dispose()

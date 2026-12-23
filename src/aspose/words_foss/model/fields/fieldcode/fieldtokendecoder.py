from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.generated.aspose_enumextensionsgenerator.aspose_enumextensionsgenerator_enumextensionsgenerator import fieldtokendecoderoptionsutil
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.fields.fieldcode.fieldcodeparser import FieldCodeParser
    from aspose.words_foss.model.fields.fieldcode.fieldtokendecoderoptions import FieldTokenDecoderOptions
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.fields.fieldcode.strings.richchar import RichChar
    from aspose.words_foss.model.fields.fieldcode.strings.richstring import RichString
    from aspose.words_foss.model.fields.fieldcode.strings.richstringbuilder import RichStringBuilder
else:
    fieldtokendecoderoptionsutil = _lazy_import(globals(), 'fieldtokendecoderoptionsutil', 'aspose.words_foss.generated.aspose_enumextensionsgenerator.aspose_enumextensionsgenerator_enumextensionsgenerator', 'fieldtokendecoderoptionsutil')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    FieldCodeParser = _lazy_import(globals(), 'FieldCodeParser', 'aspose.words_foss.model.fields.fieldcode.fieldcodeparser', 'FieldCodeParser')
    FieldTokenDecoderOptions = _lazy_import(globals(), 'FieldTokenDecoderOptions', 'aspose.words_foss.model.fields.fieldcode.fieldtokendecoderoptions', 'FieldTokenDecoderOptions')
    RichChar = _lazy_import(globals(), 'RichChar', 'aspose.words_foss.model.fields.fieldcode.strings.richchar', 'RichChar')
    RichString = _lazy_import(globals(), 'RichString', 'aspose.words_foss.model.fields.fieldcode.strings.richstring', 'RichString')
    RichStringBuilder = _lazy_import(globals(), 'RichStringBuilder', 'aspose.words_foss.model.fields.fieldcode.strings.richstringbuilder', 'RichStringBuilder')


class FieldTokenDecoder:
    def __init__(self, fieldTokenDecoderOptions: FieldTokenDecoderOptions) -> None:
        self.__field_token_decoder_options: FieldTokenDecoderOptions = fieldTokenDecoderOptions
        self.__is_token_char_escaped: bool = False
        self.__has_processed_content: bool = False

    @overload
    @staticmethod
    def decode_token(token: str, tokenRange: NodeRange, trimDoubleQuotes: bool, /) -> str: ...
    @overload
    @staticmethod
    def decode_token(token: RichString, tokenRange: NodeRange, trimDoubleQuotes: bool, /) -> RichString: ...
    @staticmethod
    def decode_token(token: str | RichString, tokenRange: NodeRange, trimDoubleQuotes: bool, /) -> str | RichString:
        # Written after this group: imported only where it is needed.
        from aspose.words_foss.model.fields import fieldutil

        # If an argument range ends with a field end then it is considered to be a field result range,
        # that is its content should not be modified (i.e. escaped, etc.).
        if fieldutil.ends_with_field_end(tokenRange):
            return token

        options = FieldTokenDecoderOptions.EscapeChars
        options = fieldtokendecoderoptionsutil.with_trim_double_quotes(options, trimDoubleQuotes)
        decoder = FieldTokenDecoder(options)

        return decoder.decode_token_part(token, False, False)

    @overload
    def decode_token_part(self, tokenPart: str, isInField: bool, isSymbolicFont: bool, /) -> str: ...
    @overload
    def decode_token_part(self, tokenPart: RichString, isInField: bool, isSymbolicFont: bool, /) -> RichString: ...
    def decode_token_part(self, tokenPart: str | RichString, isInField: bool, isSymbolicFont: bool, /) -> str | RichString:
        is_rich = isinstance(tokenPart, RichString)
        if is_rich:
            token_part_length = tokenPart.length
        else:
            # C# indexes UTF-16 code units; a Python str holds code points.
            data = tokenPart.encode('utf-16-le', 'surrogatepass')
            units = [chr(int.from_bytes(data[k:k + 2], 'little')) for k in range(0, len(data), 2)]
            token_part_length = len(units)

        builder = None
        for i in range(token_part_length):
            if is_rich:
                c = tokenPart.get_internal(i)
                system_char = c.to_system_char()
            else:
                c = units[i]
                system_char = c
            if system_char == '\\' and not isInField:
                if self.is_token_char_escaped or (not self.escape_chars and self.has_processed_content):
                    builder = self.process_decoded_token_char(builder, c, i)

                self.is_token_char_escaped = not self.is_token_char_escaped
            elif not self.need_trim_double_quote(system_char, i, token_part_length, isInField, isSymbolicFont):
                # Unescaped double quotes may only appear at the beginning or end of the token,
                # so if we encounter them, it is a subject to trim.
                builder = self.process_decoded_token_char(builder, c, i)

                self.is_token_char_escaped = False

        if builder is None:
            return RichString.Empty if is_rich else ''
        return builder.to_rich_string() if is_rich else builder.to_string()

    @property
    def escape_chars(self) -> bool:
        return fieldtokendecoderoptionsutil.has_escape_chars(self.__field_token_decoder_options)

    @property
    def has_processed_content(self) -> bool:
        return self.__has_processed_content

    @has_processed_content.setter
    def has_processed_content(self, value: bool) -> None:
        self.__has_processed_content = value

    @property
    def is_has_processed_content_locked(self) -> bool:
        return False

    @property
    def is_token_char_escaped(self) -> bool:
        return self.__is_token_char_escaped

    @is_token_char_escaped.setter
    def is_token_char_escaped(self, value: bool) -> None:
        self.__is_token_char_escaped = value

    @overload
    def need_trim_double_quote(self, tokenChar: str, tokenCharIndex: int, tokenLength: int, isInField: bool, isSymbolicFont: bool, /) -> bool: ...
    @overload
    def need_trim_double_quote(self, tokenChar: str, tokenCharIndex: int, tokenLength: int, /) -> bool: ...
    def need_trim_double_quote(self, tokenChar: str, tokenCharIndex: int, tokenLength: int, isInField: bool = ..., isSymbolicFont: bool = ..., /) -> bool:
        # The five-argument form first checks the state of the token and of the font;
        # the three-argument form (isInField left out) goes straight to the quote test.
        if isInField is not ...:
            if self.is_token_char_escaped:
                return False

            if isInField:
                return False

            if isSymbolicFont and self.preserve_symbolic_quotes:
                return False

        if not self.trim_double_quotes:
            return False

        if tokenCharIndex != 0 and tokenCharIndex != tokenLength - 1:
            return False

        return FieldCodeParser.is_double_quote(tokenChar)

    def on_content_processed(self) -> None:
        if self.has_processed_content:
            return

        if self.is_has_processed_content_locked:
            return

        self.has_processed_content = True

    @property
    def preserve_symbolic_quotes(self) -> bool:
        return fieldtokendecoderoptionsutil.has_preserve_symbolic_quotes(self.__field_token_decoder_options)

    @overload
    def process_decoded_token_char(self, builder: StringBuilder, c: str, positionInTokenPart: int, /) -> StringBuilder: ...
    @overload
    def process_decoded_token_char(self, builder: RichStringBuilder, c: RichChar, positionInTokenPart: int, /) -> RichStringBuilder: ...
    def process_decoded_token_char(self, builder: StringBuilder | RichStringBuilder, c: str | RichChar, positionInTokenPart: int, /) -> StringBuilder | RichStringBuilder:
        if isinstance(c, RichChar):
            # Create on the first demand.
            if builder is None:
                builder = RichStringBuilder()

            self.on_content_processed()

            return builder.append_internal(c)

        # Create on the first demand.
        if builder is None:
            builder = StringBuilder()

        self.on_content_processed()

        return builder.append(c)

    @property
    def trim_double_quotes(self) -> bool:
        return fieldtokendecoderoptionsutil.has_trim_double_quotes(self.__field_token_decoder_options)
from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.html.parser.tokens.htmlendoffiletoken import HtmlEndOfFileToken
    from aspose.words_foss.rw.html.parser.htmlstream import HtmlStream
    from aspose.words_foss.rw.html.parser.tokens.htmltagtoken import HtmlTagToken
    from aspose.words_foss.rw.html.parser.tokens.htmltexttoken import HtmlTextToken
    from aspose.words_foss.rw.html.parser.htmltoken import HtmlToken
    from aspose.words_foss.rw.html.parser.htmltokentype import HtmlTokenType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    HtmlEndOfFileToken = _lazy_import(globals(), 'HtmlEndOfFileToken', 'aspose.words_foss.rw.html.parser.tokens.htmlendoffiletoken', 'HtmlEndOfFileToken')
    HtmlStream = _lazy_import(globals(), 'HtmlStream', 'aspose.words_foss.rw.html.parser.htmlstream', 'HtmlStream')
    HtmlTagToken = _lazy_import(globals(), 'HtmlTagToken', 'aspose.words_foss.rw.html.parser.tokens.htmltagtoken', 'HtmlTagToken')
    HtmlTextToken = _lazy_import(globals(), 'HtmlTextToken', 'aspose.words_foss.rw.html.parser.tokens.htmltexttoken', 'HtmlTextToken')
    HtmlTokenType = _lazy_import(globals(), 'HtmlTokenType', 'aspose.words_foss.rw.html.parser.htmltokentype', 'HtmlTokenType')


class HtmlTokenizer_partial_part_2:
    def emit_eof(self) -> None:
        self.emit_token(HtmlEndOfFileToken())

    def next_token(self, htmlContent: bool) -> HtmlToken:

        if self._HtmlTokenizer__emitted_token is None:
            self.parse(htmlContent)

        if self._HtmlTokenizer__text.length > 0:
            text = self._HtmlTokenizer__text.to_string()
            self._HtmlTokenizer__text.length = 0
            return HtmlTextToken(text)

        tag_token = self._HtmlTokenizer__emitted_token
        if isinstance(tag_token, HtmlTagToken) and tag_token.is_start:
            self._HtmlTokenizer__just_emitted_start_tag_name = tag_token.name
        else:
            self._HtmlTokenizer__just_emitted_start_tag_name = ''

        result = self._HtmlTokenizer__emitted_token
        if self._HtmlTokenizer__emitted_token.type_ != HtmlTokenType.EndOfFile:
            self._HtmlTokenizer__emitted_token = None
        return result

    def parse(self, htmlContent: bool) -> None:
        from aspose.words_foss.rw.html.parser.htmltokenizer import HtmlTokenizer
        ParseState = HtmlTokenizer.ParseState
        ConditionalExpressionConsumeResult = HtmlTokenizer.ConditionalExpressionConsumeResult
        while True:
            self._HtmlTokenizer__stream.consume_char()
            state = self._HtmlTokenizer__state
            if state == ParseState.Data:
                current = self._HtmlTokenizer__stream.current_char
                if current == '&':
                    self._HtmlTokenizer__text.append(self.consume_character_reference(False))
                elif current == '<':
                    self._HtmlTokenizer__state = ParseState.TagOpen
                elif current == HtmlStream.EofChar:
                    self.emit_eof()
                    return
                else:
                    # NULL characters (U+0000) are not replaced in text outside HTML markup.
                    self._HtmlTokenizer__text.append(current)
            elif state == ParseState.TagOpen:
                current = self._HtmlTokenizer__stream.current_char
                if stringutil.is_letter(ord(current)):
                    self.create_tag(True)
                    self._HtmlTokenizer__tag_name.append(
                        stringutil.ascii_lower_case(self._HtmlTokenizer__stream.current_char))
                    self._HtmlTokenizer__state = ParseState.TagName
                elif current == '!':
                    self._HtmlTokenizer__state = ParseState.MarkupDeclarationOpen
                elif current == '/':
                    self._HtmlTokenizer__state = ParseState.EndTagOpen
                elif current == '?':
                    self._HtmlTokenizer__state = ParseState.BogusComment
                    self._HtmlTokenizer__stream.unconsume_char()
                else:
                    self._HtmlTokenizer__state = ParseState.Data
                    self._HtmlTokenizer__text.append('<')
                    self._HtmlTokenizer__stream.unconsume_char()
            elif state == ParseState.MarkupDeclarationOpen:
                bookmark = self._HtmlTokenizer__stream.set_bookmark()
                self._HtmlTokenizer__stream.unconsume_char()
                if self.try_consume_ordinal("--"):
                    if self.try_consume_conditional_expression() == ConditionalExpressionConsumeResult.Matched:
                        self.emit_token(HtmlTokenizer.create_comment(
                            self._HtmlTokenizer__stream.get_bookmarked_text(bookmark)))
                        self._HtmlTokenizer__state = ParseState.Data
                        return
                    self._HtmlTokenizer__state = ParseState.Comment
                elif self.try_consume_ascii_case_insensitive("DOCTYPE"):
                    self._HtmlTokenizer__state = ParseState.Doctype
                elif (not htmlContent) and self.try_consume_ordinal("[CDATA["):
                    self._HtmlTokenizer__state = ParseState.CdataSection
                else:
                    consume_result = self.try_consume_conditional_expression()
                    if consume_result == ConditionalExpressionConsumeResult.NotFound:
                        self._HtmlTokenizer__state = ParseState.BogusComment
                    elif (consume_result == ConditionalExpressionConsumeResult.Invalid
                          or consume_result == ConditionalExpressionConsumeResult.NotMatched):
                        # Unlike IE, Word hides revealed comments that contain invalid expressions. So do we.
                        self._HtmlTokenizer__state = ParseState.UnmatchedRevealedConditionalComment
                    elif consume_result == ConditionalExpressionConsumeResult.Matched:
                        self.emit_token(HtmlTokenizer.create_comment(
                            self._HtmlTokenizer__stream.get_bookmarked_text(bookmark)))
                        self._HtmlTokenizer__state = ParseState.Data
                        return
                    else:
                        # Error. Unexpected result.
                        raise InvalidOperationException()
            elif state == ParseState.Comment:
                self.emit_token(self.parse_comment())
                self._HtmlTokenizer__state = ParseState.Data
                return
            elif state == ParseState.BogusComment:
                self.emit_token(self.parse_bogus_comment())
                self._HtmlTokenizer__state = ParseState.Data
                return
            elif state == ParseState.UnmatchedRevealedConditionalComment:
                self.emit_token(self.parse_unmatched_revealed_comment())
                self._HtmlTokenizer__state = ParseState.Data
                return
            elif state == ParseState.EndTagOpen:
                current = self._HtmlTokenizer__stream.current_char
                if stringutil.is_letter(ord(current)):
                    self.create_tag(False)
                    self._HtmlTokenizer__tag_name.append(
                        stringutil.ascii_lower_case(self._HtmlTokenizer__stream.current_char))
                    self._HtmlTokenizer__state = ParseState.TagName
                elif current == '>':
                    self._HtmlTokenizer__state = ParseState.Data
                elif current == HtmlStream.EofChar:
                    self._HtmlTokenizer__state = ParseState.Data
                    self._HtmlTokenizer__text.append("</")
                    self._HtmlTokenizer__stream.unconsume_char()
                else:
                    self._HtmlTokenizer__state = ParseState.BogusComment
                    self._HtmlTokenizer__stream.unconsume_char()
            elif state == ParseState.CdataSection:
                self.parse_c_data()
                self._HtmlTokenizer__state = ParseState.Data
            elif state == ParseState.TagName:
                lower_case_char = stringutil.ascii_lower_case(self._HtmlTokenizer__stream.current_char)
                if lower_case_char in ('\t', '\n', '\f', ' '):
                    self._HtmlTokenizer__state = ParseState.BeforeAttributeName
                elif lower_case_char == '/':
                    self._HtmlTokenizer__state = ParseState.SelfClosingStartTag
                elif lower_case_char == '>':
                    self._HtmlTokenizer__state = ParseState.Data
                    self.emit_tag()
                    return
                elif lower_case_char == HtmlStream.EofChar:
                    self._HtmlTokenizer__state = ParseState.Data
                    self._HtmlTokenizer__stream.unconsume_char()
                else:
                    self._HtmlTokenizer__tag_name.append(HtmlTokenizer.replace_null(lower_case_char))
            elif state == ParseState.BeforeAttributeName:
                lower_case_char = stringutil.ascii_lower_case(self._HtmlTokenizer__stream.current_char)
                if lower_case_char in ('\t', '\n', '\f', ' '):
                    pass
                elif lower_case_char == '/':
                    self._HtmlTokenizer__state = ParseState.SelfClosingStartTag
                elif lower_case_char == '>':
                    self._HtmlTokenizer__state = ParseState.Data
                    self.emit_tag()
                    return
                elif lower_case_char == HtmlStream.EofChar:
                    self._HtmlTokenizer__state = ParseState.Data
                    self._HtmlTokenizer__stream.unconsume_char()
                else:
                    self.create_attribute()
                    self._HtmlTokenizer__attribute_name.append(HtmlTokenizer.replace_null(lower_case_char))
                    self._HtmlTokenizer__state = ParseState.AttributeName
            elif state == ParseState.AttributeName:
                lower_case_char = stringutil.ascii_lower_case(self._HtmlTokenizer__stream.current_char)
                if lower_case_char in ('\t', '\n', '\f', ' '):
                    self._HtmlTokenizer__state = ParseState.AfterAttributeName
                elif lower_case_char == '/':
                    self._HtmlTokenizer__state = ParseState.SelfClosingStartTag
                elif lower_case_char == '=':
                    self._HtmlTokenizer__state = ParseState.BeforeAttributeValue
                elif lower_case_char == '>':
                    self._HtmlTokenizer__state = ParseState.Data
                    self.emit_tag()
                    return
                elif lower_case_char == HtmlStream.EofChar:
                    self._HtmlTokenizer__state = ParseState.Data
                    self._HtmlTokenizer__stream.unconsume_char()
                else:
                    self._HtmlTokenizer__attribute_name.append(HtmlTokenizer.replace_null(lower_case_char))
                    self._HtmlTokenizer__state = ParseState.AttributeName
            elif state == ParseState.AfterAttributeName:
                lower_case_char = stringutil.ascii_lower_case(self._HtmlTokenizer__stream.current_char)
                if lower_case_char in ('\t', '\n', '\f', ' '):
                    pass
                elif lower_case_char == '/':
                    self._HtmlTokenizer__state = ParseState.SelfClosingStartTag
                elif lower_case_char == '=':
                    self._HtmlTokenizer__state = ParseState.BeforeAttributeValue
                elif lower_case_char == '>':
                    self._HtmlTokenizer__state = ParseState.Data
                    self.emit_tag()
                    return
                elif lower_case_char == HtmlStream.EofChar:
                    self._HtmlTokenizer__state = ParseState.Data
                    self._HtmlTokenizer__stream.unconsume_char()
                else:
                    self.create_attribute()
                    self._HtmlTokenizer__attribute_name.append(HtmlTokenizer.replace_null(lower_case_char))
                    self._HtmlTokenizer__state = ParseState.AttributeName
            elif state == ParseState.BeforeAttributeValue:
                current = self._HtmlTokenizer__stream.current_char
                if current in ('\t', '\n', '\f', ' '):
                    pass
                elif current == '"':
                    self._HtmlTokenizer__state = ParseState.AttributeValueDoubleQuoted
                elif current == '&':
                    self._HtmlTokenizer__state = ParseState.AttributeValueUnquoted
                    self._HtmlTokenizer__stream.unconsume_char()
                elif current == "'":
                    self._HtmlTokenizer__state = ParseState.AttributeValueSingleQuoted
                elif current == '>':
                    self._HtmlTokenizer__state = ParseState.Data
                    self.emit_tag()
                    return
                elif current == HtmlStream.EofChar:
                    self._HtmlTokenizer__state = ParseState.Data
                    self._HtmlTokenizer__stream.unconsume_char()
                else:
                    self._HtmlTokenizer__attribute_value.append(HtmlTokenizer.replace_null(current))
                    self._HtmlTokenizer__state = ParseState.AttributeValueUnquoted
            elif state == ParseState.AttributeValueDoubleQuoted:
                current = self._HtmlTokenizer__stream.current_char
                if current == '"':
                    self._HtmlTokenizer__state = ParseState.AfterAttributeValueQuoted
                elif current == '&':
                    self._HtmlTokenizer__attribute_value.append(self.consume_character_reference(True))
                elif current == HtmlStream.EofChar:
                    self._HtmlTokenizer__state = ParseState.Data
                    self._HtmlTokenizer__stream.unconsume_char()
                else:
                    self._HtmlTokenizer__attribute_value.append(HtmlTokenizer.replace_null(current))
            elif state == ParseState.AttributeValueSingleQuoted:
                current = self._HtmlTokenizer__stream.current_char
                if current == "'":
                    self._HtmlTokenizer__state = ParseState.AfterAttributeValueQuoted
                elif current == '&':
                    self._HtmlTokenizer__attribute_value.append(self.consume_character_reference(True))
                elif current == HtmlStream.EofChar:
                    self._HtmlTokenizer__state = ParseState.Data
                    self._HtmlTokenizer__stream.unconsume_char()
                else:
                    self._HtmlTokenizer__attribute_value.append(HtmlTokenizer.replace_null(current))
            elif state == ParseState.AttributeValueUnquoted:
                current = self._HtmlTokenizer__stream.current_char
                if current in ('\t', '\n', '\f', ' '):
                    self._HtmlTokenizer__state = ParseState.BeforeAttributeName
                elif current == '&':
                    self._HtmlTokenizer__attribute_value.append(self.consume_character_reference(True))
                elif current == '>':
                    self._HtmlTokenizer__state = ParseState.Data
                    self.emit_tag()
                    return
                elif current == HtmlStream.EofChar:
                    self._HtmlTokenizer__state = ParseState.Data
                    self._HtmlTokenizer__stream.unconsume_char()
                else:
                    self._HtmlTokenizer__attribute_value.append(HtmlTokenizer.replace_null(current))
            elif state == ParseState.AfterAttributeValueQuoted:
                current = self._HtmlTokenizer__stream.current_char
                if current in ('\t', '\n', '\f', ' '):
                    self._HtmlTokenizer__state = ParseState.BeforeAttributeName
                elif current == '/':
                    self._HtmlTokenizer__state = ParseState.SelfClosingStartTag
                elif current == '>':
                    self._HtmlTokenizer__state = ParseState.Data
                    self.emit_tag()
                    return
                elif current == HtmlStream.EofChar:
                    self._HtmlTokenizer__state = ParseState.Data
                    self._HtmlTokenizer__stream.unconsume_char()
                else:
                    self._HtmlTokenizer__state = ParseState.BeforeAttributeName
                    self._HtmlTokenizer__stream.unconsume_char()
            elif state == ParseState.SelfClosingStartTag:
                current = self._HtmlTokenizer__stream.current_char
                if current == '>':
                    self._HtmlTokenizer__state = ParseState.Data
                    self._HtmlTokenizer__tag_is_self_closing = True
                    self.emit_tag()
                    return
                elif current == HtmlStream.EofChar:
                    self._HtmlTokenizer__state = ParseState.Data
                    self._HtmlTokenizer__stream.unconsume_char()
                else:
                    self._HtmlTokenizer__state = ParseState.BeforeAttributeName
                    self._HtmlTokenizer__stream.unconsume_char()
            elif state == ParseState.Doctype:
                self.emit_token(self.parse_doctype())
                self._HtmlTokenizer__state = ParseState.Data
                return
            elif state == ParseState.Rcdata:
                self.parse_text_area(True)
                self._HtmlTokenizer__state = ParseState.Data
            elif state == ParseState.Plaintext:
                while self._HtmlTokenizer__stream.current_char != HtmlStream.EofChar:
                    self._HtmlTokenizer__text.append(
                        HtmlTokenizer.replace_null(self._HtmlTokenizer__stream.current_char))
                    self._HtmlTokenizer__stream.consume_char()
                self.emit_eof()
                return
            elif state == ParseState.Rawtext:
                self.parse_text_area(False)
                self._HtmlTokenizer__state = ParseState.Data
            elif state == ParseState.ScriptData:
                self.parse_script()
                self._HtmlTokenizer__state = ParseState.Data
            # SQ fix: nothing to do.

            if self._HtmlTokenizer__stream.current_char == HtmlStream.EofChar:
                break

    def parse_c_data(self) -> None:
        while self._HtmlTokenizer__stream.current_char != HtmlStream.EofChar:
            if self._HtmlTokenizer__stream.current_char == ']' and self.try_consume_ordinal("]>"):
                # The end character sequence is read. Parsing of CDATA is finished.
                break

            # NULL characters (U+0000) are not replaced in CDATA sections.
            self._HtmlTokenizer__text.append(self._HtmlTokenizer__stream.current_char)

            self._HtmlTokenizer__stream.consume_char()

        # The end-of-file character will be reprocessed at a higher level.
        if self._HtmlTokenizer__stream.current_char == HtmlStream.EofChar:
            self._HtmlTokenizer__stream.unconsume_char()
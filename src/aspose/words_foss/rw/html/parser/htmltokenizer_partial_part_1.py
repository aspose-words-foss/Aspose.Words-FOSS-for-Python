from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.parser.tokens.htmldoctypetoken import HtmlDoctypeToken
    from aspose.words_foss.rw.html.parser.htmlparseddoctypeid import HtmlParsedDoctypeId
    from aspose.words_foss.rw.html.parser.htmlstream import HtmlStream
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    HtmlDoctypeToken = _lazy_import(globals(), 'HtmlDoctypeToken', 'aspose.words_foss.rw.html.parser.tokens.htmldoctypetoken', 'HtmlDoctypeToken')
    HtmlParsedDoctypeId = _lazy_import(globals(), 'HtmlParsedDoctypeId', 'aspose.words_foss.rw.html.parser.htmlparseddoctypeid', 'HtmlParsedDoctypeId')
    HtmlStream = _lazy_import(globals(), 'HtmlStream', 'aspose.words_foss.rw.html.parser.htmlstream', 'HtmlStream')


class HtmlTokenizer_partial_part_1:
    """Part 1 of HtmlTokenizer: DOCTYPE, script and text-area parsing."""

    @staticmethod
    def is_valid_after_tag_name(c: str) -> bool:
        return (HtmlTokenizer_partial_part_1.is_whitespace(c)
                or (c == '/')
                or (c == '>'))

    @staticmethod
    def is_whitespace(c: str) -> bool:
        # The HTML whitespace characters are listed here: http://www.w3.org/TR/html5/infrastructure.html#space-character
        # The CR character is not included, because it must be removed from the HTML stream during the preprocessing phase.
        return ((c == ' ')
                or (c == '\t')
                or (c == '\n')
                or (c == '\f'))

    def parse_doctype(self) -> HtmlDoctypeToken:
        from aspose.words_foss.rw.html.parser.htmltokenizer import HtmlTokenizer
        DoctypeParseState = HtmlTokenizer.DoctypeParseState
        stream = self._HtmlTokenizer__stream

        name = StringBuilder()
        public_id = None
        system_id = None
        state = DoctypeParseState.BeforeName

        while stream.current_char != HtmlStream.EofChar and stream.current_char != '>':
            c = stream.current_char
            if state == DoctypeParseState.BeforeName:
                if not self.is_whitespace(c):
                    name.append(HtmlTokenizer.replace_null(stringutil.ascii_lower_case(c)))
                    state = DoctypeParseState.Name
            elif state == DoctypeParseState.Name:
                if self.is_whitespace(c):
                    state = DoctypeParseState.AfterName
                else:
                    name.append(HtmlTokenizer.replace_null(stringutil.ascii_lower_case(c)))
            elif state == DoctypeParseState.AfterName:
                if not self.is_whitespace(c):
                    stream.unconsume_char()
                    if self.try_consume_ascii_case_insensitive("PUBLIC"):
                        state = DoctypeParseState.AfterPublicKeyword
                    elif self.try_consume_ascii_case_insensitive("SYSTEM"):
                        state = DoctypeParseState.AfterSystemKeyword
                    else:
                        state = DoctypeParseState.Bogus
            elif state == DoctypeParseState.AfterPublicKeyword:
                parsed_id = self.parse_doctype_id()
                public_id = parsed_id.value
                # There must be a public ID after the PUBLIC keyword.
                if (parsed_id.value is not None) and parsed_id.correct:
                    state = DoctypeParseState.AfterPublicIdentifier
                else:
                    state = DoctypeParseState.Bogus
            elif state == DoctypeParseState.AfterPublicIdentifier:
                parsed_id = self.parse_doctype_id()
                system_id = parsed_id.value
                # There may be no system ID after a public ID.
                if parsed_id.correct:
                    state = DoctypeParseState.AfterSystemIdentifier
                else:
                    state = DoctypeParseState.Bogus
            elif state == DoctypeParseState.AfterSystemKeyword:
                parsed_id = self.parse_doctype_id()
                system_id = parsed_id.value
                # There must be a system ID after the SYSTEM keyword.
                if (parsed_id.value is not None) and parsed_id.correct:
                    state = DoctypeParseState.AfterSystemIdentifier
                else:
                    state = DoctypeParseState.Bogus
            # AfterSystemIdentifier and Bogus only wait for the DOCTYPE tag to be closed,
            # and waiting is performed by the outer loop.

            # Consume next character.
            stream.consume_char()

        if stream.current_char == HtmlStream.EofChar:
            # End of HTML stream is reached before a DOCTYPE tag is ended.
            stream.unconsume_char()
            name_str = name.to_string()
            return HtmlDoctypeToken(name_str, public_id, system_id, True)
        else:
            # The DOCTYPE tag is ended (the '>' character has been consumed).
            tag_closed_prematurely = ((state != DoctypeParseState.Name)
                                      and (state != DoctypeParseState.AfterName)
                                      and (state != DoctypeParseState.AfterPublicIdentifier)
                                      and (state != DoctypeParseState.AfterSystemIdentifier))
            name_str = name.to_string()
            return HtmlDoctypeToken(name_str, public_id, system_id, tag_closed_prematurely)

    def parse_doctype_id(self) -> HtmlParsedDoctypeId:
        from aspose.words_foss.rw.html.parser.htmltokenizer import HtmlTokenizer
        DoctypeIdParseState = HtmlTokenizer.DoctypeIdParseState
        stream = self._HtmlTokenizer__stream

        identifier = None
        state = DoctypeIdParseState.Initial

        while stream.current_char != HtmlStream.EofChar and stream.current_char != '>':
            c = stream.current_char
            if state == DoctypeIdParseState.Initial:
                if not self.is_whitespace(c):
                    if c == '"':
                        identifier = StringBuilder()
                        state = DoctypeIdParseState.DoubleQuoted
                    elif c == "'":
                        identifier = StringBuilder()
                        state = DoctypeIdParseState.SingleQuoted
                    else:
                        stream.unconsume_char()
                        return HtmlParsedDoctypeId(None, False)
            elif state == DoctypeIdParseState.DoubleQuoted:
                if c == '"':
                    return HtmlParsedDoctypeId(identifier.to_string(), True)
                else:
                    identifier.append(HtmlTokenizer.replace_null(c))
            elif state == DoctypeIdParseState.SingleQuoted:
                if c == "'":
                    return HtmlParsedDoctypeId(identifier.to_string(), True)
                else:
                    identifier.append(HtmlTokenizer.replace_null(c))

            stream.consume_char()

        stream.unconsume_char()
        id_string = identifier.to_string() if identifier is not None else None
        end_of_id_is_expected = state == DoctypeIdParseState.Initial
        return HtmlParsedDoctypeId(id_string, end_of_id_is_expected)

    def parse_script(self) -> None:
        from aspose.words_foss.rw.html.parser.htmltokenizer import HtmlTokenizer
        ScriptParseState = HtmlTokenizer.ScriptParseState
        stream = self._HtmlTokenizer__stream
        text = self._HtmlTokenizer__text
        state = ScriptParseState.Data

        # The following two buffers can contain letters only. NULL characters (U+0000) never appear in them.
        end_tag_name = StringBuilder()
        temporary_buffer = StringBuilder()

        most_recent_less_than_sign_bookmark = None

        while stream.current_char != HtmlStream.EofChar or state != ScriptParseState.Data:
            # Remember the position just before the most recent less-than sign.
            # If the less-than sign is the first character of an end tag that closes the SCRIPT area,
            # we will return to the remembered position to reparse the end tag.
            if stream.current_char == '<':
                stream.unconsume_char()
                most_recent_less_than_sign_bookmark = stream.set_bookmark()
                stream.consume_char()

            c = stream.current_char

            if state == ScriptParseState.Data:
                if c == '<':
                    state = ScriptParseState.LessThanSign
                else:
                    text.append(HtmlTokenizer.replace_null(c))
            elif state == ScriptParseState.LessThanSign:
                if c == '/':
                    temporary_buffer.length = 0
                    state = ScriptParseState.EndTagOpen
                elif c == '!':
                    state = ScriptParseState.EscapeStart
                    text.append("<!")
                else:
                    state = ScriptParseState.Data
                    text.append('<')
                    stream.unconsume_char()
            elif state == ScriptParseState.EndTagOpen:
                if stringutil.is_letter(ord(c)):
                    end_tag_name.length = 0
                    end_tag_name.append(stringutil.ascii_lower_case(c))
                    temporary_buffer.length = 0
                    temporary_buffer.append(c)
                    state = ScriptParseState.EndTagName
                else:
                    state = ScriptParseState.Data
                    text.append("</")
                    stream.unconsume_char()
            elif state == ScriptParseState.EndTagName:
                if stringutil.is_letter(ord(c)):
                    # Tag name continues.
                    end_tag_name.append(stringutil.ascii_lower_case(c))
                    temporary_buffer.append(c)
                elif self.is_valid_after_tag_name(c) and self.is_appropriate_end_tag(end_tag_name.to_string()):
                    # Tag name ended. This end tag closes the script area.
                    stream.unconsume_to_bookmark(most_recent_less_than_sign_bookmark)
                    return
                else:
                    # Tag name ended. This is not a valid end tag, or this end tag is valid,
                    # but it does not match the start tag of the script area.
                    text.append("</").append(temporary_buffer.to_string())
                    temporary_buffer.length = 0
                    end_tag_name.length = 0
                    stream.unconsume_char()
                    state = ScriptParseState.Data
            elif state == ScriptParseState.EscapeStart:
                if c == '-':
                    state = ScriptParseState.EscapeStartDash
                    text.append('-')
                else:
                    state = ScriptParseState.Data
                    stream.unconsume_char()
            elif state == ScriptParseState.EscapeStartDash:
                if c == '-':
                    text.append('-')
                    state = ScriptParseState.EscapedDashDash
                else:
                    stream.unconsume_char()
                    state = ScriptParseState.Data
            elif state == ScriptParseState.Escaped:
                if c == '-':
                    state = ScriptParseState.EscapedDash
                    text.append('-')
                elif c == '<':
                    state = ScriptParseState.EscapedLessThanSign
                elif c == HtmlStream.EofChar:
                    stream.unconsume_char()
                    state = ScriptParseState.Data
                else:
                    text.append(HtmlTokenizer.replace_null(c))
            elif state == ScriptParseState.EscapedDash:
                if c == '-':
                    text.append('-')
                    state = ScriptParseState.EscapedDashDash
                elif c == '<':
                    state = ScriptParseState.EscapedLessThanSign
                elif c == HtmlStream.EofChar:
                    stream.unconsume_char()
                    state = ScriptParseState.Data
                else:
                    text.append(HtmlTokenizer.replace_null(c))
                    state = ScriptParseState.Escaped
            elif state == ScriptParseState.EscapedDashDash:
                if c == '-':
                    text.append('-')
                elif c == '<':
                    state = ScriptParseState.EscapedLessThanSign
                elif c == '>':
                    state = ScriptParseState.Data
                    text.append('>')
                elif c == HtmlStream.EofChar:
                    stream.unconsume_char()
                    state = ScriptParseState.Data
                else:
                    state = ScriptParseState.Escaped
                    text.append(HtmlTokenizer.replace_null(c))
            elif state == ScriptParseState.EscapedLessThanSign:
                if stringutil.is_letter(ord(c)):
                    temporary_buffer.length = 0
                    temporary_buffer.append(stringutil.ascii_lower_case(c))
                    text.append('<').append(c)
                    state = ScriptParseState.DoubleEscapeStart
                else:
                    if c == '/':
                        temporary_buffer.length = 0
                        state = ScriptParseState.EscapedEndTagOpen
                    else:
                        text.append('<')
                        stream.unconsume_char()
                        state = ScriptParseState.Escaped
            elif state == ScriptParseState.EscapedEndTagOpen:
                if stringutil.is_letter(ord(c)):
                    self.create_tag(False)
                    end_tag_name.append(stringutil.ascii_lower_case(c))
                    temporary_buffer.append(c)
                    state = ScriptParseState.EscapedEndTagName
                else:
                    text.append("</")
                    stream.unconsume_char()
                    state = ScriptParseState.Escaped
            elif state == ScriptParseState.EscapedEndTagName:
                if stringutil.is_letter(ord(c)):
                    end_tag_name.append(stringutil.ascii_lower_case(c))
                    temporary_buffer.append(c)
                elif self.is_valid_after_tag_name(c) and self.is_appropriate_end_tag(end_tag_name.to_string()):
                    stream.unconsume_to_bookmark(most_recent_less_than_sign_bookmark)
                    return
                else:
                    text.append("</").append(temporary_buffer.to_string())
                    temporary_buffer.length = 0
                    end_tag_name.length = 0
                    stream.unconsume_char()
                    state = ScriptParseState.Escaped
            elif state == ScriptParseState.DoubleEscapeStart:
                if stringutil.is_letter(ord(c)):
                    temporary_buffer.append(stringutil.ascii_lower_case(c))
                    text.append(c)
                elif self.is_valid_after_tag_name(c):
                    text.append(c)
                    if temporary_buffer.to_string() == "script":
                        state = ScriptParseState.DoubleEscaped
                    else:
                        state = ScriptParseState.Escaped
                else:
                    stream.unconsume_char()
                    state = ScriptParseState.Escaped
            elif state == ScriptParseState.DoubleEscaped:
                if c == '-':
                    text.append('-')
                    state = ScriptParseState.DoubleEscapedDash
                elif c == '<':
                    text.append('<')
                    state = ScriptParseState.DoubleEscapedLessThanSign
                elif c == HtmlStream.EofChar:
                    stream.unconsume_char()
                    state = ScriptParseState.Data
                else:
                    text.append(HtmlTokenizer.replace_null(c))
            elif state == ScriptParseState.DoubleEscapedDash:
                if c == '-':
                    text.append('-')
                    state = ScriptParseState.DoubleEscapedDashDash
                elif c == '<':
                    text.append('<')
                    state = ScriptParseState.DoubleEscapedLessThanSign
                elif c == HtmlStream.EofChar:
                    stream.unconsume_char()
                    state = ScriptParseState.Data
                else:
                    text.append(HtmlTokenizer.replace_null(c))
                    state = ScriptParseState.DoubleEscaped
            elif state == ScriptParseState.DoubleEscapedDashDash:
                if c == '-':
                    text.append('-')
                elif c == '<':
                    text.append('<')
                    state = ScriptParseState.DoubleEscapedLessThanSign
                elif c == '>':
                    text.append('>')
                    state = ScriptParseState.Data
                elif c == HtmlStream.EofChar:
                    stream.unconsume_char()
                    state = ScriptParseState.Data
                else:
                    text.append(HtmlTokenizer.replace_null(c))
                    state = ScriptParseState.DoubleEscaped
            elif state == ScriptParseState.DoubleEscapedLessThanSign:
                if c == '/':
                    temporary_buffer.length = 0
                    text.append('/')
                    state = ScriptParseState.DoubleEscapeEnd
                else:
                    stream.unconsume_char()
                    state = ScriptParseState.DoubleEscaped
            elif state == ScriptParseState.DoubleEscapeEnd:
                if stringutil.is_letter(ord(c)):
                    temporary_buffer.append(stringutil.ascii_lower_case(c))
                    text.append(c)
                elif self.is_valid_after_tag_name(c):
                    text.append(c)
                    if temporary_buffer.to_string() == "script":
                        state = ScriptParseState.Escaped
                    else:
                        state = ScriptParseState.DoubleEscaped
                else:
                    stream.unconsume_char()
                    state = ScriptParseState.DoubleEscaped

            stream.consume_char()

        # Unconsume the end-of-file character.
        stream.unconsume_char()

    def parse_text_area(self, resolveCharacterReferences: bool) -> None:
        from aspose.words_foss.rw.html.parser.htmltokenizer import HtmlTokenizer
        TextParseState = HtmlTokenizer.TextParseState
        stream = self._HtmlTokenizer__stream
        text = self._HtmlTokenizer__text
        state = TextParseState.Text

        # The following two buffers can contain letters only. NULL characters (U+0000) never appear in them.
        end_tag_name = StringBuilder()
        temporary_buffer = StringBuilder()

        most_recent_less_than_sign_bookmark = None

        while stream.current_char != HtmlStream.EofChar or state != TextParseState.Text:
            # Remember the position just before the most recent less-than sign.
            # If the less-than sign is the first character of an end tag that closes the text area,
            # we will return to the remembered position to reparse the end tag.
            if stream.current_char == '<':
                stream.unconsume_char()
                most_recent_less_than_sign_bookmark = stream.set_bookmark()
                stream.consume_char()

            c = stream.current_char

            if state == TextParseState.Text:
                if c == '&':
                    if resolveCharacterReferences:
                        text.append(self.consume_character_reference(False))
                    else:
                        text.append('&')
                elif c == '<':
                    state = TextParseState.LessThanSign
                else:
                    text.append(HtmlTokenizer.replace_null(c))
            elif state == TextParseState.LessThanSign:
                if c == '/':
                    temporary_buffer.length = 0
                    state = TextParseState.EndTagOpen
                else:
                    text.append('<')
                    stream.unconsume_char()
                    state = TextParseState.Text
            elif state == TextParseState.EndTagOpen:
                if stringutil.is_letter(ord(c)):
                    end_tag_name.length = 0
                    end_tag_name.append(stringutil.ascii_lower_case(c))
                    temporary_buffer.append(c)
                    state = TextParseState.EndTagName
                else:
                    text.append("</")
                    stream.unconsume_char()
                    state = TextParseState.Text
            elif state == TextParseState.EndTagName:
                if stringutil.is_letter(ord(c)):
                    end_tag_name.append(stringutil.ascii_lower_case(c))
                    temporary_buffer.append(c)
                elif self.is_valid_after_tag_name(c) and self.is_appropriate_end_tag(end_tag_name.to_string()):
                    stream.unconsume_to_bookmark(most_recent_less_than_sign_bookmark)
                    return
                else:
                    text.append("</").append(temporary_buffer.to_string())
                    temporary_buffer.length = 0
                    end_tag_name.length = 0
                    stream.unconsume_char()
                    state = TextParseState.Text

            stream.consume_char()

        # Unconsume the end-of-file character.
        stream.unconsume_char()
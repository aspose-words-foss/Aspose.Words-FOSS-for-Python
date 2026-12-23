from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from dotnet.globalization import CultureInfo
    from aspose.foundation.base import uriutil
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.loading.txtloadoptions import TxtLoadOptions
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')


class TxtParagraph:
    def __init__(self) -> None:
        self.__string_builder: StringBuilder = StringBuilder()
        self.__left_indent: int = 0
        self.__first_line_indent: int = 0
        self.__lines_count: int = 0
        self.__numbering: "TxtNumbering" = None
        self.__is_form_feed: bool = False

    def append_text(self, text: str) -> None:
        if self.__string_builder.length != 0:
            self.__string_builder.append(" ")
        self.__string_builder.append(text)
        self.__lines_count += 1

    @property
    def first_line_indent(self) -> int:
        return self.__first_line_indent

    @first_line_indent.setter
    def first_line_indent(self, value: int) -> None:
        self.__first_line_indent = value

    def get_text(self) -> str:
        return self.__string_builder.to_string()

    @property
    def is_new_section_requested(self) -> bool:
        return self.__is_form_feed

    @is_new_section_requested.setter
    def is_new_section_requested(self, value: bool) -> None:
        self.__is_form_feed = value

    @property
    def left_indent(self) -> int:
        return self.__left_indent

    @left_indent.setter
    def left_indent(self, value: int) -> None:
        self.__left_indent = value

    @property
    def lines_count(self) -> int:
        return self.__lines_count

    @property
    def numbering(self) -> "TxtNumbering":
        return self.__numbering

    @numbering.setter
    def numbering(self, value: "TxtNumbering") -> None:
        self.__numbering = value

    def write(self, builder: DocumentBuilder, options: TxtLoadOptions) -> None:
        text = self.__string_builder.to_string()

        i = 0
        # WORDSNET-25529 Check hyperlink text to store it in model as HyperlinkField.
        if options.detect_hyperlinks:
            uri_index, uri = uriutil.find_uri(text)
            while uri_index != -1:
                # Write text before hyperlink.
                if i < uri_index:
                    plain_text = text[i:uri_index]
                    builder.write(plain_text)

                _, scheme_name = uriutil.find_uri_scheme(uri, 0)
                scheme_name = CultureInfo.invariant_culture.text_info.to_lower(scheme_name)
                # Consider only the following scheme names as hyperlinks.
                if scheme_name == "http" or scheme_name == "https" or scheme_name == "ftp":
                    builder.push_font()
                    builder.font.color = options.hyperlinks_color
                    builder.font.underline = options.hyperlinks_underline
                    builder.insert_hyperlink(uri, uri, False)
                    builder.pop_font()
                else:
                    builder.write(uri)

                i = uri_index + len(uri)
                uri_index, uri = uriutil.find_uri(text, i)

        # Write the rest of remained text.
        if i < len(text):
            plain_text = text if i == 0 else text[i:]
            builder.write(plain_text)

        builder.writeln()
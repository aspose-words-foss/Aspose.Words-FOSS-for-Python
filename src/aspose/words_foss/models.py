"""Data models for DOCX to Markdown conversion."""

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional

from aspose.words_foss.foss_saving import (
    DEFAULT_PARAGRAPH_BREAK,
    FossMarkdownEmptyParagraphExportMode,
    FossMarkdownLineBreakExportMode,
    FossMarkdownExportAsHtml,
    FossMarkdownLinkExportMode,
    FossMarkdownListExportMode,
    FossTableContentAlignment,
    coerce_enum,
)


class HeadingStyle(Enum):
    """Heading export style preference."""

    ATX = "atx"  # # Heading
    SETEXT = "setext"  # Heading\n=======


class FossListMarker(Enum):
    """Bullet list marker style."""

    DASH = "-"
    ASTERISK = "*"
    PLUS = "+"


class CodeBlockStyle(Enum):
    """Code block style preference."""

    FENCED = "fenced"  # ```code```
    INDENTED = "indented"  # 4-space indent


@dataclass
class ConversionOptions:
    """Options for controlling DOCX to Markdown conversion."""

    heading_style: HeadingStyle = HeadingStyle.ATX
    list_marker: FossListMarker = FossListMarker.DASH
    code_block_style: CodeBlockStyle = CodeBlockStyle.FENCED
    export_underline: bool = False
    export_strikethrough: bool = True
    export_headers_footers: bool = False
    preserve_emphasis: bool = True
    table_pipe_style: bool = True
    wrap_width: Optional[int] = None
    escape_special_chars: bool = True
    table_content_alignment: FossTableContentAlignment = FossTableContentAlignment.AUTO
    list_export_mode: FossMarkdownListExportMode = FossMarkdownListExportMode.MARKDOWN_SYNTAX
    link_export_mode: FossMarkdownLinkExportMode = FossMarkdownLinkExportMode.AUTO
    export_as_html: FossMarkdownExportAsHtml = FossMarkdownExportAsHtml.NONE
    empty_paragraph_export_mode: FossMarkdownEmptyParagraphExportMode = (
        FossMarkdownEmptyParagraphExportMode.EMPTY_LINE
    )
    line_break_export_mode: FossMarkdownLineBreakExportMode = FossMarkdownLineBreakExportMode.BACKSLASH
    export_images_as_base64: bool = False
    images_folder: str = ""
    images_folder_alias: str = ""
    paragraph_break: str = DEFAULT_PARAGRAPH_BREAK

    def __post_init__(self) -> None:
        # Accept the legacy lowercase string spellings as well as members.
        for name, enum_cls in (
            ("table_content_alignment", FossTableContentAlignment),
            ("list_export_mode", FossMarkdownListExportMode),
            ("link_export_mode", FossMarkdownLinkExportMode),
            ("export_as_html", FossMarkdownExportAsHtml),
            ("empty_paragraph_export_mode", FossMarkdownEmptyParagraphExportMode),
            ("line_break_export_mode", FossMarkdownLineBreakExportMode),
        ):
            setattr(self, name, coerce_enum(enum_cls, getattr(self, name)))


@dataclass
class RunFormatting:
    """Text run formatting properties."""

    bold: bool = False
    italic: bool = False
    underline: bool = False
    strikethrough: bool = False
    code: bool = False
    superscript: bool = False
    subscript: bool = False


@dataclass
class TableCell:
    """Represents a table cell."""

    text: str
    alignment: str = "left"
    row_span: int = 1
    col_span: int = 1
    formatting: RunFormatting = field(default_factory=RunFormatting)


@dataclass
class TableRow:
    """Represents a table row."""

    cells: list[TableCell] = field(default_factory=list)
    is_header: bool = False


@dataclass
class FossTable:
    """Represents a table structure."""

    rows: list[TableRow] = field(default_factory=list)
    column_alignments: list[str] = field(default_factory=list)

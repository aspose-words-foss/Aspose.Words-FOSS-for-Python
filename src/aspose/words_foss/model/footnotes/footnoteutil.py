from __future__ import annotations
from typing import overload

from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FootnoteType = _lazy_import(globals(), 'FootnoteType', 'aspose.words_foss.model.footnotes.footnotetype', 'FootnoteType')


@overload
def get_footnote_reference_style_identifier(footnote: "Footnote", /) -> StyleIdentifier: ...
@overload
def get_footnote_reference_style_identifier(footnoteType: FootnoteType, /) -> StyleIdentifier: ...
def get_footnote_reference_style_identifier(footnote: "Footnote | FootnoteType", /) -> StyleIdentifier:
    if isinstance(footnote, FootnoteType):
        footnote_type = footnote
    else:
        footnote_type = footnote.footnote_type
    if footnote_type == FootnoteType.Footnote:
        return StyleIdentifier.FootnoteReference
    if footnote_type == FootnoteType.Endnote:
        return StyleIdentifier.EndnoteReference
    raise ArgumentOutOfRangeException()


@overload
def get_footnote_text_style_identifier(footnote: "Footnote", /) -> StyleIdentifier: ...
@overload
def get_footnote_text_style_identifier(footnoteType: FootnoteType, /) -> StyleIdentifier: ...
def get_footnote_text_style_identifier(footnote: "Footnote | FootnoteType", /) -> StyleIdentifier:
    if isinstance(footnote, FootnoteType):
        footnote_type = footnote
    else:
        footnote_type = footnote.footnote_type
    if footnote_type == FootnoteType.Footnote:
        return StyleIdentifier.FootnoteText
    if footnote_type == FootnoteType.Endnote:
        return StyleIdentifier.EndnoteText
    raise ArgumentOutOfRangeException()
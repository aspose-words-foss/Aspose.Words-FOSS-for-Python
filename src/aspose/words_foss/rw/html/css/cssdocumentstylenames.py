from __future__ import annotations
from typing import cast

from aspose.foundation.collections.auto.intlist import IntList
from aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap import StringToIntBidirectionalMap
from aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue import CssIdentifierValue
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
else:
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')

# CSS identifiers that we use are case-insensitive.
__paragraph_style_names_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap(False)
__character_style_names_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap(False)
__character_style_identifiers: IntList = IntList()


def add_map_entry(styleIdentifier: StyleIdentifier, cssIdentifier: str, isCharacterStyle: bool) -> None:
    if isCharacterStyle:
        __character_style_names_map.add_entry(int(styleIdentifier), cssIdentifier)
        __character_style_identifiers.add(int(styleIdentifier))
    else:
        __paragraph_style_names_map.add_entry(int(styleIdentifier), cssIdentifier)


def _static_init() -> None:
    add_map_entry(StyleIdentifier.BalloonText, "balloon-text", False)
    add_map_entry(StyleIdentifier.BodyText, "body-text", False)
    add_map_entry(StyleIdentifier.BodyText2, "body-text2", False)
    add_map_entry(StyleIdentifier.BodyText3, "body-text3", False)
    add_map_entry(StyleIdentifier.BodyText1I, "body-text-first-indent", False)
    add_map_entry(StyleIdentifier.BodyText1I2, "body-text-first-indent2", False)
    add_map_entry(StyleIdentifier.BodyTextInd, "body-text-indent", False)
    add_map_entry(StyleIdentifier.BodyTextInd2, "body-text-indent2", False)
    add_map_entry(StyleIdentifier.BodyTextInd3, "body-text-indent3", False)
    add_map_entry(StyleIdentifier.Closing, "closing", False)
    add_map_entry(StyleIdentifier.CommentSubject, "comment-subject", False)
    add_map_entry(StyleIdentifier.CommentText, "comment-text", False)
    add_map_entry(StyleIdentifier.Date, "date", False)
    add_map_entry(StyleIdentifier.DocumentMap, "document-map", False)
    add_map_entry(StyleIdentifier.EmailSignature, "email-signature", False)
    add_map_entry(StyleIdentifier.EndnoteText, "endnote-text", False)
    add_map_entry(StyleIdentifier.Footer, "footer", False)
    add_map_entry(StyleIdentifier.FootnoteText, "footnote-text", False)
    add_map_entry(StyleIdentifier.Header, "header", False)
    add_map_entry(StyleIdentifier.Heading1, "heading1", False)
    add_map_entry(StyleIdentifier.Heading2, "heading2", False)
    add_map_entry(StyleIdentifier.Heading3, "heading3", False)
    add_map_entry(StyleIdentifier.Heading4, "heading4", False)
    add_map_entry(StyleIdentifier.Heading5, "heading5", False)
    add_map_entry(StyleIdentifier.Heading6, "heading6", False)
    add_map_entry(StyleIdentifier.Heading7, "heading7", False)
    add_map_entry(StyleIdentifier.Heading8, "heading8", False)
    add_map_entry(StyleIdentifier.Heading9, "heading9", False)
    add_map_entry(StyleIdentifier.HtmlAddress, "html-address", False)
    add_map_entry(StyleIdentifier.HtmlPreformatted, "html-preformatted", False)
    add_map_entry(StyleIdentifier.IntenseQuote, "intense-quote", False)
    add_map_entry(StyleIdentifier.Macro, "macro", False)
    add_map_entry(StyleIdentifier.MessageHeader, "message-header", False)
    add_map_entry(StyleIdentifier.NoteHeading, "note-heading", False)
    add_map_entry(StyleIdentifier.PlainText, "plain-text", False)
    add_map_entry(StyleIdentifier.Quote, "quote", False)
    add_map_entry(StyleIdentifier.Salutation, "salutation", False)
    add_map_entry(StyleIdentifier.Signature, "signature", False)
    add_map_entry(StyleIdentifier.Subtitle, "subtitle", False)
    add_map_entry(StyleIdentifier.Title, "title", False)

    add_map_entry(StyleIdentifier.Bibliography, "bibliography", False)
    add_map_entry(StyleIdentifier.BlockText, "block-text", False)
    add_map_entry(StyleIdentifier.Caption, "caption", False)
    add_map_entry(StyleIdentifier.EnvelopeAddress, "envelope-address", False)
    add_map_entry(StyleIdentifier.EnvelopeReturn, "envelope-return", False)
    add_map_entry(StyleIdentifier.Index1, "index1", False)
    add_map_entry(StyleIdentifier.Index2, "index2", False)
    add_map_entry(StyleIdentifier.Index3, "index3", False)
    add_map_entry(StyleIdentifier.Index4, "index4", False)
    add_map_entry(StyleIdentifier.Index5, "index5", False)
    add_map_entry(StyleIdentifier.Index6, "index6", False)
    add_map_entry(StyleIdentifier.Index7, "index7", False)
    add_map_entry(StyleIdentifier.Index8, "index8", False)
    add_map_entry(StyleIdentifier.Index9, "index9", False)
    add_map_entry(StyleIdentifier.IndexHeading, "index-heading", False)
    add_map_entry(StyleIdentifier.List, "list", False)
    add_map_entry(StyleIdentifier.List2, "list2", False)
    add_map_entry(StyleIdentifier.List3, "list3", False)
    add_map_entry(StyleIdentifier.List4, "list4", False)
    add_map_entry(StyleIdentifier.List5, "list5", False)
    add_map_entry(StyleIdentifier.ListBullet, "list-bullet", False)
    add_map_entry(StyleIdentifier.ListBullet2, "list-bullet2", False)
    add_map_entry(StyleIdentifier.ListBullet3, "list-bullet3", False)
    add_map_entry(StyleIdentifier.ListBullet4, "list-bullet4", False)
    add_map_entry(StyleIdentifier.ListBullet5, "list-bullet5", False)
    add_map_entry(StyleIdentifier.ListContinue, "list-continue", False)
    add_map_entry(StyleIdentifier.ListContinue2, "list-continue2", False)
    add_map_entry(StyleIdentifier.ListContinue3, "list-continue3", False)
    add_map_entry(StyleIdentifier.ListContinue4, "list-continue4", False)
    add_map_entry(StyleIdentifier.ListContinue5, "list-continue5", False)
    add_map_entry(StyleIdentifier.ListNumber, "list-number", False)
    add_map_entry(StyleIdentifier.ListNumber2, "list-number2", False)
    add_map_entry(StyleIdentifier.ListNumber3, "list-number3", False)
    add_map_entry(StyleIdentifier.ListNumber4, "list-number4", False)
    add_map_entry(StyleIdentifier.ListNumber5, "list-number5", False)
    add_map_entry(StyleIdentifier.ListParagraph, "list-paragraph", False)
    add_map_entry(StyleIdentifier.NoSpacing, "no-spacing", False)
    add_map_entry(StyleIdentifier.Normal, "normal", False)
    add_map_entry(StyleIdentifier.NormalWeb, "normal-web", False)
    add_map_entry(StyleIdentifier.NormalIndent, "normal-indent", False)
    add_map_entry(StyleIdentifier.TableOfAuthorities, "table-of-authorities", False)
    add_map_entry(StyleIdentifier.TableOfFigures, "table-of-figures", False)
    add_map_entry(StyleIdentifier.ToaHeading, "toa-heading", False)
    add_map_entry(StyleIdentifier.Toc1, "toc1", False)
    add_map_entry(StyleIdentifier.Toc2, "toc2", False)
    add_map_entry(StyleIdentifier.Toc3, "toc3", False)
    add_map_entry(StyleIdentifier.Toc4, "toc4", False)
    add_map_entry(StyleIdentifier.Toc5, "toc5", False)
    add_map_entry(StyleIdentifier.Toc6, "toc6", False)
    add_map_entry(StyleIdentifier.Toc7, "toc7", False)
    add_map_entry(StyleIdentifier.Toc8, "toc8", False)
    add_map_entry(StyleIdentifier.Toc9, "toc9", False)
    add_map_entry(StyleIdentifier.TocHeading, "toc-heading", False)
    add_map_entry(StyleIdentifier.Revision, "revision", False)

    add_map_entry(StyleIdentifier.BookTitle, "book-title", True)
    add_map_entry(StyleIdentifier.CommentReference, "comment-reference", True)
    add_map_entry(StyleIdentifier.Emphasis, "emphasis", True)
    add_map_entry(StyleIdentifier.EndnoteReference, "endnote-reference", True)
    add_map_entry(StyleIdentifier.FollowedHyperlink, "followed-hyperlink", True)
    add_map_entry(StyleIdentifier.FootnoteReference, "footnote-reference", True)
    add_map_entry(StyleIdentifier.Hashtag, "hashtag", True)
    add_map_entry(StyleIdentifier.HtmlAcronym, "html-acronym", True)
    add_map_entry(StyleIdentifier.HtmlCite, "html-cite", True)
    add_map_entry(StyleIdentifier.HtmlCode, "html-code", True)
    add_map_entry(StyleIdentifier.HtmlDefinition, "html-definition", True)
    add_map_entry(StyleIdentifier.HtmlKeyboard, "html-keyboard", True)
    add_map_entry(StyleIdentifier.HtmlSample, "html-sample", True)
    add_map_entry(StyleIdentifier.HtmlTypewriter, "html-typewriter", True)
    add_map_entry(StyleIdentifier.HtmlVariable, "html-variable", True)
    add_map_entry(StyleIdentifier.Hyperlink, "hyperlink", True)
    add_map_entry(StyleIdentifier.IntenseEmphasis, "intense-emphasis", True)
    add_map_entry(StyleIdentifier.IntenseReference, "intense-reference", True)
    add_map_entry(StyleIdentifier.LineNumber, "line-number", True)
    add_map_entry(StyleIdentifier.Mention, "mention", True)
    add_map_entry(StyleIdentifier.PageNumber, "page-number", True)
    add_map_entry(StyleIdentifier.PlaceholderText, "placeholder-text", True)
    add_map_entry(StyleIdentifier.SmartHyperlink, "smart-hyperlink", True)
    add_map_entry(StyleIdentifier.SmartLink, "smart-link", True)
    add_map_entry(StyleIdentifier.Strong, "strong", True)
    add_map_entry(StyleIdentifier.SubtleEmphasis, "subtle-emphasis", True)
    add_map_entry(StyleIdentifier.SubtleReference, "subtle-reference", True)
    add_map_entry(StyleIdentifier.UnresolvedMention, "unresolved-mention", True)


def css_style_name_to_style_identifier(styleNamePropertyValue: CssPropertyValue) -> StyleIdentifier:
    if (styleNamePropertyValue.count == 1 and
            styleNamePropertyValue.first_value.value_type == CssValueType.Identifier):
        cssStyleName: str = cast(CssIdentifierValue, styleNamePropertyValue.first_value).value

        styleIdentifierValue = __paragraph_style_names_map.try_get_value(cssStyleName)
        if not StringToIntBidirectionalMap.is_null_substitute(styleIdentifierValue):
            return StyleIdentifier(styleIdentifierValue)

        styleIdentifierValue = __character_style_names_map.try_get_value(cssStyleName)
        if not StringToIntBidirectionalMap.is_null_substitute(styleIdentifierValue):
            return StyleIdentifier(styleIdentifierValue)

    return StyleIdentifier.Nil


def get_character_style_identifiers() -> list[StyleIdentifier]:
    identifiers: list[StyleIdentifier] = [StyleIdentifier.Nil] * __character_style_identifiers.count
    for i in range(__character_style_identifiers.count):
        identifiers[i] = StyleIdentifier(__character_style_identifiers[i])
    return identifiers


def style_identifier_to_css_style_name(styleIdentifier: StyleIdentifier) -> str:
    identifier = __paragraph_style_names_map.try_get_value(int(styleIdentifier))
    if identifier is None:
        identifier = __character_style_names_map.try_get_value(int(styleIdentifier))
    return identifier


def validate_style_type(styleIdentifier: StyleIdentifier, requestedStyleType: StyleType) -> bool:
    key = int(styleIdentifier)
    if __paragraph_style_names_map.contains_value(key):
        return requestedStyleType == StyleType.Paragraph
    if __character_style_names_map.contains_value(key):
        return requestedStyleType == StyleType.Character
    return False


_static_init()
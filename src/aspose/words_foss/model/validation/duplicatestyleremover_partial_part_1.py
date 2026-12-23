from __future__ import annotations
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.settings.docpr import DocPr
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.styles.style import Style
else:
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')


class DuplicateStyleRemover_partial_part_1:
    @staticmethod
    def can_replace_style(style: Style) -> bool:
        if style.style_identifier != StyleIdentifier.User:
            return False

        # Let's do not remove styles that are linked to system styles. For example, 'Footer Char'. Such character
        # styles have no special style identifier.
        if style.linked_istd != styleindex.Nil:
            linked_style = style.document.styles.get_by_istd(style.linked_istd, False)
            return (linked_style is None) or (linked_style.style_identifier == StyleIdentifier.User)

        return True

    @staticmethod
    def can_replace_with_style(style: Style) -> bool:
        # Let's do not replace custom styles with special styles, e.g. with Heading, CommentReference and so on.
        # Since assignment of some styles may be an indicator of a certain type of a run/paragraph.

        if not DuplicateStyleRemover_partial_part_1.can_replace_with_style_core(style):
            return False

        # Let's exclude styles that are linked to the special styles. For example, 'Footer Char'. Such character
        # styles have no special style identifier.
        if style.linked_istd != styleindex.Nil:
            linked_style = style.document.styles.get_by_istd(style.linked_istd, False)
            return (linked_style is None) or DuplicateStyleRemover_partial_part_1.can_replace_with_style_core(linked_style)

        return True

    @staticmethod
    def can_replace_with_style_core(style: Style) -> bool:
        # Let's do not replace custom styles with special styles, e.g. with Heading, CommentReference and so on.
        # Since assignment of some styles may be an indicator of a certain type of a run/paragraph.
        if style.style_identifier in (
            StyleIdentifier.BookTitle,
            StyleIdentifier.CommentReference,
            StyleIdentifier.Emphasis,
            StyleIdentifier.EndnoteReference,
            StyleIdentifier.FollowedHyperlink,
            StyleIdentifier.FootnoteReference,
            StyleIdentifier.HtmlAcronym,
            StyleIdentifier.HtmlCite,
            StyleIdentifier.HtmlCode,
            StyleIdentifier.HtmlDefinition,
            StyleIdentifier.HtmlKeyboard,
            StyleIdentifier.HtmlSample,
            StyleIdentifier.HtmlTypewriter,
            StyleIdentifier.HtmlVariable,
            StyleIdentifier.Hyperlink,
            StyleIdentifier.IntenseEmphasis,
            StyleIdentifier.IntenseReference,
            StyleIdentifier.LineNumber,
            StyleIdentifier.PageNumber,
            StyleIdentifier.PlaceholderText,
            StyleIdentifier.SubtleEmphasis,
            StyleIdentifier.SubtleReference,
            StyleIdentifier.BalloonText,
            StyleIdentifier.Closing,
            StyleIdentifier.CommentSubject,
            StyleIdentifier.CommentText,
            StyleIdentifier.Date,
            StyleIdentifier.DocumentMap,
            StyleIdentifier.EmailSignature,
            StyleIdentifier.EndnoteText,
            StyleIdentifier.Footer,
            StyleIdentifier.FootnoteText,
            StyleIdentifier.Header,
            StyleIdentifier.Heading1,
            StyleIdentifier.Heading2,
            StyleIdentifier.Heading3,
            StyleIdentifier.Heading4,
            StyleIdentifier.Heading5,
            StyleIdentifier.Heading6,
            StyleIdentifier.Heading7,
            StyleIdentifier.Heading8,
            StyleIdentifier.Heading9,
            StyleIdentifier.HtmlAddress,
            StyleIdentifier.HtmlTopOfForm,
            StyleIdentifier.HtmlBottomOfForm,
            StyleIdentifier.HtmlPreformatted,
            StyleIdentifier.IntenseQuote,
            StyleIdentifier.Macro,
            StyleIdentifier.MessageHeader,
            StyleIdentifier.NoteHeading,
            StyleIdentifier.PlainText,
            StyleIdentifier.Quote,
            StyleIdentifier.Salutation,
            StyleIdentifier.Signature,
            StyleIdentifier.Subtitle,
            StyleIdentifier.Title,
            StyleIdentifier.Bibliography,
            StyleIdentifier.BlockText,
            StyleIdentifier.Caption,
            StyleIdentifier.EnvelopeAddress,
            StyleIdentifier.EnvelopeReturn,
            StyleIdentifier.Index1,
            StyleIdentifier.Index2,
            StyleIdentifier.Index3,
            StyleIdentifier.Index4,
            StyleIdentifier.Index5,
            StyleIdentifier.Index6,
            StyleIdentifier.Index7,
            StyleIdentifier.Index8,
            StyleIdentifier.Index9,
            StyleIdentifier.IndexHeading,
            StyleIdentifier.List,
            StyleIdentifier.List2,
            StyleIdentifier.List3,
            StyleIdentifier.List4,
            StyleIdentifier.List5,
            StyleIdentifier.ListBullet,
            StyleIdentifier.ListBullet2,
            StyleIdentifier.ListBullet3,
            StyleIdentifier.ListBullet4,
            StyleIdentifier.ListBullet5,
            StyleIdentifier.ListContinue,
            StyleIdentifier.ListContinue2,
            StyleIdentifier.ListContinue3,
            StyleIdentifier.ListContinue4,
            StyleIdentifier.ListContinue5,
            StyleIdentifier.ListNumber,
            StyleIdentifier.ListNumber2,
            StyleIdentifier.ListNumber3,
            StyleIdentifier.ListNumber4,
            StyleIdentifier.ListNumber5,
            StyleIdentifier.ListParagraph,
            StyleIdentifier.NoSpacing,
            StyleIdentifier.NormalWeb,
            StyleIdentifier.NormalIndent,
            StyleIdentifier.TableOfAuthorities,
            StyleIdentifier.TableOfFigures,
            StyleIdentifier.ToaHeading,
            StyleIdentifier.Toc1,
            StyleIdentifier.Toc2,
            StyleIdentifier.Toc3,
            StyleIdentifier.Toc4,
            StyleIdentifier.Toc5,
            StyleIdentifier.Toc6,
            StyleIdentifier.Toc7,
            StyleIdentifier.Toc8,
            StyleIdentifier.Toc9,
            StyleIdentifier.TocHeading,
            StyleIdentifier.Revision,
            StyleIdentifier.OutlineList1,
            StyleIdentifier.OutlineList2,
            StyleIdentifier.OutlineList3,
            StyleIdentifier.NoList,
            StyleIdentifier.Nil,
        ):
            return False
        return True

    def on_doc_pr(self, docPr: DocPr) -> None:
        if docPr.ClickTypeParaStyleIstd in self._DuplicateStyleRemover__replacing_style_map:
            docPr.ClickTypeParaStyleIstd = self._DuplicateStyleRemover__replacing_style_map[docPr.ClickTypeParaStyleIstd]

        if docPr.DefaultTableStyleIstd in self._DuplicateStyleRemover__replacing_style_map:
            docPr.DefaultTableStyleIstd = self._DuplicateStyleRemover__replacing_style_map[docPr.DefaultTableStyleIstd]

    def replace_base_linked_and_next_styles(self, doc: DocumentBase) -> None:
        for style in doc.styles:
            if style.linked_istd != styleindex.Nil and style.linked_istd in self._DuplicateStyleRemover__replacing_style_map:
                style.linked_istd = self._DuplicateStyleRemover__replacing_style_map[style.linked_istd]

            if style.based_on_istd != styleindex.Nil and style.based_on_istd in self._DuplicateStyleRemover__replacing_style_map:
                style.based_on_istd = self._DuplicateStyleRemover__replacing_style_map[style.based_on_istd]

            if style.next_istd != styleindex.Nil and style.next_istd in self._DuplicateStyleRemover__replacing_style_map:
                style.next_istd = self._DuplicateStyleRemover__replacing_style_map[style.next_istd]
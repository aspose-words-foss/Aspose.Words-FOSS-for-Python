from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation import _fast_paths
from aspose.words_foss import _builtin_resources
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.foundation.bidi import unicodecharacterdataresolver
    from aspose.foundation.bidi.bidicharactertype import BidiCharacterType
    from aspose.words_foss.model.sections.storytype import StoryType
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    unicodecharacterdataresolver = _lazy_import(globals(), 'unicodecharacterdataresolver', 'aspose.foundation.bidi', 'unicodecharacterdataresolver')
    BidiCharacterType = _lazy_import(globals(), 'BidiCharacterType', 'aspose.foundation.bidi.bidicharactertype', 'BidiCharacterType')
    StoryType = _lazy_import(globals(), 'StoryType', 'aspose.words_foss.model.sections.storytype', 'StoryType')

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.fields.formfields.formfield import FormField
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.text.paragraphformat import ParagraphFormat
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.sections.story import Story
    from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
    from aspose.words_foss.model.text.underline import Underline


class DocumentBuilder_partial_part_3:
    @property
    def at_last_paragraph_of_last_sdt(self) -> bool:
        current_para = self.current_paragraph
        parent_node = current_para.parent_node

        if parent_node.node_type != NodeType.StructuredDocumentTag:
            return False

        if not parent_node.is_last_child:
            return False

        if not current_para.is_last_child:
            return False

        return self.is_at_end_of_paragraph and not self.is_at_end_of_structured_document_tag

    @property
    def bold(self) -> bool:
        return self.font.bold

    @bold.setter
    def bold(self, value: bool) -> None:
        self.font.bold = value

    @property
    def current_node(self) -> Node:
        if self.is_at_end_of_paragraph or self.is_at_end_of_structured_document_tag:
            return None
        return self.cursor

    @property
    def current_parent(self) -> CompositeNode:
        if self.is_at_end_of_paragraph or self.is_at_end_of_structured_document_tag:
            return self.cursor
        return self.cursor.parent_node

    @property
    def current_story(self) -> Story:
        from aspose.words_foss.model.sections.story import Story

        return self.cursor.get_ancestor(Story)

    @property
    def current_structured_document_tag(self) -> StructuredDocumentTag:
        if self.is_at_end_of_structured_document_tag:
            return self.cursor
        return self.cursor.get_ancestor(NodeType.StructuredDocumentTag)

    def ensure_current_run_is_split_by_char_offset(self) -> None:
        from aspose.words_foss.model.text.run import Run

        offset = self._DocumentBuilder__char_offset
        if offset == 0:
            return

        # Reset offset even if the current node cannot be split: to not use the value on cursor change.
        self._DocumentBuilder__char_offset = 0

        run = self.current_node
        if isinstance(run, Run):
            run.split_before(offset)

    def fetch_inherited_run_attr(self, fontAttr: int) -> object:
        # Try to find the value specified in the character style or one of the based on character styles.
        value = self.font.style.get_font_attr(fontAttr, False)
        if value is not None:
            return value

        # Get the value from the paragraph styles or from the default attributes.
        return self.paragraph_format.style.get_font_attr(fontAttr, True)

    @property
    def font(self) -> Font:
        if self._DocumentBuilder__font is None:
            from aspose.words_foss.model.text.font import Font

            self._DocumentBuilder__font = Font(self, self.document)
        return self._DocumentBuilder__font

    @property
    def font_prs(self) -> list[DocumentBuilder.FontPr]:
        if self._DocumentBuilder__font_prs is None:
            self._DocumentBuilder__font_prs = []
        return self._DocumentBuilder__font_prs

    def get_para_pr_copy(self) -> ParaPr:
        return attrcollectionextension.clone(self.para_pr)

    def insert_form_field_node(self, insertBefore: Node) -> FormField:
        from aspose.words_foss.model.fields.formfields.formfield import FormField
        from aspose.words_foss.model.fields.formfields.formfieldpr import FormFieldPr

        form_field = FormField(self._DocumentBuilder__doc, FormFieldPr(), self.get_run_pr_copy())

        parent_node = self.current_parent if insertBefore is None else insertBefore.parent_node

        # Although the actual FormField node is just before the field separator or field end
        # I insert it last as it allows soft refreshable collection of form fields to work properly.
        parent_node.insert_before(form_field, insertBefore)
        return form_field

    def insert_paragraph_as_word(self) -> Paragraph:
        from aspose.words_foss.model.text.paragraph import Paragraph
        from aspose.words_foss.model.document.suspendtrackrevisionsdocument import SuspendTrackRevisionsDocument

        self.ensure_current_run_is_split_by_char_offset()

        # Detect font formatting source.
        cur_node = self.cursor
        cur_para = self.current_paragraph

        if self.is_at_end_of_paragraph:
            font_formatting_source = cur_para.get_last_run()
        else:
            font_formatting_source = cur_node.previous_sibling_of_type(NodeType.Run)

        if font_formatting_source is None and cur_node is cur_para.first_run:
            font_formatting_source = cur_para.first_run

        # Prepare font formatting properties for the new paragraph.
        if font_formatting_source is not None:
            run_pr = attrcollectionextension.clone(font_formatting_source.run_pr)
        else:
            run_pr = attrcollectionextension.clone(cur_para.paragraph_break_run_pr)

        new_para = Paragraph(self._DocumentBuilder__doc, self.get_para_pr_copy(), run_pr)
        cur_para.insert_previous(new_para)

        # Only new paragraph should be marked with insertion revision.
        with SuspendTrackRevisionsDocument(self._DocumentBuilder__doc):
            last_node = None if self.is_at_end_of_paragraph else cur_node
            new_para.insert_after(cur_para.first_child, last_node, new_para.last_child)

        return new_para

    @property
    def is_at_end_of_structured_document_tag(self) -> bool:
        return self._DocumentBuilder__is_at_end_of_structured_document_tag and (
            self.cursor.node_type == NodeType.StructuredDocumentTag
        )

    @property
    def is_at_start_of_paragraph(self) -> bool:
        current_para = self.current_paragraph
        if current_para is None:
            return False

        # Walk all nodes from the start of the paragraph.
        # If we have something other than bookmark, it means we are not at the start of the paragraph.
        node = current_para.first_child
        cursor = self.cursor
        while node is not None and node is not cursor:
            if node.node_type == NodeType.BookmarkStart or node.node_type == NodeType.BookmarkEnd:
                node = node.next_sibling
            else:
                return False
        return True

    def is_need_bidi_explicitly(self, text: str) -> bool:
        from aspose.words_foss.model.validation.complexscriptrunupdater import _utf16_units

        if _fast_paths.ENABLED and _builtin_resources.not_bmp_search(text) is None:
            has_rtl = _builtin_resources.char_search("bidi_rtl")(text) is not None
            has_ltr = _builtin_resources.char_search("bidi_ltr")(text) is not None
            if has_rtl == has_ltr:
                return has_rtl
            is_rtl_run = self.font.bidi
            return not is_rtl_run if has_rtl else is_rtl_run

        is_rtl_run = self.font.bidi

        for c in _utf16_units(text):
            character_type = unicodecharacterdataresolver.get_bidi_character_type(c)
            is_strong_ltr_character = character_type == BidiCharacterType.L
            is_strong_rtl_character = (character_type == BidiCharacterType.R) or (
                character_type == BidiCharacterType.AL
            )
            if (is_rtl_run and is_strong_ltr_character) or (not is_rtl_run and is_strong_rtl_character):
                return True

        return False

    @property
    def italic(self) -> bool:
        return self.font.italic

    @italic.setter
    def italic(self, value: bool) -> None:
        self.font.italic = value

    @property
    def list_format(self) -> 'ListFormat':
        current_para = self.current_paragraph
        return current_para.list_format if current_para is not None else None

    def move_to_document_end(self) -> None:
        self.move_to(-1, StoryType.MainText, -1, -1)

        # WORDSNET-4487 We should not move inside footnotes.
        cur_footnote = self.current_paragraph.get_ancestor(NodeType.Footnote)
        if cur_footnote is not None:
            self.move_to(cur_footnote.parent_paragraph)

    def move_to_paragraph(self, paragraphIndex: int, characterIndex: int) -> None:
        self.move_to(self.current_story, paragraphIndex, characterIndex)

    def move_to_section(self, sectionIndex: int) -> None:
        self.move_to(sectionIndex, StoryType.MainText, 0, 0)

    @property
    def para_pr(self) -> ParaPr:
        current_para = self.current_paragraph
        if current_para is not None:
            return current_para.para_pr

        if self._DocumentBuilder__para_pr is None:
            from aspose.words_foss.model.text.parapr import ParaPr

            self._DocumentBuilder__para_pr = ParaPr()
        return self._DocumentBuilder__para_pr

    @property
    def para_pr_stack(self) -> list[ParaPr]:
        if self._DocumentBuilder__para_pr_stack is None:
            self._DocumentBuilder__para_pr_stack = []
        return self._DocumentBuilder__para_pr_stack

    @property
    def paragraph_format(self) -> ParagraphFormat:
        if self._DocumentBuilder__paragraph_format is None:
            from aspose.words_foss.model.text.paragraphformat import ParagraphFormat

            self._DocumentBuilder__paragraph_format = ParagraphFormat(self, self.document.styles)
        return self._DocumentBuilder__paragraph_format

    def pop_font(self) -> None:
        if len(self.font_prs) > 0:
            font_pr = self.font_prs.pop()
            # Don't request need cloning of these attrs since they are not connected to the model.
            self.set_font(font_pr.run_pr, False)
            current_para = self.current_paragraph
            if current_para is not None:
                current_para.paragraph_break_run_pr = font_pr.para_break_run_pr

    def pop_para_pr(self) -> None:
        if len(self.para_pr_stack) > 0:
            para_pr = self.para_pr_stack.pop()
            current_para = self.current_paragraph
            if current_para is not None:
                current_para.para_pr = para_pr

    def push_font(self) -> None:
        from aspose.words_foss.model.document.documentbuilder import DocumentBuilder

        # WORDSNET-19483 ParagraphBreakRunPr should be considered.
        current_para = self.current_paragraph
        if current_para is not None:
            para_break_run_pr = attrcollectionextension.clone(current_para.paragraph_break_run_pr)
        else:
            para_break_run_pr = self.get_run_pr_copy()

        self.font_prs.append(DocumentBuilder.FontPr(self.get_run_pr_copy(), para_break_run_pr))

    def push_para_pr(self) -> None:
        self.para_pr_stack.append(self.get_para_pr_copy())

    @property
    def reference_node(self) -> Node:
        if self.is_at_end_of_paragraph or self.is_at_end_of_structured_document_tag:
            return None
        return self.cursor

    @property
    def underline(self) -> Underline:
        return self.font.underline

    @underline.setter
    def underline(self, value: Underline) -> None:
        self.font.underline = value


from inspect import getattr_static as _static

DocumentBuilder_partial_part_3.move_to_paragraph = _api.keywords(_static(DocumentBuilder_partial_part_3, 'move_to_paragraph'), False, [['paragraphIndex', 'characterIndex']])
DocumentBuilder_partial_part_3.move_to_section = _api.keywords(_static(DocumentBuilder_partial_part_3, 'move_to_section'), False, [['sectionIndex']])

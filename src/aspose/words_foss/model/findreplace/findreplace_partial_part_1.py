from __future__ import annotations

import unicodedata

from aspose.words_foss.model.formatting.attrcollectionextension import clone
from aspose.words_foss.model.sections.body import Body
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.model.markup.smarttag import SmartTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.foundation.bidi import unicodecharacterdataresolver
    from aspose.foundation.bidi.bidicharactertype import BidiCharacterType
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.findreplace.findreplaceindexer import FindReplaceIndexer
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.nodes.nodeutil import is_inline_level_node
    from aspose.words_foss.model.revisions.revisiontrackingutil import add_delete_revision
    from aspose.words_foss.model.revisions.revisiontrackingutil import add_insert_revision
    from aspose.words_foss.model.document.suspendtrackrevisionsdocument import SuspendTrackRevisionsDocument
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    unicodecharacterdataresolver = _lazy_import(globals(), 'unicodecharacterdataresolver', 'aspose.foundation.bidi', 'unicodecharacterdataresolver')
    BidiCharacterType = _lazy_import(globals(), 'BidiCharacterType', 'aspose.foundation.bidi.bidicharactertype', 'BidiCharacterType')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    FindReplaceIndexer = _lazy_import(globals(), 'FindReplaceIndexer', 'aspose.words_foss.model.findreplace.findreplaceindexer', 'FindReplaceIndexer')
    IInline = _lazy_import(globals(), 'IInline', 'aspose.words_foss.model.text.iinline', 'IInline')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')
    is_inline_level_node = _lazy_import(globals(), 'is_inline_level_node', 'aspose.words_foss.model.nodes.nodeutil', 'is_inline_level_node')
    add_delete_revision = _lazy_import(globals(), 'add_delete_revision', 'aspose.words_foss.model.revisions.revisiontrackingutil', 'add_delete_revision')
    add_insert_revision = _lazy_import(globals(), 'add_insert_revision', 'aspose.words_foss.model.revisions.revisiontrackingutil', 'add_insert_revision')
    SuspendTrackRevisionsDocument = _lazy_import(globals(), 'SuspendTrackRevisionsDocument', 'aspose.words_foss.model.document.suspendtrackrevisionsdocument', 'SuspendTrackRevisionsDocument')


class FindReplace_partial_part_1:
    @staticmethod
    def can_insert_paragraph_break(node: Node) -> bool:
        parent_node = node.parent_node

        while parent_node is not None:
            if parent_node.node_type == NodeType.StructuredDocumentTag:
                sdt = parent_node
                if sdt.level == MarkupLevel.Inline:
                    return False
            parent_node = parent_node.parent_node

        return True

    @staticmethod
    def can_insert_section_break(before: Node) -> bool:
        parent_node = before.parent_node

        while parent_node is not None:
            if parent_node.node_type in (
                NodeType.Cell,
                NodeType.HeaderFooter,
                NodeType.Shape,
                NodeType.GroupShape,
                NodeType.Comment,
                NodeType.StructuredDocumentTag,
            ):
                return False
            parent_node = parent_node.parent_node

        return True

    def delete_paragraph_break(self, node: Node) -> None:
        # We need to get next paragraph and move all child
        current = node

        # Just mark the paragraph as deleted if tracking is on.
        if self._FindReplace__doc.is_track_revisions_enabled:
            # If there is a table after the deleting paragraph, when accepting revisions, MS Word places
            # not deleted text of the paragraph into the table. So, when revision tracking is enabled, the
            # mOptions.SmartParagraphBreakReplacement mode is implicitly used.
            edit_session = self._FindReplace__doc.fetch_document_or_glossary_main().edit_session
            add_delete_revision(current, edit_session)
            return

        # WORDSNET-21329 We introduced a new option that allows to move child nodes into the NextPreOrder paragraph.
        options = self._FindReplace__options
        if options.smart_paragraph_break_replacement:
            next_paragraph = current.next_pre_order_of_type(current.document, NodeType.Paragraph)
        else:
            next_paragraph = node.next_non_annotation_sibling
            if not isinstance(next_paragraph, Paragraph):
                next_paragraph = None

        # See Test18. Word also leaves this paragraph break but reports that replace operation is successful.
        if next_paragraph is None:
            return

        # Move annotations between paragraphs into the second paragraph.
        next_non_annotation = node.next_non_annotation_sibling
        if current.next_sibling is not next_non_annotation:
            next_paragraph.insert_before(
                current.next_sibling,
                next_non_annotation.previous_sibling,
                next_paragraph.first_child,
            )

        # Move child nodes from the current paragraph to the next one.
        next_paragraph.insert_before(current.first_child, None, next_paragraph.first_child)

        current.remove()

    def delete_section_break(self, node: Node) -> None:
        sect_break = node

        cur_sect = sect_break.get_ancestor(NodeType.Section)
        next_sect = cur_sect.next_sibling

        next_sect.body.insert_before(cur_sect.body.first_child, None, next_sect.body.first_child)
        cur_sect.remove()

        # Delete section break paragraph.
        self.delete_paragraph_break(sect_break)

    def delete_text(self, start: int, len: int) -> None:
        # The collection of bound StructuredDocumentTags, whose content will be deleted.
        bound_sdts = HashSetGeneric()

        remains = len
        while remains > 0:
            run = self._FindReplace__indexer.get_node_by_position(start)

            # WORDSNET-24345 Collect affected parent bound StructuredDocumentTags to update them accordingly.
            if self._FindReplace__options.ignore_structured_document_tags:
                sdt = run.get_ancestor(NodeType.StructuredDocumentTag)
                if (sdt is not None) and sdt.xml_mapping.is_mapped:
                    bound_sdts.add(sdt)

            if run.get_text_length() <= remains:
                remains -= run.get_text_length()
                start += run.get_text_length()
                run.text = ""

                parent_smart_tag = run.parent_node
                if not isinstance(parent_smart_tag, SmartTag):
                    parent_smart_tag = None
                run.remove()

                if (parent_smart_tag is not None) and parent_smart_tag.count == 0:
                    parent_smart_tag.remove()
            else:
                if isinstance(run.parent_node, SmartTag):
                    self.expand_smart_tag_to_para(run)

                with SuspendTrackRevisionsDocument(self._FindReplace__doc):
                    new_run = run.split_before(remains)

                # Update modified entry without rebuilding whole index.
                # This greatly increases performance and helps to isolate from callback changes.
                self._FindReplace__indexer.replace(start, start, new_run)
                self._FindReplace__indexer.add(start + remains, run)

                new_run.remove()
                remains = 0

        # WORDSNET-24345 Update bound StructuredDocumentTags by its remained content.
        for bound_sdt in bound_sdts:
            content = bound_sdt.get_text()

            if content == "":
                bound_sdt.remove()
            else:
                bound_sdt.xml_mapping.set_value(content)

    @staticmethod
    def expand_smart_tag_to_para(childSmartTag: Node) -> None:
        while childSmartTag.parent_node.node_type != NodeType.Paragraph:
            smart_tag = childSmartTag.parent_node
            parent_smart_tag = smart_tag.parent_node

            parent_smart_tag.insert_before(smart_tag.first_child, None, smart_tag.next_sibling)
            smart_tag.remove()

    def insert_paragraph_break(self, nodeBefore: Node) -> Node:
        if not self.can_insert_paragraph_break(nodeBefore):
            return nodeBefore

        new_para = Paragraph(
            self._FindReplace__doc,
            clone(self._FindReplace__para_pr),
            clone(self._FindReplace__run_pr),
        )

        node_level = nodeBefore.node_level
        if node_level == NodeLevel.Inline:
            para_after = nodeBefore.parent_paragraph
            para_after.insert_previous(new_para)
            with SuspendTrackRevisionsDocument(self._FindReplace__doc):
                new_para.insert_before(para_after.first_child, nodeBefore.next_sibling, None)
        elif node_level == NodeLevel.Block:
            nodeBefore.insert_next(new_para)
        else:
            # Unexpected node level.
            return nodeBefore

        return new_para

    def insert_section_break(self, node: Node) -> Node:
        if not self.can_insert_section_break(node):
            return node

        new_sect = Section(self._FindReplace__doc)
        new_sect.append_child(Body(self._FindReplace__doc))

        new_para = self.insert_paragraph_break(node)
        # Check new paragraph has been actually inserted.
        if new_para is node:
            return node

        cur_sect = node.get_ancestor(NodeType.Section)

        # WORDSNET-22353 Make Word-like section break insertion.
        new_sect.sect_pr = clone(cur_sect.sect_pr)
        while cur_sect.headers_footers.count > 0:
            new_sect.append_child(cur_sect.headers_footers[0])

        # If we are at the very end of section, then just append a new section.
        if new_para.is_last_child:
            cur_sect.insert_next(new_sect)
            new_sect.body.append_child(new_para)
            return new_para

        # Otherwise, we should leave the rest of the section content (after the
        # new inserted paragraph break) inside the current old section.
        cur_sect.insert_previous(new_sect)
        new_sect.body.insert_before(cur_sect.body.first_child, new_para.next_sibling, None)
        return new_para if new_para.count == 0 else new_para.last_child

    def insert_special_char(self, node: Node, ch: str) -> Node:
        if ch == FindReplaceIndexer.ParagraphBreakChar:
            return self.insert_paragraph_break(node)

        if ch == FindReplaceIndexer.SectionBreakChar:
            return self.insert_section_break(node)

        # Unexpected special character.
        return node

    def insert_text(self, refNode: Node, text: str, pos: int) -> Run:
        run_pr = clone(self._FindReplace__run_pr)

        # WORDSNET-15621 It seems that we need to set BiDi for strong RTL replacement text.
        if self.is_strong_rtl_or_white_spaces(text):
            run_pr.set_attr(fontattr.Bidi, AttrBoolEx.True_)

        # WORDSNET-20007 Preserve existing run on replacement.
        if (refNode.node_type == NodeType.Run) and (refNode is self._FindReplace__root_node):
            with SuspendTrackRevisionsDocument(self._FindReplace__doc):
                prev_run = refNode.insert_previous(refNode.clone(False))
                cur_run = refNode
                cur_run.text = text
                cur_run.run_pr = run_pr

            # We need to manually mark existing run as inserted if tracking is on.
            if self._FindReplace__doc.is_track_revisions_enabled:
                edit_session = self._FindReplace__doc.fetch_document_or_glossary_main().edit_session
                add_insert_revision(cur_run, edit_session)

            # C# Length counts UTF-16 code units, so count the surrogate pairs of the run text twice.
            prev_run_length = len(prev_run.text.encode("utf-16-le", "surrogatepass")) // 2
            prev_run_pos = pos - prev_run_length
            self._FindReplace__indexer.replace(prev_run_pos, prev_run_pos, prev_run)

            return cur_run

        new_run = Run(self._FindReplace__doc, text, run_pr)

        if refNode.node_level == NodeLevel.Inline:
            # Just insert after inline node.
            refNode.insert_next(new_run)
        elif refNode.node_type == NodeType.Paragraph:
            # Insertion after paragraph break means that we need to insert into beginning of next para.
            para = refNode
            next_para = para.next_pre_order_of_type(self._FindReplace__doc, NodeType.Paragraph)
            if next_para is None:
                next_para = para.insert_next(
                    Paragraph(
                        self._FindReplace__doc,
                        clone(self._FindReplace__para_pr),
                        clone(self._FindReplace__run_pr),
                    )
                )

            next_para.insert_before(new_run, next_para.first_child)
        else:
            # Unexpected node type.
            pass

        return new_run

    @staticmethod
    def is_strong_rtl_or_white_spaces(text: str) -> bool:
        has_rtl_char = False

        for c in text:
            if ord(c) > 0xFFFF:
                # Outside the BMP, C# sees two surrogate units: neither is a strong RTL char nor a white space.
                return False

            character_type = unicodecharacterdataresolver.get_bidi_character_type(c)
            is_strong_rtl_character = (character_type == BidiCharacterType.R) or (
                character_type == BidiCharacterType.AL
            )
            has_rtl_char = has_rtl_char or is_strong_rtl_character

            if is_strong_rtl_character:
                continue

            # char.IsWhiteSpace: separators and the control characters \t \n \v \f \r and NEL.
            if unicodedata.category(c) in ("Zs", "Zl", "Zp") or c in "\t\n\v\f\r\x85":
                continue

            return False

        # WORDSNET-16031 Set "BiDi" attribute forcibly, when text of the run contains only RTL chars or
        # RTL chars with spaces.
        return has_rtl_char

    def update_ref_formatting(self, offset: int) -> None:
        self._FindReplace__run_pr.clear()
        self._FindReplace__para_pr.clear()

        node = self._FindReplace__indexer.get_node_by_position(offset)
        inline = node if isinstance(node, IInline) else None
        if inline is not None:
            inline.run_pr_i_inline.expand_to(self._FindReplace__run_pr)
            # WORDSNET-28047 The node might have been removed on previous replacement.
            # In this case we cannot get its parent formatting.
            parent_para = inline.parent_paragraph_i_inline
            if parent_para is not None:
                parent_para.para_pr.expand_to(self._FindReplace__para_pr)
        elif is_inline_level_node(node):
            parent_para = node.get_ancestor(NodeType.Paragraph)
            if parent_para is not None:
                parent_para.paragraph_break_run_pr.expand_to(self._FindReplace__run_pr)
                parent_para.para_pr.expand_to(self._FindReplace__para_pr)
        elif node.node_type == NodeType.Paragraph:
            node.paragraph_break_run_pr.expand_to(self._FindReplace__run_pr)
            node.para_pr.expand_to(self._FindReplace__para_pr)

        # Consider also optional formatting.
        options = self._FindReplace__options
        if options is None:
            return

        if options.apply_run_pr is not None:
            options.apply_run_pr.expand_to(self._FindReplace__run_pr)

            # WORDSNET-25418 Remove theme color, when customer sets only Color,
            # as ThemeColor has precedence over the Color.
            if options.apply_run_pr.contains(fontattr.Color) and not options.apply_run_pr.contains(
                fontattr.ThemeColor
            ):
                self._FindReplace__run_pr.remove(fontattr.ThemeColor)

        if options.apply_para_pr is not None:
            options.apply_para_pr.expand_to(self._FindReplace__para_pr)
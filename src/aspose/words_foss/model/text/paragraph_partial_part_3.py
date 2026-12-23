from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.formatting import revisionattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.model.formatting.htmlblocktype import HtmlBlockType
    from aspose.words_foss.model.formatting.paraprexpandflags import ParaPrExpandFlags
    from aspose.words_foss.model.sections.storytype import StoryType
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    BorderType = _lazy_import(globals(), 'BorderType', 'aspose.words_foss.model.borders.bordertype', 'BorderType')
    HtmlBlockType = _lazy_import(globals(), 'HtmlBlockType', 'aspose.words_foss.model.formatting.htmlblocktype', 'HtmlBlockType')
    ParaPrExpandFlags = _lazy_import(globals(), 'ParaPrExpandFlags', 'aspose.words_foss.model.formatting.paraprexpandflags', 'ParaPrExpandFlags')
    StoryType = _lazy_import(globals(), 'StoryType', 'aspose.words_foss.model.sections.storytype', 'StoryType')

if TYPE_CHECKING:
    from aspose.words_foss.model.text.listformat import ListFormat
    from aspose.words_foss.model.revisions.moverevision.moverevision import MoveRevision
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.tabstop import TabStop


class Paragraph_partial_part_3:
    def expand_para_pr(self, dstParaPr: ParaPr, flags: ParaPrExpandFlags) -> None:
        global_defaults = (flags & ParaPrExpandFlags.GlobalDefaults) != 0
        document_defaults = (flags & ParaPrExpandFlags.DocumentDefaults) != 0
        direct_formatting = (flags & ParaPrExpandFlags.NoDirectFormatting) == 0
        # Reset flag immediately as we need to ignore direct formatting only for this entity.
        flags &= ~ParaPrExpandFlags.NoDirectFormatting

        if document_defaults:
            self.document.styles.default_para_pr.expand_to(dstParaPr, global_defaults)

        if (flags & ParaPrExpandFlags.ExpandTableStyle) != 0:
            # WORDSNET-6467: paragraphs inside a table inherit the table style, so it is expanded too.
            cell = self.parent_cell
            if cell is not None:
                table = cell.parent_table
                if table is not None:
                    from aspose.words_foss.model.styles.tablestyle import TableStyle

                    table_style = table.style
                    if isinstance(table_style, TableStyle):
                        table_style.expand_para_pr(cell, dstParaPr)

        src_para_pr = self._Paragraph__para_pr.get_source_para_pr(flags)

        # Make sure layout knows that paragraph had format revision so that it can be marked in output.
        if (flags & ParaPrExpandFlags.Revised) != 0 and self._Paragraph__para_pr.has_format_revision:
            dstParaPr.format_revision = self._Paragraph__para_pr.format_revision.deep_clone_complex_attr()

        # Expand style formatting
        para_style = self.document.styles.fetch_by_istd(src_para_pr.istd, styleindex.Normal)

        # Global defaults values and defaults values of the document already were expanded.
        para_style_exp_flags = (flags & ~ParaPrExpandFlags.DocumentDefaults) if document_defaults else flags
        para_style_exp_flags = (
            (para_style_exp_flags & ~ParaPrExpandFlags.GlobalDefaults)
            if global_defaults
            else para_style_exp_flags
        )

        para_style.expand_para_pr(dstParaPr, para_style_exp_flags)

        # Style has been expanded into dstParaPr so we have listId defined by style in it.
        # Check if direct formatting defines either different listId or different list level.
        if (dstParaPr.list_id != src_para_pr.list_id) or (dstParaPr.list_level != src_para_pr.list_level):
            # WORDSNET-11291 If srcPara has no list level defined we should inherit it from parent style.
            new_para_pr = src_para_pr
            if not src_para_pr.contains(paraattr.ListLevel) and dstParaPr.contains(paraattr.ListLevel):
                # We should not modify original collection so create new temporary.
                new_para_pr = attrcollectionextension.clone(src_para_pr)
                new_para_pr.set_attr(paraattr.ListLevel, dstParaPr[paraattr.ListLevel])

            self.document.lists.expand_direct_list(new_para_pr, dstParaPr)

        if (flags & ParaPrExpandFlags.ExpandHtmlBlocks) != 0:
            if self._Paragraph__para_pr.contains(paraattr.HtmlBlockId):
                self.document.html_block_collection.expand(
                    self._Paragraph__para_pr, dstParaPr, self.parent_table is None
                )

        # Expand direct formatting
        if direct_formatting:
            src_para_pr.expand_to(dstParaPr)

        src_para_pr.frame_inheritance_hack(dstParaPr)

        # Maybe more complex logic as ListCollection.ExpandDirectList does.
        if src_para_pr.is_explicitly_not_list_item:
            # Do not overwrite direct indent that might be set.
            if not src_para_pr.contains(paraattr.FirstLineIndent):
                dstParaPr.first_line_indent = 0

            if not src_para_pr.contains(paraattr.LeftIndent):
                dstParaPr.left_indent = 0

            # WORDSNET-21040 LeftIndentUnits and FirstLineIndentUnits should be also handled here.
            # Note, we need to remove only inherited values and
            # return zero, if global defaults were requested.
            if not src_para_pr.contains(paraattr.LeftIndentUnits):
                if global_defaults:
                    dstParaPr[paraattr.LeftIndentUnits] = 0
                else:
                    dstParaPr.remove(paraattr.LeftIndentUnits)

            if not src_para_pr.contains(paraattr.FirstLineIndentUnits):
                if global_defaults:
                    dstParaPr[paraattr.FirstLineIndentUnits] = 0
                else:
                    dstParaPr.remove(paraattr.FirstLineIndentUnits)

        # WORDSNET-7115 It seems that Word ignores floating attributes for textboxes.
        if self.is_in_shape:
            dstParaPr.remove_floating_attrs()

        if (flags & ParaPrExpandFlags.RemoveClearTabStops) != 0:
            dstParaPr.remove_clear_tab_stops()

    def get_effective_tab_stops(self) -> list[TabStop]:
        expanded_para_pr = self.get_expanded_para_pr(ParaPrExpandFlags.Normal)

        tab_stop_count = (
            expanded_para_pr.tab_stops.count
            if expanded_para_pr.contains(paraattr.TabStops)
            else 0
        )

        tab_stops = [None] * tab_stop_count
        for i in range(tab_stop_count):
            tab_stops[i] = expanded_para_pr.tab_stops[i].clone()

        return tab_stops

    def get_expanded_para_pr(self, flags: ParaPrExpandFlags) -> ParaPr:
        from aspose.words_foss.model.text.parapr import ParaPr

        dst_para_pr = ParaPr()
        self.expand_para_pr(dst_para_pr, flags)

        # Expand legacy tab stop if requested.
        if (flags & ParaPrExpandFlags.ExpandLegacyTab) != 0:
            from aspose.words_foss.model.validation import legacylistformattingconverter

            legacy_tab_stop = legacylistformattingconverter.calculate_legacy_tab(self)
            if legacy_tab_stop is not None:
                if not dst_para_pr.contains_key(paraattr.TabStops):
                    from aspose.words_foss.model.text.tabstopcollection import TabStopCollection

                    dst_para_pr.set_attr(paraattr.TabStops, TabStopCollection())

                dst_para_pr.tab_stops.add(legacy_tab_stop)

        return dst_para_pr

    @property
    def has_revisions(self) -> bool:
        return (
            self.paragraph_break_run_pr.has_revisions
            or self.para_pr.has_revisions
            or self.para_pr.has_number_revision
        )

    @property
    def html_block_quote_level(self) -> int:
        html_block_collection = self.document.html_block_collection
        html_block = html_block_collection.get_html_block_by_id(self.para_pr.html_block_id)
        level = 0
        while html_block is not None:
            if html_block.html_block_type == HtmlBlockType.BlockQuote:
                level += 1

            html_block = html_block_collection.get_html_block_by_id(html_block.parent_id)

        return level

    def is_conforming_with_next(self) -> bool:
        from aspose.words_foss.model.text.paragraph import Paragraph

        next_node = self.next_non_markup_composite_limited
        if not isinstance(next_node, Paragraph):
            return False

        next_paragraph = next_node
        pf = self.paragraph_format
        pf_next = next_paragraph.paragraph_format

        if pf_next.page_break_before:
            return False

        if next_paragraph.para_pr.html_block_id != self.para_pr.html_block_id:
            return False

        # We ignore (convert to zero) positive first line indent since it does not affect conformity
        # of the paragraphs. But we add negative first line indent (hanging) since MS Word treats
        # it like it affects left indent and therefore affects conformity.
        this_left = pf.left_indent + min(pf.first_line_indent, 0)
        next_left = pf_next.left_indent + min(pf_next.first_line_indent, 0)
        if this_left != next_left:
            return False

        if pf.right_indent != pf_next.right_indent:
            return False

        if not pf.borders[BorderType.Left].equals(pf_next.borders[BorderType.Left]):
            return False

        if not pf.borders[BorderType.Right].equals(pf_next.borders[BorderType.Right]):
            return False

        if not pf.borders[BorderType.Top].equals(pf_next.borders[BorderType.Top]):
            return False

        if not pf.borders[BorderType.Bottom].equals(pf_next.borders[BorderType.Bottom]):
            return False

        if not self.is_same_floating_positioning(next_paragraph):
            return False

        return True

    @property
    def is_end_of_cell(self) -> bool:
        from aspose.words_foss.model.tables.cell import Cell

        parent = self.first_non_markup_parent_node
        return isinstance(parent, Cell) and parent.last_non_markup_composite_descendant is self

    @property
    def is_end_of_header_footer(self) -> bool:
        from aspose.words_foss.model.sections.headerfooter import HeaderFooter

        parent_story = self.parent_story
        return (
            isinstance(parent_story, HeaderFooter)
            and parent_story.last_non_markup_composite_descendant is self
        )

    @property
    def is_end_of_section(self) -> bool:
        parent_story = self.parent_story
        return (
            parent_story is not None
            and parent_story.story_type == StoryType.MainText
            and self is parent_story.last_non_markup_composite_descendant
        )

    @property
    def is_in_main_text_story(self) -> bool:
        parent_story = self.parent_story
        return parent_story is not None and parent_story.story_type == StoryType.MainText

    @property
    def is_in_shape(self) -> bool:
        from aspose.words_foss.model.drawing.shape import Shape

        return isinstance(self.first_non_markup_parent_node, Shape)

    def is_same_floating_positioning(self, rhs: Paragraph) -> bool:
        # In MS Word text frame positioning attributes cannot be inherited from the style,
        # so it is cheaper to compare attributes in ParaPr directly, without looking at ParagraphFormat.
        return self._Paragraph__para_pr.is_same_floating_positioning(rhs.para_pr)

    @property
    def list_format(self) -> ListFormat:
        from aspose.words_foss.model.text.listformat import ListFormat

        if self._Paragraph__list_format is None:
            self._Paragraph__list_format = ListFormat(self, self, self.document.lists)

        return self._Paragraph__list_format

    @property
    def move_from_revision(self) -> MoveRevision:
        return self.paragraph_break_run_pr.move_from_revision

    @move_from_revision.setter
    def move_from_revision(self, value: MoveRevision) -> None:
        self.paragraph_break_run_pr.move_from_revision = value

    @property
    def move_to_revision(self) -> MoveRevision:
        return self.paragraph_break_run_pr.move_to_revision

    @move_to_revision.setter
    def move_to_revision(self, value: MoveRevision) -> None:
        self.paragraph_break_run_pr.move_to_revision = value

    def remove_move_revisions(self) -> None:
        self.paragraph_break_run_pr.remove(revisionattr.MoveFromRevision)
        self.paragraph_break_run_pr.remove(revisionattr.MoveToRevision)
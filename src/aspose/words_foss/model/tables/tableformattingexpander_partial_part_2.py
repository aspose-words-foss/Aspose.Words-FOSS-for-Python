from __future__ import annotations
from aspose.words_foss.model.formatting.attrcollectionextension import clone
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    DocumentVisitor = _lazy_import(globals(), 'DocumentVisitor', 'aspose.words_foss.model.document.documentvisitor', 'DocumentVisitor')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class TableFormattingExpander_partial_part_2:
    def restore_direct_attrs(self) -> None:
        from aspose.words_foss.model.tables.tableformattingexpander import TableFormattingExpander

        for n in self._TableFormattingExpander__affected_nodes:
            node_type = n.node_type
            if node_type == NodeType.Row:
                # WORDSNET-20118 Added Clone() here and below to get unique objects after the first expand/restore.
                row = n
                saved_row_attributes = clone(row.table_pr.sys_direct_attrs)
                # Dmatv: as a side effect of restoring the attributes saved before validator,
                # attributes set during table grid calculation are discarded.
                # The code below works around the issue.

                # Save direct auto-fit attributes, they may have been updated by auto-fit grid calculation in layout.
                direct_auto_fit_row_attrs = self.save_direct_auto_fit_calculated_attrs(
                    row.table_pr,
                    TableFormattingExpander._TableFormattingExpander__auto_fit_grid_calculated_row_attrs,
                )

                row.table_pr = saved_row_attributes

                # Overwrite attributes saved before layout update with the current values.
                TableFormattingExpander.restore_direct_auto_fit_calculated_attrs(
                    row.table_pr,
                    direct_auto_fit_row_attrs,
                    TableFormattingExpander._TableFormattingExpander__auto_fit_grid_calculated_row_attrs,
                )
            elif node_type == NodeType.Cell:
                cell = n
                # Dmatv: as a side effect of restoring the attributes saved before validator,
                # attributes set during table grid calculation are discarded.
                # The code below works around the issue.
                saved_attributes = clone(cell.cell_pr.sys_direct_attrs)

                # Save direct auto-fit attributes, they may have been updated by auto-fit grid calculation in layout.
                direct_auto_fit_attrs = self.save_direct_auto_fit_calculated_attrs(
                    cell.cell_pr,
                    TableFormattingExpander._TableFormattingExpander__auto_fit_grid_calculated_cell_attrs,
                )

                cell.cell_pr = saved_attributes

                # Overwrite attributes saved before layout update with the current values.
                TableFormattingExpander.restore_direct_auto_fit_calculated_attrs(
                    cell.cell_pr,
                    direct_auto_fit_attrs,
                    TableFormattingExpander._TableFormattingExpander__auto_fit_grid_calculated_cell_attrs,
                )
            elif node_type == NodeType.Paragraph:
                n.para_pr = clone(n.para_pr.sys_direct_attrs)
                n.paragraph_break_run_pr = clone(n.paragraph_break_run_pr.sys_direct_attrs)
            elif node_type == NodeType.Run:
                n.run_pr = clone(n.run_pr.sys_direct_attrs)

        self._TableFormattingExpander__affected_nodes.clear()

    def visit_field_end(self, fieldEnd: FieldEnd) -> VisitorAction:
        if fieldEnd.field_type == FieldType.FieldTOC:
            self._TableFormattingExpander__is_in_toc_field = False

        return DocumentVisitor.visit_field_end(self, fieldEnd)

    def visit_field_start(self, fieldStart: FieldStart) -> VisitorAction:
        if fieldStart.field_type == FieldType.FieldTOC:
            self._TableFormattingExpander__is_in_toc_field = True

        return DocumentVisitor.visit_field_start(self, fieldStart)

    def visit_paragraph_start(self, para: Paragraph) -> VisitorAction:
        # I think paragraph formatting from the table style should apply only to the paragraphs
        # that are inside the cell and not to paragraphs that are inside comments or footnotes
        # that might occur in a table.
        if para.first_non_markup_parent_node.node_type != NodeType.Cell:
            return VisitorAction.SkipThisNode

        self.expand_para_pr(para)
        self.expand_paragraph_break_run_pr(para)

        return VisitorAction.Continue
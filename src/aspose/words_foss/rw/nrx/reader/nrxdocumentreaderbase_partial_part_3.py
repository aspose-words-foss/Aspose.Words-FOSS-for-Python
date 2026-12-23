from __future__ import annotations
from aspose.foundation.base import debug
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.model.formatting import cellattr
    from aspose.words_foss.rw.nrx import nrxtableutil
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.formatting import tableattr
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')
    cellattr = _lazy_import(globals(), 'cellattr', 'aspose.words_foss.model.formatting', 'cellattr')
    nrxtableutil = _lazy_import(globals(), 'nrxtableutil', 'aspose.words_foss.rw.nrx', 'nrxtableutil')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')


class NrxDocumentReaderBase_partial_part_3:
    def apply_default_style(self, attrs: AttrCollection, type: StyleType) -> None:
        if type == StyleType.Paragraph:
            key = paraattr.Istd
            style_identifier = StyleIdentifier.Normal
        elif type == StyleType.Table:
            key = tableattr.Istd
            style_identifier = StyleIdentifier.TableNormal
        else:
            raise ArgumentOutOfRangeException("type", type, None)

        if not attrs.contains(key):
            default_style = self.default_styles[int(type)]
            if default_style is not None and default_style.style_identifier != style_identifier:
                attrs.set_attr(key, default_style.istd)

    def detect_toggle_issue(self, run: Run) -> None:
        from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase

        for key in NrxDocumentReaderBase._NrxDocumentReaderBase__toggle_keys:
            styles = run.document.styles

            # Do not update if run contains direct formatting.
            if run.run_pr.contains(key):
                continue

            # Do not update if run has no parent.
            parent_paragraph = run.parent_paragraph
            if parent_paragraph is None:
                continue

            # Do not update if paragraph style missing.
            para_style = styles.get_by_istd(parent_paragraph.para_pr.istd, False)
            if para_style is None:
                continue

            # Do not update if paragraph style has no toggle attribute set.
            para_value = para_style.get_font_attr(key, False)
            if para_value is None:
                continue

            # Check if we in table having other than TableNormal style.
            table = parent_paragraph.parent_table
            can_have_table_style_formatting = (
                table is not None and table.istd != styleindex.TableNormal
            )

            if can_have_table_style_formatting:
                # Do not investigate table style for toggles, just update paragraph style to avoid possible issues.
                self._NrxDocumentReaderBase__toggle_issue_styles.add(para_style.istd)

                char_style = styles.get_by_istd(run.run_pr.istd, False)
                if char_style is None:
                    continue

                char_value = char_style.get_font_attr(key, False)
                if char_value is None:
                    continue

                self._NrxDocumentReaderBase__toggle_issue_styles.add(char_style.istd)
            else:
                # Outside of tables update only if both character and paragraph styles have toggle attribute set.
                char_style = styles.get_by_istd(run.run_pr.istd, False)
                if char_style is None:
                    continue

                char_value = char_style.get_font_attr(key, False)
                if char_value is None:
                    continue

                self._NrxDocumentReaderBase__toggle_issue_styles.add(para_style.istd)
                self._NrxDocumentReaderBase__toggle_issue_styles.add(char_style.istd)

    def fix_missing_table_normal_if_needed(self, table: Table) -> None:
        from aspose.words_foss.model.document.document import Document

        if self.document.styles.contains(StyleIdentifier.TableNormal):
            return

        if table.istd == styleindex.TableNormal:
            # When TableNormal style is missing Word updates table rows with fixed direct padding.
            for row in table.rows:
                row_pr = row.table_pr
                row_pr.set_attr_no_override(tableattr.LeftPadding, 10)
                row_pr.set_attr_no_override(tableattr.RightPadding, 10)
                row_pr.set_attr_no_override(tableattr.TopPadding, 0)
                row_pr.set_attr_no_override(tableattr.BottomPadding, 0)

        # Need to fix indentation only for previous versions (see TestDefect3309_109) or when version is unspecified.
        doc = self.document if isinstance(self.document, Document) else None
        if (
            doc is not None
            and doc.compatibility_options.msw_version < MsWordVersionCore.Word2013
            and table.has_cells
        ):
            self.fix_up_table_indentation(table)

    @staticmethod
    def fix_up_table_indentation(table: Table) -> None:
        from aspose.words_foss.model.styles.stylecollection import StyleCollection
        from aspose.words_foss.model.styles.tablestyle import TableStyle


        # First row may be empty at this code point.
        cell = table.first_row.first_cell
        if cell is None:
            return

        table_pr = table.first_row.table_pr
        styles = table.document.styles
        tbl_style = styles.get_by_istd(table_pr.istd, False)
        if not isinstance(tbl_style, TableStyle):
            tbl_style = None

        has_indentation = table_pr[tableattr.LeftIndent] is not None or (
            tbl_style is not None
            and nrxtableutil.has_attr_in_table_styles(
                cell.document, table_pr, tableattr.LeftIndent
            )
        )

        # Looks like the Word update table indentation only when "TableNormal" style is missing and the indentation
        # is not specified in the hierarchy.
        if has_indentation or styles.contains(StyleIdentifier.TableNormal):
            return

        # WORDSNET-23747 Update table left indentation from cell padding.
        left_padding = int(cell.fetch_cell_attr(cellattr.LeftPadding))
        if left_padding > 0:
            table.left_indent = convertutilcore.twip_to_point(left_padding)

        # Need to remove style if it was added during fetching of padding it may affect reading of other tables.
        if (
            tbl_style is None
            and table_pr.istd <= StyleCollection.MaxFixedIstd
            and styles.get_by_istd(table_pr.istd, False) is not None
        ):
            styles.remove_core(table.style)

        # "TableNormal" should not appear after the indentation fixing.

    def resolve_toggle_issues(self) -> None:
        from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase

        for key in NrxDocumentReaderBase._NrxDocumentReaderBase__toggle_keys:
            for istd in self._NrxDocumentReaderBase__toggle_issue_styles:
                style = self.document.styles.get_by_istd(istd, False)

                NrxDocumentReaderBase.convert_toggles(style, key)

                base_style = style.get_base_style()
                if base_style is not None:
                    NrxDocumentReaderBase.convert_toggles(base_style, key)
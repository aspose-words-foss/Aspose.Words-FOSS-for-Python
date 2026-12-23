from __future__ import annotations
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.formatting import tableattr
    from aspose.words_foss.model.themes import themecolorremover
    from aspose.words_foss.model.themes import themecolorupdater
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.formatting.iparaattrsource import IParaAttrSource
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.styles.style import Style
else:
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    themecolorremover = _lazy_import(globals(), 'themecolorremover', 'aspose.words_foss.model.themes', 'themecolorremover')
    themecolorupdater = _lazy_import(globals(), 'themecolorupdater', 'aspose.words_foss.model.themes', 'themecolorupdater')
    ImportFormatMode = _lazy_import(globals(), 'ImportFormatMode', 'aspose.words_foss.model.importing.importformatmode', 'ImportFormatMode')


class NodeImporter_partial_part_2:
    @staticmethod
    def get_effective_para_indent(para: IParaAttrSource) -> int:

        left_indent = int(para.fetch_para_attr(paraattr.LeftIndent))
        first_line_indent = int(para.fetch_para_attr(paraattr.FirstLineIndent))

        return left_indent + first_line_indent

    def get_non_reusable_list_def_id(self, curPara: Paragraph) -> int:

        if self._NodeImporter__context.import_format_options.use_existing_lists:
            return 9223372036854775807

        from aspose.words_foss.model.importing.nodeimporter import NodeImporter

        prev_para = NodeImporter.get_prev_non_empty_para(curPara)
        if prev_para is not None:
            cur_para_indent = self.get_effective_para_indent(curPara)
            prev_para_indent = self.get_effective_para_indent(prev_para)

            # Word does not reuse list definition of very first list in the
            # importing scope of nodes, when indention of the previous not empty
            # paragraph less then indention of the first list item.
            if prev_para_indent < cur_para_indent:
                return curPara.list_format.list.list_def_id

        return 9223372036854775807

    def import_cell(self, dstNode: Node) -> None:
        if self._NodeImporter__context.import_format_mode == ImportFormatMode.KeepSourceFormatting:
            # Remove all theme attributes of table cell to preserve source formatting
            # and avoid its updating from destination document themes.
            themecolorremover.reset_cell_theme_attrs(dstNode)
        else:
            # Update direct color formatting of table cell using destination document themes.
            themecolorupdater.update(dstNode)

    def import_row(self, dstNode: Node) -> None:
        # Note, that at this point dstNode is the same as srcNode.
        dst_row = dstNode
        table_style = self.import_style(dst_row)
        dst_row.table_pr.set_attr(tableattr.Istd, table_style.istd)

        if self._NodeImporter__context.import_format_mode == ImportFormatMode.KeepSourceFormatting:
            # Reset all theme attributes of table row to preserve source formatting
            # and avoid its updating from destination document themes.
            themecolorremover.reset_row_theme_attrs(dstNode)
        else:
            # Update direct color formatting of table row using destination document themes.
            themecolorupdater.update(dstNode)

    def import_style(self, row: Row) -> Style:
        istd = int(row.table_pr.fetch_attr(tableattr.Istd))

        src_style = self._NodeImporter__context.src_styles.fetch_by_istd(istd, styleindex.TableNormal)
        dst_style = self._NodeImporter__context.dst_styles.import_style(self._NodeImporter__context, src_style)

        return dst_style

    def import_style_use_destination_mode(self, srcAttrs: AttrCollection, dstAttrs: AttrCollection, istdKey: int) -> None:
        context = self._NodeImporter__context
        src_istd = int(srcAttrs.fetch_attr(istdKey))
        src_style = context.src_styles.get_by_istd(src_istd, False)

        if src_style is not None and not styleindex.is_non_modifiable(src_style):
            original_format_mode = context.import_format_mode
            # Force to import with UseDestinationStyles mode.
            # WORDSNET-19268 The new option is introduced that allows to copy styles in KeepSourceFormatting mode.
            # In this case we should not force UseDestinationStyles mode.
            if (context.import_format_mode == ImportFormatMode.KeepSourceFormatting
                    and not context.import_format_options.force_copy_styles):
                context.import_format_mode = ImportFormatMode.UseDestinationStyles

            dst_style = context.dst_styles.import_style(context, src_style)

            # No need to set istd explicitly for Normal as it is topmost base style.
            # WORDSNET-21101 Should check destination style identifier instead of source one.
            if dst_style.style_identifier == StyleIdentifier.Normal:
                dstAttrs.remove(istdKey)
            else:
                dstAttrs.set_attr(istdKey, dst_style.istd)

            context.import_format_mode = original_format_mode
        else:
            # No need to set istd explicitly for non-modifiable styles as they are topmost base styles.
            dstAttrs.remove(istdKey)
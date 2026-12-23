from __future__ import annotations
from typing import overload

from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.importing.importcontext import ImportContext
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.importing.importparaprsaver import ImportParaPrSaver
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.styles.stylecollection import StyleCollection
    from aspose.words_foss.model.markup.sdt.structureddocumenttagtoinlineadapter import StructuredDocumentTagToInlineAdapter
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    SortedIntegerListGeneric = _lazy_import(globals(), 'SortedIntegerListGeneric', 'aspose.foundation.collections.generic.sortedintegerlistgeneric', 'SortedIntegerListGeneric')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    ImportFormatMode = _lazy_import(globals(), 'ImportFormatMode', 'aspose.words_foss.model.importing.importformatmode', 'ImportFormatMode')
    ImportParaPrSaver = _lazy_import(globals(), 'ImportParaPrSaver', 'aspose.words_foss.model.importing.importparaprsaver', 'ImportParaPrSaver')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    StructuredDocumentTagToInlineAdapter = _lazy_import(globals(), 'StructuredDocumentTagToInlineAdapter', 'aspose.words_foss.model.markup.sdt.structureddocumenttagtoinlineadapter', 'StructuredDocumentTagToInlineAdapter')


class NodeImporter_partial_part_4:
    def collect_linked_txbx(self, lnkTxbx: ShapeBase) -> None:

        lnk_txbx_id = lnkTxbx.linked_textbox_id

        if not self._NodeImporter__dml_linked_txbx_by_lnk_id.contains_key(lnk_txbx_id):
            self._NodeImporter__dml_linked_txbx_by_lnk_id[lnk_txbx_id] = SortedIntegerListGeneric()

        self._NodeImporter__dml_linked_txbx_by_lnk_id[lnk_txbx_id][lnkTxbx.linked_textbox_seq] = lnkTxbx

    def collect_text_boxes(self, dstDml: ShapeBase) -> None:

        # Current reading algorithm assigns unique identifiers for textboxes (shape ID and textbox ID),
        # so this method does not implement processing shapes with duplicate identifiers.
        if dstDml.linked_textbox_id > 0:
            self.collect_linked_txbx(dstDml)

        if dstDml.textbox_id > 0:
            self._NodeImporter__dml_txbx_by_txbx_id.add(dstDml.textbox_id, dstDml)

    @staticmethod
    def get_list_id(paraPr: ParaPr, styles: StyleCollection) -> int:
        list_id = paraPr[paraattr.ListId]
        if list_id is not None:
            return list_id

        style = styles.get_by_istd(paraPr.istd, False)
        if style is not None:
            list_id = style.get_para_attr(paraattr.ListId, RevisionsView.Final)
            if list_id is not None:
                return list_id

        return -1

    def import_dml_node(self, srcDml: ShapeBase, dstDml: ShapeBase) -> None:
        dml_type = srcDml.dml_node.dml_node_type

        # Remove FallbackShape to generate it from scratch upon validation.
        # We need this to correctly update linked textboxes in fallback shape.
        # Graphic frame can not be placed as top level element, so does not have fallback shape.
        if (
            (dml_type == DmlNodeType.WordprocessingGroupShape or dml_type == DmlNodeType.WordprocessingShape)
            and dstDml.fallback_shape is not None
        ):
            dstDml.run_pr.alternate_content.fall_back = None

        dst_dml_type = dstDml.dml_node.dml_node_type
        if dst_dml_type == DmlNodeType.WordprocessingShape:
            self.collect_text_boxes(dstDml)
        elif dst_dml_type == DmlNodeType.Chart or dst_dml_type == DmlNodeType.ChartEx:
            chart_space = dstDml.dml_node
            if self._NodeImporter__context.import_format_mode == ImportFormatMode.KeepSourceFormatting:
                if chart_space.theme_override is None and srcDml.document.get_theme_internal() is not None:
                    chart_space.theme_override = srcDml.document.get_theme_internal().create_theme_override()
        # Other Dml nodes do not needed additional processing upon importing. So do nothing.

        # WORDSNET-22479 Resolve theme colors. Actually, this should be done for all colors in shape,
        # but at the moment it is only done for colors of the shape fills.
        # WORDSNET-28610 Added resolving theme colors for shape Outline.
        if self._NodeImporter__is_apply_formatting_difference and dstDml.dml_shape is not None:
            dstDml.dml_shape.fill.resolve_theme_colors(srcDml.document_theme)
            dstDml.dml_shape.outline.resolve_theme_colors(srcDml.document_theme, dstDml.dml_shape.style)

    def import_i_inline(self, srcInline: IInline, dstInline: IInline) -> None:
        # 1. Word imports styles always using UseDestinationMode first,
        # i.e. it does not override existing styles.
        #  a) original attributes.
        src_run_pr = srcInline.run_pr_i_inline
        dst_run_pr = dstInline.run_pr_i_inline
        self.import_style_use_destination_mode(src_run_pr, dst_run_pr, fontattr.Istd)
        #  b) revised attributes.
        if srcInline.run_pr_i_inline.has_format_revision:
            self.import_style_use_destination_mode(
                src_run_pr.format_revision.rev_pr, dst_run_pr.format_revision.rev_pr, fontattr.Istd)

        if self._NodeImporter__is_apply_formatting_difference and self.can_apply_formatting_difference(srcInline):
            self._NodeImporter__formatting_difference_calculator.apply(srcInline, dstInline)

    @overload
    @staticmethod
    def import_list(srcParaPr: ParaPr, dstParaPr: ParaPr, context: ImportContext, /) -> None: ...
    @overload
    @staticmethod
    def import_list(self, srcParaPr: ParaPr, dstParaPr: ParaPr, /) -> None: ...
    @staticmethod
    def import_list(srcParaPr: ParaPr, dstParaPr: ParaPr, context: ImportContext = ..., /) -> None:
        # WORDSNET-27842 Always expand and import listId to direct attributes in Merger.
        if context.import_format_options.is_merger:
            src_list_id = NodeImporter_partial_part_4.get_list_id(srcParaPr, context.src_styles)
            if src_list_id == -1:
                return
        else:
            src_list_id = srcParaPr.list_id

        if src_list_id == 0:
            # WORDSNET-24305 Check that when there is no list defined in direct paragraph's attributes,
            # but its style is numbered, then corresponding style's list level refers to this style.
            # Otherwise, Word does not show numbering at all and thus forced to set numbering properties
            # into the direct paragraph's attributes.
            dst_style = context.dst_styles.get_by_istd(dstParaPr.istd, False)
            if dst_style is not None:
                list_id = dst_style.para_pr.list_id
                dst_list = context.dst_lists.get_list_by_list_id(list_id)
                if dst_list is None:
                    return

                # WORDSNET-25249 Consider inherited listLevel.
                level_obj = dst_style.get_para_attr(paraattr.ListLevel, RevisionsView.Final)
                if level_obj is None:
                    return

                level = level_obj
                list_level = dst_list.get_list_level_override_aware(level)
                linked_style = list_level.linked_style
                if linked_style is None:
                    return

                if linked_style.istd != dst_style.istd:
                    dstParaPr[paraattr.ListId] = list_id
                    dstParaPr[paraattr.ListLevel] = level
            return

        is_same_doc = context.dst_doc is context.src_doc

        dstParaPr[paraattr.ListId] = (
            src_list_id if is_same_doc else context.dst_lists.import_list(context, src_list_id)
        )

        src_list = context.src_lists.get_list_by_list_id(src_list_id)
        if src_list is None:
            return

        # List was imported successfully and neither of the list definitions in the destination were not reused.
        if is_same_doc or context.imported_list_def_ids.contains_key(src_list.list_def_id):
            return

        # Mimic MSW and preserve formatting which implemented in the source definition of the list.
        # Calculate difference between source and destination definitions and apply it for paragraph
        # to complete this task.
        dst_list_level = context.dst_lists.get_direct_list_level(dstParaPr)
        src_list_level = context.src_lists.get_direct_list_level(srcParaPr)
        saver = ImportParaPrSaver(src_list_level.para_pr, dst_list_level.para_pr)

        # Calculate formatting difference.
        src_list_level_para_pr = attrcollectionextension.clone(src_list_level.para_pr)
        src_list_level_para_pr.collapse(dst_list_level.para_pr)

        # Apply formatting to paragraph properties.
        src_list_level_para_pr.expand_to(dstParaPr, saver)

    def import_paragraph(self, srcPara: Paragraph, dstPara: Paragraph) -> None:
        context = self._NodeImporter__context
        if srcPara.is_list_item and context.imported_list_ids.count == 0:
            context.set_non_reusable_list_def_id(self.get_non_reusable_list_def_id(srcPara))

        # Word creates missed BuiltIn styles instead of importing it inside original revisions.
        is_style_in_original_revision = srcPara.para_pr.has_format_revision and srcPara.para_pr.istd != 0
        if is_style_in_original_revision:
            self.create_missing_built_in_paragraph_styles(srcPara)

        # 1. Word imports styles and lists always using UseDestinationMode first,
        # i.e. it does not override existing styles.
        #   a) original attributes.
        src_para_pr = srcPara.para_pr
        dst_para_pr = dstPara.para_pr
        self.import_style_use_destination_mode(src_para_pr, dst_para_pr, paraattr.Istd)
        self.import_list(src_para_pr, dst_para_pr, context)
        #   b) revised attributes.
        if src_para_pr.has_format_revision:
            src_rev_pr = src_para_pr.format_revision.rev_pr
            dst_rev_pr = dst_para_pr.format_revision.rev_pr
            self.import_style_use_destination_mode(src_rev_pr, dst_rev_pr, paraattr.Istd)
            self.import_list(src_rev_pr, dst_rev_pr, context)

        # 2. Deal with ParagraphBreakRunPr.
        #   a) original attributes.
        src_break_run_pr = srcPara.paragraph_break_run_pr
        dst_break_run_pr = dstPara.paragraph_break_run_pr
        self.import_style_use_destination_mode(src_break_run_pr, dst_break_run_pr, fontattr.Istd)
        #   b) revised attributes.
        if src_break_run_pr.has_format_revision:
            src_rev_pr = src_break_run_pr.format_revision.rev_pr
            dst_rev_pr = dst_break_run_pr.format_revision.rev_pr
            self.import_style_use_destination_mode(src_rev_pr, dst_rev_pr, fontattr.Istd)

        # WORDSNET-13302 Word removes paragraph break properties equal to its style
        # properties upon importing with UseDestinationStyles option.
        if context.import_format_mode == ImportFormatMode.UseDestinationStyles:
            dst_break_run_pr.remove_equals(srcPara.paragraph_style.run_pr)

        # WORDSNET-24437 Word always sets direct relative horizontal position into a non-empty Frame.
        if dst_para_pr.has_frame_attributes and not dst_para_pr.has_frame_relative_horizontal_position:
            dst_para_pr[paraattr.FrameRelativeHorizontalPosition] = srcPara.fetch_inherited_para_attr(
                paraattr.FrameRelativeHorizontalPosition, RevisionsView.Original)

        if self._NodeImporter__is_apply_formatting_difference and self.can_apply_formatting_difference(srcPara):
            self._NodeImporter__formatting_difference_calculator.apply(srcPara, dstPara)

    def import_shape_base(self, srcShape: ShapeBase, dstShape: ShapeBase) -> None:
        if srcShape.markup_language == ShapeMarkupLanguage.Dml:
            self.import_dml_node(srcShape, dstShape)
        elif isinstance(srcShape, Shape):
            dst_shape_id = dstShape.id

            if self._NodeImporter__imported_shapes[dst_shape_id] is not None:
                # WORDSNET-6171 Source document has non unique shape Ids.
                # This is not a problem till it's not linked textbox. In this case textbox link can be lost.
                # We should warn customer about this but I'm not sure about runtime warning.
                # WARN. Source document has non unique shape Ids. Textbox links can be lost.
                pass
            else:
                # Collect shapes to update them after import.
                self._NodeImporter__imported_shapes.add(dst_shape_id, dstShape)

        # WORDSNET-23458 Seems Word always makes imported ZOrders greater, than any of the destination ZOrders.
        z_order = dstShape.shape_pr[shapeattr.ZOrder]
        if z_order is not None:
            dstShape.z_order = self.max_dst_z_order + z_order

    def import_structured_document_tag(self, srcSdt: StructuredDocumentTag, dstSdt: StructuredDocumentTag) -> None:
        from aspose.words_foss.model.importing.nodeimporter import NodeImporter

        context = self._NodeImporter__context
        if srcSdt.document is not dstSdt.document:  # we want to try to maintain ids when importing to new document.
            dstSdt.set_id(srcSdt.id)

        if not context.imported_sdt_ids.contains_key(srcSdt.id):
            context.imported_sdt_ids.add(srcSdt.id, dstSdt.id)

        if srcSdt.contents_run_pr.count != 0:  # prevent importing of default styles here.
            self.import_style_use_destination_mode(srcSdt.contents_run_pr, dstSdt.contents_run_pr, fontattr.Istd)

        if srcSdt.end_character_run_pr.count != 0:  # prevent importing of default styles here.
            self.import_style_use_destination_mode(
                srcSdt.end_character_run_pr, dstSdt.end_character_run_pr, fontattr.Istd)

        # WORDSNET-28759 Apply formatting difference to mimic Word.
        src_para = srcSdt.parent_node
        src_para = src_para if isinstance(src_para, Paragraph) else None
        if self._NodeImporter__is_apply_formatting_difference and self.can_apply_formatting_difference(src_para):
            src_inline_adapter = StructuredDocumentTagToInlineAdapter(srcSdt)
            dst_inline_adapter = StructuredDocumentTagToInlineAdapter(dstSdt)
            self._NodeImporter__formatting_difference_calculator.apply(src_inline_adapter, dst_inline_adapter)

        NodeImporter.import_placeholder_if_needed(dstSdt, dstSdt.placeholder)
        self.handle_custom_xml_parts(dstSdt)
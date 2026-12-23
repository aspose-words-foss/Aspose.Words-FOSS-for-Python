from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.tables.table import Table
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.model.document.fixedcommandidentifier import FixedCommandIdentifier
    from aspose.words_foss.model.footnotes.footnoteseparator import FootnoteSeparator
    from aspose.words_foss.model.footnotes.footnoteseparatortype import FootnoteSeparatorType
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.text.specialchar import SpecialChar
    from aspose.words_foss.model.sections.storytype import StoryType
    from aspose.words_foss.model.borders.textureindex import TextureIndex
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    FixedCommandIdentifier = _lazy_import(globals(), 'FixedCommandIdentifier', 'aspose.words_foss.model.document.fixedcommandidentifier', 'FixedCommandIdentifier')
    FootnoteSeparator = _lazy_import(globals(), 'FootnoteSeparator', 'aspose.words_foss.model.footnotes.footnoteseparator', 'FootnoteSeparator')
    FootnoteSeparatorType = _lazy_import(globals(), 'FootnoteSeparatorType', 'aspose.words_foss.model.footnotes.footnoteseparatortype', 'FootnoteSeparatorType')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    SpecialChar = _lazy_import(globals(), 'SpecialChar', 'aspose.words_foss.model.text.specialchar', 'SpecialChar')
    StoryType = _lazy_import(globals(), 'StoryType', 'aspose.words_foss.model.sections.storytype', 'StoryType')
    TextureIndex = _lazy_import(globals(), 'TextureIndex', 'aspose.words_foss.model.borders.textureindex', 'TextureIndex')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')

if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.validation.documentvalidator import DocumentValidator
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.math.officemath import OfficeMath
    from aspose.words_foss.model.drawing.shape import Shape
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag


class DocumentValidator_partial_part_1:
    @property
    def converted_office_math_to_shape(self) -> dict[OfficeMath, Shape]:
        return self._DocumentValidator__office_math_to_shape_converter.converted_office_math_to_shape

    @staticmethod
    def ensure_footnote_separator(doc: DocumentBase, footnoteSeparatorType: FootnoteSeparatorType) -> None:
        if doc.footnote_separators[footnoteSeparatorType] is not None:
            return

        footnote_separator = FootnoteSeparator(doc, footnoteSeparatorType)

        control_char = (
            controlchar.FootnoteContinuationChar
            if (footnoteSeparatorType == FootnoteSeparatorType.FootnoteContinuationSeparator)
            or (footnoteSeparatorType == FootnoteSeparatorType.EndnoteContinuationSeparator)
            else controlchar.FootnoteSeparatorChar
        )

        # The SpaceAfter/LineSpacing values are taken from the Word then it adds the missing footnotes.
        para = footnote_separator.append_child(Paragraph(doc))

        para.para_pr.space_after = 0
        para.para_pr.line_spacing = 240
        para.append_child(SpecialChar(doc, control_char, RunPr()))

        doc.footnote_separators.add(footnote_separator)

    @staticmethod
    def is_inside_empty_table(node: Node) -> bool:
        parent_table = node.parent_node
        return isinstance(parent_table, Table) and (parent_table.rows.count == 0)

    @property
    def ooxml_compliance(self) -> OoxmlComplianceCore:
        return self._DocumentValidator__save_info.ooxml_compliance

    def remove_if_not_in_main_story(self, node: Node) -> bool:
        if self._DocumentValidator__story_type_stack.current != StoryType.MainText:
            node.remove()
            self.warn(
                WarningType.DataLoss,
                WarningSource.Validator,
                warningstrings.DocumentValidatorWrongStory.format(
                    Node.node_type_to_string(node.node_type)
                ),
            )
            return True
        return False

    @staticmethod
    def remove_nil_shading(attrs: AttrCollection, key: int) -> None:
        shading = attrs[key]
        if (shading is not None) and (shading.texture == TextureIndex.TextureNil):
            attrs.remove(key)

    def remove_unused_sdt_placeholders(self, doc: Document) -> None:
        placeholder_manager = doc.sdt_placeholder_manager
        if not placeholder_manager.is_glossary_empty:
            glossary = doc.glossary_document
            if (glossary is not None) and not glossary.sdt_placeholder_manager.is_glossary_empty:
                placeholder_manager.append_placeholder_references(
                    glossary.sdt_placeholder_manager.placeholders_used
                )

            if placeholder_manager.remove_unused_placeholders():
                self.warn(
                    WarningType.DataLoss,
                    WarningSource.Validator,
                    warningstrings.DocumentValidatorSdtPlaceholderUnused,
                )

    @property
    def shape_to_converted_office_math(self) -> dict[ShapeBase, OfficeMath]:
        return self._DocumentValidator__office_math_to_shape_converter.shape_to_converted_office_math

    def validate_customization(self, doc: Document) -> None:
        if doc.allocated_commands is None:
            return

        for command in doc.allocated_commands:
            # None Fci value is not allowed.
            if command.FciBasedOn == FixedCommandIdentifier.None_:
                self.warn(
                    WarningType.DataLoss,
                    WarningSource.Unknown,
                    warningstrings.DocumentValidatorAllocatedCommandInvalid,
                )

                # We cannot simply remove the invalid command, because a toolbar may refer to it.
                # Toolbar customization is read and written only as raw bytes, so the command is
                # changed to "ApplyStyle Normal": style by sti, then the sti of Normal.
                command.FciBasedOn = FixedCommandIdentifier.ApplyStyleName
                command.ArgValue = [0x01, 0x00, 0x00, 0x00, 0x00, 0x00]

    @staticmethod
    def validate_sdt_content(sdt: StructuredDocumentTag) -> None:
        # WORDSNET-23826 If an SDT ends with a table, all the cells of the last row of which are merged
        # vertically, MS Word gives an error when opening the document. Append an empty paragraph then.
        table = sdt.last_child
        if not isinstance(table, Table):
            return

        for cell in table.last_row.cells:
            if cell.cell_format.vertical_merge != CellMerge.Previous:
                return

        sdt.append_child(Paragraph(sdt.document))

    @staticmethod
    def validate_table_vertical_position(table: Table) -> None:
        first_row = table.first_row
        if first_row is None:
            return

        # Check if table is vertically anchored to a paragraph, then this paragraph must exist.
        # If it is not so, then create a new one before the table.
        if first_row.table_pr.relative_vertical_position == RelativeVerticalPosition.Paragraph:
            prev_node = table.previous_non_annotation_sibling
            if (prev_node is not None) and (prev_node.node_type != NodeType.Paragraph):
                paragraph = Paragraph(table.document)
                table.parent_node.insert(paragraph, prev_node, True)
                paragraph.paragraph_break_run_pr.hidden = AttrBoolEx.True_

    def warn(self, type: WarningType, source: WarningSource, description: str) -> None:
        callback = self.warning_callback
        if callback is not None:
            callback.warning(WarningInfo(type, source, description))

    def warn_of_unsupported_by_format(self, warningType: WarningType, description: str) -> None:
        from aspose.words_foss.model.validation.documentvalidator import DocumentValidator

        save_info = self._DocumentValidator__save_info
        format_ = save_info.save_format.name
        if save_info.is_ooxml_format:
            compliance = self.ooxml_compliance
            if compliance == OoxmlComplianceCore.Ecma376:
                format_ = DocumentValidator.Ecma376FormatTitle
            elif compliance == OoxmlComplianceCore.IsoTransitional:
                format_ = "OOXML ISO/IEC 29500 Transitional"
            elif compliance == OoxmlComplianceCore.IsoStrict:
                format_ = "OOXML ISO/IEC 29500 Strict"
            else:
                pass

        self.warn(warningType, WarningSource.Validator, description.format(format_))

    def warn_of_unsupported_setting(self, settingName: str) -> None:
        self.warn_of_unsupported_by_format(
            WarningType.DataLoss,
            warningstrings.NotSupportedSetting.format(settingName),
        )

    def warn_of_unsupported_setting_by_aw(self, settingName: str) -> None:
        self.warn_of_unsupported_by_format(
            WarningType.DataLoss,
            warningstrings.NotSupportedSettingByAw.format(settingName),
        )

    @property
    def warning_callback(self) -> IWarningCallback:
        return self._DocumentValidator__save_info.Document.warning_callback
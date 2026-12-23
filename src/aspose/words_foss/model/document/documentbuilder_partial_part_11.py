from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from dotnet.drawing import Size
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import InvalidOperationException
    from dotnet.exceptions import NotImplementedException
    from dotnet.globalization import NumberFormatting
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.groupshape import GroupShape
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.document.suspendmappedcustomxmlupdatedocument import SuspendMappedCustomXmlUpdateDocument
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    Size = _lazy_import(globals(), 'Size', 'dotnet.drawing', 'Size')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    GroupShape = _lazy_import(globals(), 'GroupShape', 'aspose.words_foss.model.drawing.groupshape', 'GroupShape')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    SuspendMappedCustomXmlUpdateDocument = _lazy_import(globals(), 'SuspendMappedCustomXmlUpdateDocument', 'aspose.words_foss.model.document.suspendmappedcustomxmlupdatedocument', 'SuspendMappedCustomXmlUpdateDocument')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field


class DocumentBuilder_partial_part_11:

    @overload
    def insert_group_shape(self, *shapes: ShapeBase) -> GroupShape: ...

    @overload
    def insert_group_shape(self, left: float, top: float, width: float, height: float, /, *shapes: ShapeBase) -> GroupShape: ...

    def insert_group_shape(self, *shapes: ShapeBase | float) -> GroupShape:
        from aspose.words_foss.model.document.documentbuilder import DocumentBuilder

        if shapes and isinstance(shapes[0], (int, float)):
            # Overload with explicit bounds: left, top, width, height, then the shapes.
            left = shapes[0]
            top = shapes[1]
            width = shapes[2]
            height = shapes[3]
            shapes = shapes[4:]
        else:
            # Overload taking only shapes: compute the bounds of the group.
            if len(shapes) == 0 or shapes[0] is None:
                raise ArgumentException("The shapes parameter shall contain at least one shape.")
            markup_language = shapes[0].markup_language
            left_min = shapes[0].left
            left_max = left_min
            top_min = shapes[0].top
            top_max = top_min
            width = shapes[0].width
            height = shapes[0].height
            for shape in shapes:
                if shape.markup_language != markup_language:
                    raise ArgumentException("VML and DML shapes cannot be grouped together.")

                if shape.left > left_max:
                    left_max = shape.left
                    width = shape.width

                if shape.left < left_min:
                    left_min = shape.left

                if shape.top > top_max:
                    top_max = shape.top
                    height = shape.height

                if shape.top < top_min:
                    top_min = shape.top

            left = left_min
            top = top_min
            width = width + left_max - left_min
            height = height + top_max - top_min

        if len(shapes) == 0 or shapes[0] is None:
            raise ArgumentException("The shapes parameter shall contain at least one shape.")

        markup_language = shapes[0].markup_language
        for shape in shapes:
            if shape.markup_language != markup_language:
                raise ArgumentException("VML and DML shapes cannot be grouped together.")
            if not shape.is_top_level:
                raise ArgumentException("Only top-level shapes can be grouped.")

        group = GroupShape(self.document, markup_language)
        group.left = left
        group.top = top
        group.width = width
        group.height = height

        if markup_language == ShapeMarkupLanguage.Dml:
            DocumentBuilder.create_dml_group_shape(group, DmlNodeType.WordprocessingGroupShape)
            DocumentBuilder.update_transforms(group, None)

            group.graphic_data.set_width_core(width, False)
            group.graphic_data.set_height_core(height, False)
        else:
            group.graphic_data.name = "Group " + NumberFormatting.int32(group.id)
            group.set_coord_size_safe(
                Size(convertutilcore.point_to_twip(width), convertutilcore.point_to_twip(height)))

        for shape in shapes:
            if shape.wrap_type != WrapType.None_:
                shape.wrap_type = WrapType.None_
            if markup_language == ShapeMarkupLanguage.Dml:
                if shape.node_type == NodeType.GroupShape:
                    DocumentBuilder.create_dml_group_shape(shape, DmlNodeType.GroupShape)

                DocumentBuilder.update_transforms(shape, group)

            group.append_child(shape)

            if markup_language == ShapeMarkupLanguage.Dml:
                # Coordinates of child shapes should be in EMUs: copy from the transform.
                transform = shape.dml_node.transform
                shape.graphic_data.set_width_core(transform.width, False)
                shape.graphic_data.set_height_core(transform.height, False)
                shape.left = transform.x
                shape.top = transform.y
            else:
                shape.graphic_data.set_width_core(convertutilcore.point_to_twip(shape.width), False)
                shape.graphic_data.set_height_core(convertutilcore.point_to_twip(shape.height), False)
                shape.left = convertutilcore.point_to_twip(shape.left)
                shape.top = convertutilcore.point_to_twip(shape.top)

        self.insert_node(group)

        return group

    def insert_structured_document_tag(self, type: SdtType) -> StructuredDocumentTag:
        if type in (SdtType.PlainText, SdtType.RichText, SdtType.Checkbox, SdtType.DropDownList,
                    SdtType.ComboBox, SdtType.Picture, SdtType.Date):
            return self.insert_structured_document_tag_core(type)

        # RepeatingSection cannot be inserted at cursor.
        if type in (SdtType.RepeatingSection, SdtType.RepeatingSectionItem):
            raise InvalidOperationException(
                "Repeating section controls can only be inserted around entire paragraphs or rows.")

        # Postpone insertion of SDT types that are not present in MS Word UI.
        raise NotImplementedException("Structured document tag of given type cannot be inserted.")

    def insert_structured_document_tag_core(self, type: SdtType) -> StructuredDocumentTag:
        # Case when SDT insertion at document end while document end is inside existing SDT.
        if (self.current_structured_document_tag is not None
                and not self.is_at_end_of_structured_document_tag
                and self.current_paragraph.is_last_child
                and self.current_structured_document_tag.get_child_nodes(NodeType.Any, False).count == 1):
            # MS Word changes existing SDT markup level to inline and inserts new SDT at inline level as well.
            para = self.current_paragraph
            sdt = self.current_structured_document_tag
            with SuspendMappedCustomXmlUpdateDocument(self._DocumentBuilder__doc):
                para.remove()
                sdt.parent_node.insert_before(para, sdt)
                sdt.remove()
                sdt.set_level(MarkupLevel.Inline)
                while para.has_child_nodes:
                    sdt.append_child(para.first_child)
                para.append_child(sdt)

            new_sdt = StructuredDocumentTag(self._DocumentBuilder__doc, type, MarkupLevel.Inline)
            para.append_child(new_sdt)

            self.move_to(new_sdt)

            return new_sdt

        # Case when SDT is inserted at end of existing SDT.
        if (self.current_structured_document_tag is not None
                and not self.is_at_end_of_paragraph
                and self.is_at_end_of_structured_document_tag):
            # Insert block level SDT after existing SDT.
            new_sdt = StructuredDocumentTag(self._DocumentBuilder__doc, type, MarkupLevel.Block)

            last_para = self.current_structured_document_tag.get_child(NodeType.Paragraph, -1, True)
            if last_para is not None:
                last_para.para_pr.expand_to(new_sdt.first_child.para_pr)

            self._DocumentBuilder__run_pr.expand_to(new_sdt.contents_run_pr)

            # We might get mapping update here.
            self.insert_node(new_sdt)

            return new_sdt

        # Case when SDT is inserted at the end of empty paragraph.
        if self.is_at_end_of_paragraph and self.current_paragraph.is_empty_or_contains_only_cross_annotation:
            # Insert block level SDT that surrounds current paragraph.
            new_sdt = StructuredDocumentTag(self._DocumentBuilder__doc, type, MarkupLevel.Block)
            new_sdt.is_showing_placeholder_text = True
            self.para_pr.expand_to(new_sdt.first_child.para_pr)

            self.current_paragraph.insert_previous(new_sdt)

            # Surround current paragraph by newly created block level SDT.
            curr_paragraph_backup = self.current_paragraph
            self.move_to(new_sdt.first_child)
            curr_paragraph_backup.remove()

            return new_sdt
        else:
            # Otherwise insert inline level SDT.
            new_sdt = StructuredDocumentTag(self._DocumentBuilder__doc, type, MarkupLevel.Inline)
            new_sdt.is_showing_placeholder_text = True

            self._DocumentBuilder__run_pr.expand_to(new_sdt.contents_run_pr)

            # Word copies formatting to SDT content in case of CheckBox SDT.
            if type == SdtType.Checkbox:
                self._DocumentBuilder__run_pr.expand_to(new_sdt.first_child.run_pr)

            self.insert_node(new_sdt)

            return new_sdt

    def insert_table_of_contents(self, switches: str) -> "Field":
        if not stringutil.has_chars(switches):
            raise ArgumentException("switches is required.")

        return self.insert_field("TOC " + switches, "")

    @property
    def is_in_group_shape(self) -> bool:
        return (not self.is_at_end_of_paragraph) and (
            self.current_node.parent_node.node_type == NodeType.GroupShape)


from inspect import getattr_static as _static

DocumentBuilder_partial_part_11.insert_group_shape = _api.keywords(_static(DocumentBuilder_partial_part_11, 'insert_group_shape'), False, [[], ['left', 'top', 'width', 'height']])

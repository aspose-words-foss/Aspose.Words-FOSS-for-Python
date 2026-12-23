from __future__ import annotations
from aspose.words_foss.model.text.controlchar import Tab
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.formatting.revisionattr import NumberRevision
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss.model.markup.smarttag import SmartTag
from aspose.words_foss.model.document.warningstrings import EmbeddedOleWithoutData, InvalidNumberRevision
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import paraattr
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.groupshape import GroupShape
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.settings.mswordversion import MsWordVersion
    from aspose.words_foss.model.math.officemathutil import OfficeMathUtil
    from aspose.words_foss.model.drawing.ole.core.oleobjecttype import OleObjectType
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    ListLevel = _lazy_import(globals(), 'ListLevel', 'aspose.words_foss.model.lists.listlevel', 'ListLevel')
    MsWordVersion = _lazy_import(globals(), 'MsWordVersion', 'aspose.words_foss.model.settings.mswordversion', 'MsWordVersion')
    OfficeMathUtil = _lazy_import(globals(), 'OfficeMathUtil', 'aspose.words_foss.model.math.officemathutil', 'OfficeMathUtil')
    OleObjectType = _lazy_import(globals(), 'OleObjectType', 'aspose.words_foss.model.drawing.ole.core.oleobjecttype', 'OleObjectType')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')


class DocumentPostLoader_partial_part_3:

    def convert_ole_object_without_data_into_image(self, shape: Shape) -> None:
        # WORDSNET-21788 Avoid caching OLE package while calculating OLE object type.
        if not shape.is_ole:
            return

        embedded_object = shape.ole_format.embedded_object
        if embedded_object is not None and not embedded_object.is_empty:
            return

        ole_object_type = shape.ole_object_type
        if ole_object_type in (OleObjectType.Embedded, OleObjectType.Control):
            # WORDSNET-3466 There is an embedded OLE object in the document but it has no data.
            # We fix it by turning the object into a simple image.
            # This is what MS Word does when working with WordML anyway.
            self.warn_unexpected(EmbeddedOleWithoutData)
            shape.ole_format.embedded_object = None
            shape.set_shape_type(ShapeType.Image)
        elif ole_object_type == OleObjectType.Linked:
            # Do nothing.
            pass
        else:
            raise InvalidOperationException("Unexpected OLE object type.")

    @staticmethod
    def is_accepted_or_dead_number_revision(para: Paragraph) -> bool:
        number_revision = para.para_pr.number_revision
        if number_revision is not None:
            # An old formatting revision that remains after changes were accepted.
            is_dead = not number_revision.is_insertion and not number_revision.was_numbered
            if is_dead:
                return True

            # List formatting accepted on a paragraph.
            is_accepted = (not number_revision.is_insertion
                           and number_revision.was_numbered
                           and para.is_list_item)
            if is_accepted:
                return True

            # WORDSNET-5720 Another variation of "dead" revision.
            is_zombie = (number_revision.is_insertion
                         and not number_revision.was_numbered
                         and not para.is_list_item)
            if is_zombie:
                return True
        return False

    @staticmethod
    def untangle_smart_tag(smartTag: SmartTag) -> None:
        # MS Word writes nested smart tags that start at the same character position
        # in random order. Untangle some well-known smart tags.
        tag_child = smartTag.first_child
        if isinstance(tag_child, SmartTag):
            child_smart_tag = tag_child
            if child_smart_tag.element in ("address", "PersonName", "place"):
                smartTag.swap(child_smart_tag)

    def visit_document_end(self, doc: Document) -> VisitorAction:
        self.document_end_core()

        if self._DocumentPostLoader__load_options.is_loading_blank_document:
            pass
        else:
            self.visit_non_blank_document_end(doc)

        # This call need for the case when tracked within progress nodes count is zero.
        if self._DocumentPostLoader__progress_processor is not None:
            self._DocumentPostLoader__progress_processor.execute(True)

        return VisitorAction.Continue

    def visit_group_shape_start(self, shape: GroupShape) -> VisitorAction:
        # Update size from relative just after loading document into the model,
        # this makes values of Width and Height of shapes to be up to date.
        shape.update_size_and_position_from_relative()

        if shape.markup_language == ShapeMarkupLanguage.Dml:
            return self.visit_drawing_ml_start(shape)

        return VisitorAction.Continue

    def visit_non_blank_document_end(self, doc: Document) -> None:
        # WORDSNET-16638 Problematic document contains fields without ends nodes.
        # Remove or repair such fields to fix the problem.
        self.resolve_invalid_field_parts(doc)

    def visit_paragraph_start(self, para: Paragraph) -> VisitorAction:
        from aspose.words_foss.model.validation.documentpostloader import DocumentPostLoader

        para_pr = para.para_pr

        if self.is_accepted_or_dead_number_revision(para):
            self.warn_unexpected(InvalidNumberRevision)
            para_pr.remove(NumberRevision)

        style = para.document.styles.get_by_istd(para_pr.istd, False)
        if style is not None:
            DocumentPostLoader.validate_paragraph_style(style, para)

        if self._DocumentPostLoader__load_options.update_character_units:
            self._DocumentPostLoader__unit_converter.visit_paragraph_start(para)

        # WORDSNET-11324 List level exceed maximum allowed.
        if para.para_pr.list_level > ListLevel.MaxLevels:
            para.para_pr.set_attr(paraattr.ListId, 0)
            para.para_pr.set_attr(paraattr.ListLevel, 12)

            # Word shows the document differently depending on application version.
            if self._DocumentPostLoader__load_options.msw_version <= MsWordVersion.Word2013:
                para.insert_before(Run(para.document, Tab), para.first_child)

        if self._DocumentPostLoader__progress_processor is not None:
            self._DocumentPostLoader__progress_processor.execute(False)

        return VisitorAction.Continue

    def visit_shape_end(self, shape: Shape) -> VisitorAction:
        self._DocumentPostLoader__story_type_stack.pop(shape.story_type)

        if shape.markup_language == ShapeMarkupLanguage.Dml:
            self._DocumentPostLoader__bookmark_validator.visit_drawing_ml_end(shape)

        return VisitorAction.Continue

    def visit_shape_start(self, shape: Shape) -> VisitorAction:
        self._DocumentPostLoader__story_type_stack.push(shape.story_type)

        # Update size from relative just after loading document into the model,
        # this makes values of Width and Height of shapes to be up to date.
        shape.update_size_and_position_from_relative()

        if shape.markup_language == ShapeMarkupLanguage.Dml:
            return self.visit_drawing_ml_start(shape)

        self.convert_ole_object_without_data_into_image(shape)
        from aspose.words_foss.model.validation.documentpostloader import DocumentPostLoader
        DocumentPostLoader.restore_prog_id_from_ole_data(shape)
        self.fix_up_image_shape_zero_size(shape)

        # Office Math is not fully supported in DOC and WML and it is represented as shape
        # with special attribute which holds OfficeMath xml.
        # Convert shape into Office Math according to loading setting.
        load_options = self._DocumentPostLoader__load_options
        if load_options is not None and load_options.convert_shape_to_office_math:
            OfficeMathUtil.convert_shape_to_office_math(shape, self.warning_callback)

        return VisitorAction.Continue

    def visit_smart_tag_start(self, smartTag: SmartTag) -> VisitorAction:
        self.untangle_smart_tag(smartTag)
        return VisitorAction.Continue
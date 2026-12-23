from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.warnings import warningutil
    from aspose.words_foss.model.validation.annotationvalidator import AnnotationValidator
    from aspose.foundation.collections import stackextension
    from aspose.words_foss.model.validation.bookmarkvalidator import BookmarkValidator
    from aspose.words_foss.model.sections.storytype import StoryType
    from aspose.words_foss.model.validation.unitconverter import UnitConverter
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    warningutil = _lazy_import(globals(), 'warningutil', 'aspose.words_foss.model.warnings', 'warningutil')
    AnnotationValidator = _lazy_import(globals(), 'AnnotationValidator', 'aspose.words_foss.model.validation.annotationvalidator', 'AnnotationValidator')
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')
    BookmarkValidator = _lazy_import(globals(), 'BookmarkValidator', 'aspose.words_foss.model.validation.bookmarkvalidator', 'BookmarkValidator')
    StoryType = _lazy_import(globals(), 'StoryType', 'aspose.words_foss.model.sections.storytype', 'StoryType')
    UnitConverter = _lazy_import(globals(), 'UnitConverter', 'aspose.words_foss.model.validation.unitconverter', 'UnitConverter')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')

if TYPE_CHECKING:
    from aspose.words_foss.model.sections.body import Body
    from aspose.words_foss.model.bookmarks.bookmarkend import BookmarkEnd
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.text.comment import Comment
    from aspose.words_foss.model.text.commentrangeend import CommentRangeEnd
    from aspose.words_foss.model.text.commentrangestart import CommentRangeStart
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.editableranges.editablerangeend import EditableRangeEnd
    from aspose.words_foss.model.editableranges.editablerangestart import EditableRangeStart
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.footnotes.footnote import Footnote
    from aspose.words_foss.model.buildingblocks.glossarydocument import GlossaryDocument
    from aspose.words_foss.model.sections.headerfooter import HeaderFooter
    from aspose.words_foss.model.formatting.htmlblockcollection import HtmlBlockCollection
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.lists.listcollection import ListCollection
    from aspose.words_foss.model.sections.section import Section
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.styles.stylecollection import StyleCollection


class DocumentPostLoader_partial_part_1:
    def document_end_core(self) -> None:
        self._DocumentPostLoader__annotation_validator.visit_document_end()
        self._DocumentPostLoader__bookmark_validator.visit_document_end()

    def document_start_core(self, doc: DocumentBase) -> None:
        self.fix_up_list_level_counts(doc.lists)
        self.fix_up_styles(doc.styles)
        self.validate_html_blocks(doc.html_block_collection)

        self._DocumentPostLoader__annotation_validator = AnnotationValidator(doc, None, self.warning_callback)

        # Do not truncate bookmark names on load.
        self._DocumentPostLoader__bookmark_validator = BookmarkValidator(self.warning_callback, False)

    @staticmethod
    def fix_up_list_level_counts(lists: ListCollection) -> None:
        list_def_count = lists.list_def_count
        for i in range(list_def_count):
            list_def = lists.get_list_def_by_index(i)
            if not list_def.is_list_style_reference:
                list_def.levels.fix_up_level_count(list_def.list_type, lists.document)

    def fix_up_styles(self, styles: StyleCollection) -> None:
        styles.fix_up_based_on_styles()

        for style in styles:
            style.validate(self.warning_callback)

    def process_fallback(self, shape: ShapeBase) -> None:
        if shape.fallback_shape is not None:
            shape.fallback_shape.accept(self)

            # Call MarkLoaded method to save calculated hash code, which will be used to invalidate fallback.
            shape.mark_loaded()

    @property
    def read_formatting(self) -> bool:
        load_options = self._DocumentPostLoader__load_options
        return (load_options is not None) and not load_options.skip_formatting

    @staticmethod
    def validate_html_blocks(htmlBlocks: HtmlBlockCollection) -> None:
        if htmlBlocks.get_html_block_by_id(0) is not None:
            htmlBlocks._HtmlBlockCollection__blocks.remove(0)

        i = 0
        while i < htmlBlocks.count:
            html_block = htmlBlocks.get_html_block_by_index(i)

            # Remove circular reference.
            if html_block.parent_id == html_block.id:
                html_block.parent_id = 0
            i += 1

        i = 0
        while i < htmlBlocks.count:
            current = htmlBlocks.get_html_block_by_index(i)
            visited = {current.id}
            while current.parent_id != 0:
                parent = htmlBlocks.get_html_block_by_id(current.parent_id)
                if parent is None:
                    break
                if parent.id in visited:
                    current.parent_id = 0
                    break
                visited.add(parent.id)
                current = parent
            i += 1

    def visit_body_end(self, body: Body) -> VisitorAction:
        self._DocumentPostLoader__story_type_stack.pop(body.story_type)
        return VisitorAction.Continue

    def visit_body_start(self, body: Body) -> VisitorAction:
        self._DocumentPostLoader__story_type_stack.push(body.story_type)
        if self._DocumentPostLoader__load_options.update_character_units:
            return self._DocumentPostLoader__unit_converter.visit_body_start(body)
        return VisitorAction.Continue

    def visit_bookmark_end(self, bookmarkEnd: BookmarkEnd) -> VisitorAction:
        self._DocumentPostLoader__bookmark_validator.visit_bookmark_end(bookmarkEnd, StoryType.MainText)

        return VisitorAction.Continue

    def visit_bookmark_start(self, bookmarkStart: BookmarkStart) -> VisitorAction:
        self._DocumentPostLoader__bookmark_validator.visit_bookmark_start(bookmarkStart, StoryType.MainText)

        return VisitorAction.Continue

    def visit_comment_end(self, comment: Comment) -> VisitorAction:
        self._DocumentPostLoader__story_type_stack.pop(comment.story_type)
        return VisitorAction.Continue

    def visit_comment_range_end(self, commentRangeEnd: CommentRangeEnd) -> VisitorAction:
        return self._DocumentPostLoader__annotation_validator.visit_comment_range_end(commentRangeEnd)

    def visit_comment_range_start(self, commentRangeStart: CommentRangeStart) -> VisitorAction:
        return self._DocumentPostLoader__annotation_validator.visit_comment_range_start(commentRangeStart)

    def visit_comment_start(self, comment: Comment) -> VisitorAction:
        self._DocumentPostLoader__story_type_stack.push(comment.story_type)
        return self._DocumentPostLoader__annotation_validator.visit_comment(comment)

    def visit_document_start(self, doc: Document) -> VisitorAction:
        if self._DocumentPostLoader__load_options.update_character_units:
            self._DocumentPostLoader__unit_converter = UnitConverter()
            self._DocumentPostLoader__unit_converter.visit_document_start(doc)

        self.document_start_core(doc)
        return VisitorAction.Continue

    def visit_drawing_ml_start(self, drawingML: ShapeBase) -> VisitorAction:
        self._DocumentPostLoader__bookmark_validator.visit_drawing_ml_start(drawingML)

        self.process_fallback(drawingML)
        return VisitorAction.Continue

    def visit_editable_range_end(self, editableRangeEnd: EditableRangeEnd) -> VisitorAction:
        return self._DocumentPostLoader__annotation_validator.visit_editable_range_end(editableRangeEnd)

    def visit_editable_range_start(self, editableRangeStart: EditableRangeStart) -> VisitorAction:
        return self._DocumentPostLoader__annotation_validator.visit_editable_range_start(editableRangeStart)

    def visit_field_end(self, fieldEnd: FieldEnd) -> VisitorAction:
        from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart

        # Extract separator for the field, in case when it was found.
        stackextension.pop_if_instance_of(self._DocumentPostLoader__field_nodes_stack, FieldSeparator)

        # Extract start node for the field, in case when it was found.
        stackextension.pop_if_instance_of(self._DocumentPostLoader__field_nodes_stack, FieldStart)

        return VisitorAction.Continue

    def visit_field_start(self, fieldStart: "FieldStart") -> VisitorAction:
        self._DocumentPostLoader__field_nodes_stack.append(fieldStart)
        return VisitorAction.Continue

    def visit_footnote_end(self, footnote: Footnote) -> VisitorAction:
        self._DocumentPostLoader__story_type_stack.pop(footnote.story_type)
        return VisitorAction.Continue

    def visit_footnote_start(self, footnote: Footnote) -> VisitorAction:
        self._DocumentPostLoader__story_type_stack.push(footnote.story_type)
        return VisitorAction.Continue

    def visit_glossary_document_end(self, glossary: GlossaryDocument) -> VisitorAction:
        self.document_end_core()
        return VisitorAction.Continue

    def visit_glossary_document_start(self, glossary: GlossaryDocument) -> VisitorAction:
        self.document_start_core(glossary)
        return VisitorAction.Continue

    def visit_header_footer_end(self, headerFooter: HeaderFooter) -> VisitorAction:
        self._DocumentPostLoader__story_type_stack.pop(headerFooter.story_type)
        return VisitorAction.Continue

    def visit_header_footer_start(self, headerFooter: HeaderFooter) -> VisitorAction:
        self._DocumentPostLoader__story_type_stack.push(headerFooter.story_type)
        if self._DocumentPostLoader__load_options.update_character_units:
            return self._DocumentPostLoader__unit_converter.visit_header_footer_start(headerFooter)
        return VisitorAction.Continue

    def visit_section_start(self, section: Section) -> VisitorAction:
        section.sect_pr.validate_columns(self.warning_callback)

        return VisitorAction.Continue

    def warn_unexpected(self, description: str, *args: object) -> None:
        warningutil.warn_unexpected(self.warning_callback, description, *args)

    @property
    def warning_callback(self) -> IWarningCallback:
        load_options = self._DocumentPostLoader__load_options
        if load_options is not None:
            return load_options.warning_callback
        return None
from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.fields.update.ifieldcleaner import IFieldCleaner
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldreplacer import FieldReplacer
else:
    FieldReplacer = _lazy_import(globals(), 'FieldReplacer', 'aspose.words_foss.model.fields.fieldreplacer', 'FieldReplacer')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.update.fieldupdatecontext import FieldUpdateContext
    from aspose.words_foss.model.text.paragraph import Paragraph


class DefaultFieldCleaner(IFieldCleaner):
    def __init__(self) -> None:
        super().__init__()
        self.__paragraphs_to_remove: list[Paragraph] = []
        self.__fields_to_replace_with_result: list[Field] = []

    def finalize_cleanup(self) -> None:
        for field in self.__fields_to_replace_with_result:
            FieldReplacer.replace_with_result(field)

        for paragraph in self.__paragraphs_to_remove:
            if paragraph.parent_node is not None:
                paragraph.remove()

    def need_postpone_paragraph_removal(self, paragraph: Paragraph) -> bool:
        if paragraph.get_child(NodeType.BookmarkStart, 0, True) is not None:
            return True

        if paragraph.get_child(NodeType.BookmarkEnd, 0, True) is not None:
            return True

        return False

    def need_postpone_replace_with_result(self, context: FieldUpdateContext) -> bool:
        return False

    def postpone_field_replace_with_result(self, field: Field) -> None:
        self.__fields_to_replace_with_result.append(field)

    def remove_empty_paragraph(self, paragraph: Paragraph) -> bool:
        if self.need_postpone_paragraph_removal(paragraph):
            self.__paragraphs_to_remove.append(paragraph)
            return False

        paragraph.remove()
        return True

    def remove_field_code(self, context: FieldUpdateContext) -> bool:
        return self.remove_field_code_internal(context)

    def remove_field_code_internal(self, context: FieldUpdateContext) -> bool:
        if self.need_postpone_replace_with_result(context):
            self.postpone_field_replace_with_result(context.field)
            return False

        FieldReplacer.replace_with_result(context.field)
        return True
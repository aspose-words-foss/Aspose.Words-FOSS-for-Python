from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.sections.section import Section
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldupdatesession import FieldUpdateSession
    from aspose.words_foss.model.fields.expressions.constants.int32constant import Int32Constant
else:
    Int32Constant = _lazy_import(globals(), 'Int32Constant', 'aspose.words_foss.model.fields.expressions.constants.int32constant', 'Int32Constant')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldparagraphfinder import FieldParagraphFinder
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart


class FieldDisplayContext(ABC):
    @property
    @abstractmethod
    def field_update_session(self) -> FieldUpdateSession:
        raise NotImplementedError

    @abstractmethod
    def find_paragraph(self, fieldStart: "FieldStart", finder: "FieldParagraphFinder") -> Paragraph:
        raise NotImplementedError

    def get_field_value(self, field: Field) -> Constant:
        value = self.get_field_value_core(field)
        return Int32Constant(value) if value != -1 else None

    @abstractmethod
    def get_field_value_core(self, field: Field) -> int:
        raise NotImplementedError

    def get_section(self, fieldStart: "FieldStart") -> Section:
        section_index = self.get_section_index(fieldStart)
        return fieldStart.fetch_document().sections[section_index] if section_index >= 0 else None

    @abstractmethod
    def get_section_index(self, fieldStart: "FieldStart") -> int:
        raise NotImplementedError

    @abstractmethod
    def update_field(self, field: Field, isTopmost: bool) -> bool:
        raise NotImplementedError
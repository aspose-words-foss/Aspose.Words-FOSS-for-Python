from __future__ import annotations

from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.sections.section import Section


class FieldPage(Field):
    def get_page_number_format_section(self) -> Section:
        # WORDSNET-4764 Parent section from the document object module is not always correct.
        # If the field is in a header/footer and the next section inherits this header/footer,
        # such field will still have the original parent section in the document object model.
        # Use the section set by Layout engine.
        return self.updater.display_context.get_section(self.start)
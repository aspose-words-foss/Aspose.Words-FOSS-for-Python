from __future__ import annotations

from typing import Iterator

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraph import DmlParagraph
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties import DmlRunProperties
    from aspose.words_foss.model.drawing.core.dml.text.dmltextfield import DmlTextField
else:
    DmlTextField = _lazy_import(globals(), 'DmlTextField', 'aspose.words_foss.model.drawing.core.dml.text.dmltextfield', 'DmlTextField')


class DmlRunPropertiesEnumerable:
    def __init__(self, paragraphs: list[DmlParagraph], includeParagraphBreakProperties: bool) -> None:
        self.__paragraphs = paragraphs
        self.__include_paragraph_break_properties = includeParagraphBreakProperties

    def get_enumerator(self) -> Iterator[DmlRunProperties]:
        return DmlRunPropertiesEnumerable.DmlRunPropertiesEnumerator(
            self.__paragraphs, self.__include_paragraph_break_properties)

    def __iter__(self):
        return iter(self.get_enumerator())

    class DmlRunPropertiesEnumerator:
        def __init__(self, paragraphs: list[DmlParagraph], includeParagraphBreakProperties: bool) -> None:
            self.__paragraphs = paragraphs
            self.__include_paragraph_break_properties = includeParagraphBreakProperties
            self.__paragraph_index = -1
            self.__element_index = -1
            self.__has_field_paragraph_properties = False
            self.__current = None

        @property
        def current(self) -> DmlRunProperties | object:
            return self.__current

        def dispose(self) -> None:
            # Nothing to dispose.
            pass

        def move_next(self) -> bool:
            self.__current = None
            if self.__paragraphs is None:
                return False

            paragraph_count = len(self.__paragraphs)
            if (self.__paragraph_index >= paragraph_count) or (paragraph_count == 0):
                return False

            if self.__paragraph_index < 0:
                self.__paragraph_index = 0
                self.__element_index = -1

            paragraph = self.__paragraphs[self.__paragraph_index]
            element_count = len(paragraph.elements)

            if not self.__has_field_paragraph_properties:
                self.__element_index += 1

            # Number of DmlRunProperties instances of a paragraph itself to be included in the enumeration.
            paragraph_run_properties_count = 2 if self.__include_paragraph_break_properties else 1
            if self.__element_index >= element_count + paragraph_run_properties_count:
                self.__paragraph_index += 1
                self.__element_index = 0
                if self.__paragraph_index >= paragraph_count:
                    return False

            # element_index == element_count is intended for paragraph.Properties.DefaultRunProperties
            if self.__element_index == element_count:
                self.__current = paragraph.properties.default_run_properties
            # element_index == element_count + 1 is intended for paragraph.EndParagraphRunProperties
            elif self.__element_index == element_count + 1:
                self.__current = paragraph.end_paragraph_run_properties
            # DmlTextField.ParagraphProperties.DefaultRunProperties
            elif self.__has_field_paragraph_properties:
                field = paragraph.elements[self.__element_index]
                self.__current = field.paragraph_properties.default_run_properties
                self.__has_field_paragraph_properties = False
            # DmlParagraphTextElementBase.RunProperties
            else:
                element = paragraph.elements[self.__element_index]
                self.__current = element.run_properties

                field = element if isinstance(element, DmlTextField) else None
                self.__has_field_paragraph_properties = (
                    field is not None
                    and field.paragraph_properties is not None
                    and not field.paragraph_properties.is_empty
                    and field.paragraph_properties.has_default_run_properties
                )

            return True

        def reset(self) -> None:
            self.__paragraph_index = -1
            self.__element_index = -1
            self.__has_field_paragraph_properties = False

        def __iter__(self):
            return self

        def __next__(self):
            if self.move_next():
                return self.current
            raise StopIteration

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()

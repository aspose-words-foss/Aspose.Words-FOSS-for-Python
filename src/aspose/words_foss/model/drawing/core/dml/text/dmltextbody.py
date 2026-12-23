from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraph import DmlParagraph
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties import DmlTextBodyProperties
    from aspose.words_foss.model.drawing.core.dml.text.dmltextliststyles import DmlTextListStyles
else:
    DmlTextBodyProperties = _lazy_import(globals(), 'DmlTextBodyProperties', 'aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties', 'DmlTextBodyProperties')
    DmlTextListStyles = _lazy_import(globals(), 'DmlTextListStyles', 'aspose.words_foss.model.drawing.core.dml.text.dmltextliststyles', 'DmlTextListStyles')


class DmlTextBody:
    def __init__(self) -> None:
        self.__paragraphs: list[DmlParagraph] = None
        self.__text_body_properties: DmlTextBodyProperties = None
        self.__text_list_styles: DmlTextListStyles = None

    def add_paragraph(self, paragraph: DmlParagraph) -> None:
        paragraph.set_text_body(self)
        self.paragraphs.append(paragraph)

    def clone(self) -> DmlTextBody:
        lhs: DmlTextBody = copy.copy(self)

        if self.__text_list_styles is not None:
            lhs.__text_list_styles = self.__text_list_styles.clone()

        if self.__text_body_properties is not None:
            lhs.__text_body_properties = self.__text_body_properties.clone()

        if self.__paragraphs is not None:
            lhs.__paragraphs = []
            for para in self.__paragraphs:
                lhs.add_paragraph(para.clone())

        return lhs

    @property
    def paragraphs(self) -> list[DmlParagraph]:
        if self.__paragraphs is None:
            self.__paragraphs = []
        return self.__paragraphs

    @paragraphs.setter
    def paragraphs(self, value: list[DmlParagraph]) -> None:
        self.__paragraphs = value

    @property
    def properties(self) -> DmlTextBodyProperties:
        if self.__text_body_properties is None:
            self.__text_body_properties = DmlTextBodyProperties()
        return self.__text_body_properties

    @properties.setter
    def properties(self, value: DmlTextBodyProperties) -> None:
        self.__text_body_properties = value

    @property
    def text_list_styles(self) -> DmlTextListStyles:
        if self.__text_list_styles is None:
            self.__text_list_styles = DmlTextListStyles()
        return self.__text_list_styles

    @text_list_styles.setter
    def text_list_styles(self, value: DmlTextListStyles) -> None:
        self.__text_list_styles = value
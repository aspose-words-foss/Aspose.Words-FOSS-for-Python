from __future__ import annotations
import copy
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraphproperties import DmlParagraphProperties
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraphtextelementbase import DmlParagraphTextElementBase
    from aspose.words_foss.model.drawing.core.dml.text.dmlrun import DmlRun
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties import DmlRunProperties
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    DmlParagraphProperties = _lazy_import(globals(), 'DmlParagraphProperties', 'aspose.words_foss.model.drawing.core.dml.text.dmlparagraphproperties', 'DmlParagraphProperties')
    DmlRun = _lazy_import(globals(), 'DmlRun', 'aspose.words_foss.model.drawing.core.dml.text.dmlrun', 'DmlRun')
    DmlRunProperties = _lazy_import(globals(), 'DmlRunProperties', 'aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties', 'DmlRunProperties')


class DmlParagraph:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, paragraphProperties: DmlParagraphProperties, endRunProperties: DmlRunProperties, /) -> None: ...
    def __init__(self, paragraphProperties: DmlParagraphProperties = ..., endRunProperties: DmlRunProperties = ..., /) -> None:
        self.__elements: list[DmlParagraphTextElementBase] = []
        self.__end_paragraph_run_properties: DmlRunProperties = None
        self.__paragraph_properties: DmlParagraphProperties = None
        self.__text_body: 'DmlTextBody' = None
        if paragraphProperties is not ...:
            self.__paragraph_properties = paragraphProperties
        if endRunProperties is not ...:
            self.__end_paragraph_run_properties = endRunProperties

    def add_element(self, element: DmlParagraphTextElementBase) -> None:
        element.set_paragraph(self)
        self.__elements.append(element)

    def clone(self) -> 'DmlParagraph':
        lhs = copy.copy(self)

        if self.__paragraph_properties is not None:
            lhs.__paragraph_properties = self.__paragraph_properties.clone()

        if self.__end_paragraph_run_properties is not None:
            lhs.__end_paragraph_run_properties = self.__end_paragraph_run_properties.clone()

        if self.__elements is not None:
            lhs.__elements = []
            for element in self.__elements:
                lhs.add_element(element.clone())

        return lhs

    @property
    def elements(self) -> list[DmlParagraphTextElementBase]:
        return self.__elements

    @property
    def end_paragraph_run_properties(self) -> DmlRunProperties:
        if self.__end_paragraph_run_properties is None:
            self.__end_paragraph_run_properties = DmlRunProperties()
        return self.__end_paragraph_run_properties

    @end_paragraph_run_properties.setter
    def end_paragraph_run_properties(self, value: DmlRunProperties) -> None:
        self.__end_paragraph_run_properties = value

    @property
    def first_element(self) -> DmlParagraphTextElementBase:
        if len(self.__elements) > 0:
            return self.__elements[0]
        return None

    def get_run_text(self) -> str:
        string_builder = StringBuilder()

        for element in self.elements:
            if isinstance(element, DmlRun):
                text = element.text
                if text is not None:
                    string_builder.append(text)

        return string_builder.to_string()

    @property
    def properties(self) -> DmlParagraphProperties:
        if self.__paragraph_properties is None:
            self.__paragraph_properties = DmlParagraphProperties()
        return self.__paragraph_properties

    def set_text_body(self, textBody: 'DmlTextBody') -> None:
        from aspose.words_foss.model.drawing.core.dml.text.dmltextbody import DmlTextBody  # noqa: F401 - the type of textBody

        self.__text_body = textBody
        if textBody is None:
            return

        self.properties.set_parent_properties(textBody.text_list_styles)
        self.properties.default_run_properties.set_parent_properties(self, textBody.text_list_styles)
        self.end_paragraph_run_properties.set_parent_properties(self, textBody.text_list_styles)

    @property
    def text_body(self) -> 'DmlTextBody':
        return self.__text_body
from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybagparentcontainer import DmlHierarchicalPropertyBagParentContainer
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraph import DmlParagraph
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraphpropertiesdefaults import DmlParagraphPropertiesDefaults
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraphpropertiesids import DmlParagraphPropertiesIds
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties import DmlRunProperties
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties import DmlTextBodyProperties
    from aspose.words_foss.model.drawing.core.dml.text.dmltextliststyles import DmlTextListStyles
    from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybagparentprovider import IDmlHierarchicalPropertyBagParentProvider
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    DmlHierarchicalPropertyBagParentContainer = _lazy_import(globals(), 'DmlHierarchicalPropertyBagParentContainer', 'aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybagparentcontainer', 'DmlHierarchicalPropertyBagParentContainer')
    DmlParagraph = _lazy_import(globals(), 'DmlParagraph', 'aspose.words_foss.model.drawing.core.dml.text.dmlparagraph', 'DmlParagraph')
    DmlParagraphPropertiesDefaults = _lazy_import(globals(), 'DmlParagraphPropertiesDefaults', 'aspose.words_foss.model.drawing.core.dml.text.dmlparagraphpropertiesdefaults', 'DmlParagraphPropertiesDefaults')
    DmlParagraphPropertiesIds = _lazy_import(globals(), 'DmlParagraphPropertiesIds', 'aspose.words_foss.model.drawing.core.dml.text.dmlparagraphpropertiesids', 'DmlParagraphPropertiesIds')
    DmlTextBodyProperties = _lazy_import(globals(), 'DmlTextBodyProperties', 'aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties', 'DmlTextBodyProperties')
    DmlTextListStyles = _lazy_import(globals(), 'DmlTextListStyles', 'aspose.words_foss.model.drawing.core.dml.text.dmltextliststyles', 'DmlTextListStyles')
    ParagraphAlignment = _lazy_import(globals(), 'ParagraphAlignment', 'aspose.words_foss.model.text.paragraphalignment', 'ParagraphAlignment')


class DmlChartTxPr:
    __default_parent_bag_provider: IDmlHierarchicalPropertyBagParentProvider

    def __init__(self) -> None:
        self.__body_pr: DmlTextBodyProperties = None
        self.__lst_style: DmlTextListStyles = None
        self.__empty_body_pr: DmlTextBodyProperties = DmlTextBodyProperties()
        self.__paragraphs: list[DmlParagraph] = []
        self.__first_paragraph: DmlParagraph = None

    @classmethod
    def _static_init(cls) -> None:
        # Looks like chart paragraphs has different defaults than shape ones.
        defaults = DmlParagraphPropertiesDefaults.instance().clone()
        defaults.set_property(int(DmlParagraphPropertiesIds.Alignment), ParagraphAlignment.Center)
        cls.__default_parent_bag_provider = DmlHierarchicalPropertyBagParentContainer(defaults)

    def add_paragraph(self) -> DmlParagraph:
        para = DmlParagraph()
        para.properties.set_parent_properties(DmlChartTxPr.__default_parent_bag_provider)
        self.__paragraphs.append(para)
        return para

    @property
    def body_pr(self) -> DmlTextBodyProperties:
        return self.__empty_body_pr if self.__body_pr is None else self.__body_pr

    @body_pr.setter
    def body_pr(self, value: DmlTextBodyProperties) -> None:
        self.__body_pr = value

    def clear(self) -> None:
        self.__body_pr = None
        self.__first_paragraph = self.__paragraphs[0] if len(self.__paragraphs) > 0 else None

        for paragraph in self.__paragraphs:
            paragraph.properties.clear()
            paragraph.set_text_body(None)
            paragraph.end_paragraph_run_properties = None

    def clone(self) -> DmlChartTxPr:
        lhs = copy.copy(self)
        if self.__body_pr is not None:
            lhs.__body_pr = self.__body_pr.clone()

        lhs.__empty_body_pr = self.__empty_body_pr.clone()

        if self.__lst_style is not None:
            lhs.__lst_style = self.__lst_style.clone()

        lhs.__paragraphs = []
        for paragraph in self.__paragraphs:
            lhs.__paragraphs.append(paragraph.clone())

        # If mParagraphs is not empty, mFirstParagraph is the first item of it and is already cloned.
        lhs.__first_paragraph = (
            self.__first_paragraph.clone()
            if (len(self.__paragraphs) == 0) and (self.__first_paragraph is not None)
            else None
        )

        return lhs

    def ensure_body_pr_exists(self) -> None:
        if self.__body_pr is None:
            self.__body_pr = self.__empty_body_pr
            self.ensure_paragraph_exists()
            # Without this, data labels are displayed with wrong font size.
            self.first_paragraph.properties.has_default_run_properties = True

    def ensure_paragraph_exists(self) -> None:
        if len(self.paragraphs) == 0:
            self.paragraphs.append(self.first_paragraph)

    @property
    def first_paragraph(self) -> DmlParagraph:
        # I am not sure why we need paragraphs in Pr element at all, but it seems MS Word uses only properties
        # of the first paragraph.
        # For data label from Waterfall.docx, MS Word takes pPr properties from the first paragraph, but rPr
        # properties from the last one: ignored now since all paragraphs have same formatting (WORDSNET-14824).
        if self.__first_paragraph is None:
            if len(self.__paragraphs) > 0:
                self.__first_paragraph = self.__paragraphs[0]
            else:
                self.__first_paragraph = DmlParagraph()
                self.__first_paragraph.properties.set_parent_properties(
                    DmlChartTxPr.__default_parent_bag_provider
                )

        return self.__first_paragraph

    def get_run_text(self) -> str:
        if len(self.__paragraphs) <= 1:
            return self.first_paragraph.get_run_text()

        string_builder = StringBuilder()
        is_first = True

        for paragraph in self.__paragraphs:
            if not is_first:
                string_builder.append("\r")

            string_builder.append(paragraph.get_run_text())

            is_first = False

        return string_builder.to_string()

    @property
    def is_empty(self) -> bool:
        if (self.__body_pr is not None) or (len(self.__paragraphs) > 0):
            return False

        if self.__first_paragraph is None:
            return True

        return (
            self.__first_paragraph.properties.is_empty
            and (
                self.__first_paragraph.text_body is None
                or self.__first_paragraph.text_body.properties.is_empty
            )
            and self.__first_paragraph.end_paragraph_run_properties.is_empty
        )

    @property
    def lst_style(self) -> DmlTextListStyles:
        if self.__lst_style is None:
            self.__lst_style = DmlTextListStyles()

        return self.__lst_style

    @property
    def paragraphs(self) -> list[DmlParagraph]:
        return self.__paragraphs

    @property
    def run_pr(self) -> DmlRunProperties:
        return self.first_paragraph.properties.default_run_properties


DmlChartTxPr._static_init()
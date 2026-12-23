from __future__ import annotations
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.sections.section import Section
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import doublepal
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker import CssStyleTracker
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from aspose.words_foss.rw.html.css import cssutil
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    doublepal = _lazy_import(globals(), 'doublepal', 'aspose.foundation.base', 'doublepal')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')


class SectionFormatter:
    def __init__(self, document: Document, cssStyleTracker: CssStyleTracker) -> None:
        self.__document = document
        self.__css_style_tracker = cssStyleTracker

    @staticmethod
    def apply_page_margins(section: Section, pageDeclarations: CssDeclarationCollection) -> None:
        sect_pr = section.sect_pr
        page_width = sect_pr.page_width
        page_height = sect_pr.page_height

        margin = SectionFormatter.get_page_margin(pageDeclarations, "margin-top", page_height)
        if margin >= 0:
            sect_pr.top_margin = margin

        margin = SectionFormatter.get_page_margin(pageDeclarations, "margin-right", page_width)
        if margin >= 0:
            sect_pr.right_margin = margin

        margin = SectionFormatter.get_page_margin(pageDeclarations, "margin-bottom", page_height)
        if margin >= 0:
            sect_pr.bottom_margin = margin

        margin = SectionFormatter.get_page_margin(pageDeclarations, "margin-left", page_width)
        if margin >= 0:
            sect_pr.left_margin = margin

    def apply_page_setup_formatting(self, section: Section, pageDeclarations: CssDeclarationCollection) -> None:
        raise NotImplementedError

    def apply_special_formatting(self, section: Section) -> None:
        raise NotImplementedError

    @property
    def css_style_tracker(self) -> CssStyleTracker:
        return self.__css_style_tracker

    @property
    def document(self) -> Document:
        return self.__document

    def format(self, section: Section) -> None:
        if self.css_style_tracker.is_empty:
            return

        if self.css_style_tracker.element_declarations["page"] is not None:
            page_declarations = self.css_style_tracker.get_all_page_declarations()
            self.apply_page_setup_formatting(section, page_declarations)
            # Note that we must apply page size first, because page margin values may be relative.
            SectionFormatter.apply_page_margins(section, page_declarations)

        self.apply_special_formatting(section)

    @staticmethod
    def get_page_margin(declarations: CssDeclarationCollection, propertyName: str, pageSize: int) -> int:
        margin = -2147483648

        declaration = declarations[propertyName]
        if declaration is None or declaration.value.count > 1:
            return margin

        css_value = declaration.value.first_value

        if css_value.value_type == CssValueType.Percentage:
            # The C# cast of cssValue to CssPercentageValue is implicit here.
            ratio = css_value.double_value / 100.0
            margin = doublepal.round_to_int_up(ratio * pageSize)
        else:
            length = cssutil.length_to_point(css_value)
            if not mathutil.are_equal(length, -1.7976931348623157e308):
                margin = convertutilcore.point_to_twip(length)

        return margin

    def update_default_section_properties(self, section: Section) -> None:
        raise NotImplementedError
from __future__ import annotations

from typing import TYPE_CHECKING, overload

from dotnet.collections import SortedList
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.formatting.iborderattrsource import IBorderAttrSource
from aspose.words_foss.model.sections.pagesetup_partial_part_1 import PageSetup_partial_part_1
from aspose.words_foss.model.sections.pagesetup_partial_part_2 import PageSetup_partial_part_2
from aspose.words_foss.model.sections.textflow import TextFlow
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.borders.bordercollection import BorderCollection
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.model.settings.docpr import DocPr
    from aspose.words_foss.model.footnotes.endnoteoptions import EndnoteOptions
    from aspose.words_foss.model.footnotes.footnoteoptions import FootnoteOptions
    from aspose.words_foss.model.formatting.isectionattrsource import ISectionAttrSource
    from aspose.words_foss.model.document.localedefaults import LocaleDefaults
    from aspose.words_foss.model.sections.margins import Margins
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.styles.stylecollection import StyleCollection
    from aspose.words_foss.model.text.textorientation import TextOrientation
    from aspose.words_foss.model.formatting import sectattr
    from aspose.words_foss.model.sections import textfloworientationconverter
else:
    BorderCollection = _lazy_import(globals(), 'BorderCollection', 'aspose.words_foss.model.borders.bordercollection', 'BorderCollection')
    BorderType = _lazy_import(globals(), 'BorderType', 'aspose.words_foss.model.borders.bordertype', 'BorderType')
    EndnoteOptions = _lazy_import(globals(), 'EndnoteOptions', 'aspose.words_foss.model.footnotes.endnoteoptions', 'EndnoteOptions')
    FootnoteOptions = _lazy_import(globals(), 'FootnoteOptions', 'aspose.words_foss.model.footnotes.footnoteoptions', 'FootnoteOptions')
    LocaleDefaults = _lazy_import(globals(), 'LocaleDefaults', 'aspose.words_foss.model.document.localedefaults', 'LocaleDefaults')
    Margins = _lazy_import(globals(), 'Margins', 'aspose.words_foss.model.sections.margins', 'Margins')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')
    textfloworientationconverter = _lazy_import(globals(), 'textfloworientationconverter', 'aspose.words_foss.model.sections', 'textfloworientationconverter')

if TYPE_CHECKING:
    from aspose.words_foss.model.sections.textcolumncollection import TextColumnCollection


class PageSetup(PageSetup_partial_part_1, PageSetup_partial_part_2, IBorderAttrSource):
    __page_borders: SortedList[BorderType, int] = SortedList()
    __page_margins_presets: dict[Margins, LocaleDefaults.Margins] = {}

    @classmethod
    def _static_init(cls) -> None:
        cls.__page_borders.add(BorderType.Top, sectattr.BorderTop)
        cls.__page_borders.add(BorderType.Left, sectattr.BorderLeft)
        cls.__page_borders.add(BorderType.Bottom, sectattr.BorderBottom)
        cls.__page_borders.add(BorderType.Right, sectattr.BorderRight)

        cls.__page_margins_presets[Margins.Narrow] = LocaleDefaults.Margins(720, 720, 720, 720)
        cls.__page_margins_presets[Margins.Moderate] = LocaleDefaults.Margins(1080, 1080, 1440, 1440)
        cls.__page_margins_presets[Margins.Wide] = LocaleDefaults.Margins(2880, 2880, 1440, 1440)
        cls.__page_margins_presets[Margins.Mirrored] = LocaleDefaults.Margins(1800, 1440, 1440, 1440)

    @overload
    def __init__(self, parent: ISectionAttrSource, docPr: DocPr, /) -> None: ...
    @overload
    def __init__(self, parent: ISectionAttrSource, docPr: DocPr, styles: StyleCollection, firstSectionAttrSource: ISectionAttrSource, /) -> None: ...
    def __init__(self, parent: ISectionAttrSource, docPr: DocPr, styles: StyleCollection = ..., firstSectionAttrSource: ISectionAttrSource = ..., /) -> None:
        if styles is ...:
            styles = None
        if firstSectionAttrSource is ...:
            firstSectionAttrSource = None
        self.__document: Document = (
            styles.document.fetch_document()
            if (styles is not None and isinstance(styles.document, Document))
            else None
        )
        self.__parent: ISectionAttrSource = parent
        self.__doc_pr: DocPr = docPr
        self.__styles: StyleCollection = styles
        self.__first_section_attr_source: ISectionAttrSource = (
            firstSectionAttrSource if firstSectionAttrSource is not None else parent
        )
        self.__text_columns_cache: "TextColumnCollection" = None
        self.__borders_cache: BorderCollection = None
        self.__footnote_options_cache: FootnoteOptions = None
        self.__endnote_options_cache: EndnoteOptions = None

    @property
    def borders(self) -> BorderCollection:
        if self.__borders_cache is None:
            self.__borders_cache = BorderCollection(self)
        return self.__borders_cache

    def clear_formatting(self) -> None:
        self.__parent.clear_section_attrs()

    @property
    def endnote_options(self) -> EndnoteOptions:
        if self.__endnote_options_cache is None:
            self.__endnote_options_cache = EndnoteOptions(self.__parent)
        return self.__endnote_options_cache

    @overload
    def fetch_attr(self, key: int, /) -> object: ...
    @overload
    def fetch_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def fetch_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            if self.__document is not None and self.__document.revisions_view == RevisionsView.Final:
                return self.__parent.fetch_section_attr(key, RevisionsView.Final)
            return self.__parent.fetch_section_attr(key)
        return self.__parent.fetch_section_attr(key, revisionsView)

    def fetch_inherited_border_attr(self, key: int) -> object:
        return self.__parent.fetch_inherited_section_attr(key)

    @property
    def footnote_options(self) -> FootnoteOptions:
        if self.__footnote_options_cache is None:
            self.__footnote_options_cache = FootnoteOptions(self.__parent)
        return self.__footnote_options_cache

    def get_direct_border_attr(self, key: int) -> object:
        return self.__parent.get_direct_section_attr(key)

    @property
    def parent(self) -> ISectionAttrSource:
        return self.__parent

    @property
    def possible_border_keys(self) -> SortedList[BorderType, int]:
        return self.__page_borders

    @overload
    def set_attr(self, key: int, value: object, /) -> None: ...
    @overload
    def set_attr(self, key: int, value: object, revisionsView: RevisionsView, /) -> None: ...
    def set_attr(self, key: int, value: object, revisionsView: RevisionsView = ..., /) -> None:
        if revisionsView is ...:
            if self.__document is not None and self.__document.revisions_view == RevisionsView.Final:
                self.__parent.set_section_attr(key, value, RevisionsView.Final)
            else:
                self.__parent.set_section_attr(key, value)
        else:
            self.__parent.set_section_attr(key, value, revisionsView)

    def set_border_attr(self, key: int, value: object) -> None:
        self.__parent.set_section_attr(key, value)

    @property
    def text_flow(self) -> TextFlow:
        return TextFlow(self.fetch_attr(sectattr.TextFlow))

    @text_flow.setter
    def text_flow(self, value: TextFlow) -> None:
        self.set_attr(sectattr.TextFlow, value)

    @property
    def text_orientation(self) -> TextOrientation:
        return textfloworientationconverter.from_text_flow(self.text_flow)

    @text_orientation.setter
    def text_orientation(self, value: TextOrientation) -> None:
        self.text_flow = textfloworientationconverter.from_text_orientation(value)

    @property
    def unlocked(self) -> bool:
        return bool(self.fetch_attr(sectattr.Unlocked))

    @unlocked.setter
    def unlocked(self, value: bool) -> None:
        self.set_attr(sectattr.Unlocked, value)


PageSetup._static_init()


from inspect import getattr_static as _static

PageSetup.__init__ = _api.keywords(_static(PageSetup, '__init__'), False, [['parent', 'docPr'], ['parent', 'docPr', 'styles', 'firstSectionAttrSource']])

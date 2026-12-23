from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import sectattr
    from aspose.words_foss.model.document import warningstrings
    from aspose.foundation.base import platformutilpal
    from aspose.foundation.common import systempal
    from dotnet.globalization import CultureInfo
    from aspose.words_foss.model.document.localedefaults import LocaleDefaults
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    platformutilpal = _lazy_import(globals(), 'platformutilpal', 'aspose.foundation.base', 'platformutilpal')
    systempal = _lazy_import(globals(), 'systempal', 'aspose.foundation.common', 'systempal')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    LocaleDefaults = _lazy_import(globals(), 'LocaleDefaults', 'aspose.words_foss.model.document.localedefaults', 'LocaleDefaults')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')

if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.sections.sectpr import SectPr
    from aspose.words_foss.model.sections.textcolumncollectioninternal import TextColumnCollectionInternal


class SectPr_partial_part_2:
    """Part 2 of SectPr: a mixin that SectPr inherits, holding these members only."""

    @staticmethod
    def add_culture_defaults(lcid: int) -> SectPr:
        from aspose.words_foss.model.sections.sectpr import SectPr

        with SectPr._SectPr__defaults_sync:
            attrs = SectPr.DefaultsCache[lcid]

        # Collection for current culture already exist, so return it.
        if attrs is not None:
            return attrs

        attrs = SectPr()
        SectPr.fill_sect_pr(attrs, lcid)

        with SectPr._SectPr__defaults_sync:
            SectPr.DefaultsCache[lcid] = attrs

        return attrs

    def clear_section_attrs(self) -> None:
        self.clear()

    @property
    def columns(self) -> TextColumnCollectionInternal:
        return self.fetch_attr(sectattr.Columns)

    @columns.setter
    def columns(self, value: TextColumnCollectionInternal) -> None:
        self.set_attr(sectattr.Columns, value)

    @staticmethod
    def fetch_default_attr(key: int) -> object:
        from aspose.words_foss.model.sections.sectpr import SectPr

        defaults = SectPr.add_culture_defaults(SectPr.get_current_lcid())

        return defaults.get_direct_attr(key)

    def fetch_inherited_section_attr(self, key: int) -> object:
        return self.fetch_inherited_attr(key)

    @overload
    def fetch_section_attr(self, key: int, /) -> object: ...
    @overload
    def fetch_section_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def fetch_section_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            return self.fetch_attr(key)
        return self.fetch_attr(key, revisionsView)

    @staticmethod
    def fill_sect_pr(attrs: SectPr, lcid: int) -> None:
        from aspose.words_foss.model.sections.sectpr import SectPr

        # Do not clone to avoid duplicating of the object with reference type.
        i = 0
        while i < SectPr._SectPr__defaults.count:
            attrs.add(SectPr._SectPr__defaults.get_key(i), SectPr._SectPr__defaults.get_by_index(i))
            i += 1

        # Fill culture depended attributes.
        margins = SectPr.get_default_page_margins(lcid)

        # MS Word uses different page margin defaults depending on the current culture.
        # AW mimics this behavior. There might be other values dependent on locale.
        attrs.add(sectattr.LeftMargin, margins.left)
        attrs.add(sectattr.RightMargin, margins.right)
        attrs.add(sectattr.TopMargin, margins.top)
        attrs.add(sectattr.BottomMargin, margins.bottom)

        attrs.add(sectattr.HeaderDistance, SectPr.get_default_header_footer_distance(lcid, False))
        attrs.add(sectattr.FooterDistance, SectPr.get_default_header_footer_distance(lcid, False))

        attrs.remove(sectattr.ColumnsSpacing)

        attrs.add(sectattr.ColumnsSpacing, SectPr.get_default_space_between_columns(lcid, False))

    @staticmethod
    def get_current_lcid() -> int:
        from aspose.words_foss.model.sections.sectpr import SectPr

        if not getattr(SectPr._SectPr__test_mode, "value", False):
            culture = CultureInfo.current_culture
            return culture.LCID
        else:
            return SectPr._SectPr__test_indefinite_locale

    @staticmethod
    def get_default_header_footer_distance(currentLcid: int, forNewDoc: bool) -> int:
        from aspose.words_foss.model.sections.sectpr import SectPr

        if currentLcid != SectPr._SectPr__test_indefinite_locale:
            return LocaleDefaults.get_header_footer_distance(currentLcid)
        else:
            if forNewDoc:
                return SectPr._SectPr__test_header_footer_distance_for_new
            return SectPr._SectPr__test_header_footer_distance_for_load

    @staticmethod
    def get_default_page_margins(currentLcid: int) -> LocaleDefaults.Margins:
        from aspose.words_foss.model.sections.sectpr import SectPr

        if currentLcid != SectPr._SectPr__test_indefinite_locale:
            return LocaleDefaults.get_page_margins(currentLcid)
        else:
            return SectPr._SectPr__test_default_margins

    @staticmethod
    def get_default_space_between_columns(currentLcid: int, forNewDoc: bool) -> int:
        from aspose.words_foss.model.sections.sectpr import SectPr

        if currentLcid != SectPr._SectPr__test_indefinite_locale:
            return LocaleDefaults.get_space_between_columns(currentLcid)
        else:
            if forNewDoc:
                return SectPr._SectPr__test_column_spacing_for_new
            return SectPr._SectPr__test_column_spacing_for_load

    def get_defaults(self) -> AttrCollection:
        from aspose.words_foss.model.sections.sectpr import SectPr

        lcid = self._SectPr__system_lcid if self._SectPr__system_lcid != 0 else SectPr.get_current_lcid()

        return SectPr.add_culture_defaults(lcid)

    @overload
    def get_direct_section_attr(self, key: int, /) -> object: ...
    @overload
    def get_direct_section_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def get_direct_section_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            return self.get_direct_attr(key)
        return self.get_direct_attr(key, revisionsView)

    def set_default_page_size(self) -> None:
        from aspose.words_foss.model.sections.sectpr import SectPr

        currentLcid = SectPr.get_current_lcid()
        defaultPageSize = LocaleDefaults.get_page_size(currentLcid)
        self.set_attr(sectattr.PageWidth, defaultPageSize.width)
        self.set_attr(sectattr.PageHeight, defaultPageSize.height)

    def set_locale_defaults_for_new_document(self) -> None:
        from aspose.words_foss.model.sections.sectpr import SectPr

        currentLcid = SectPr.get_current_lcid()

        margins = SectPr.get_default_page_margins(currentLcid)

        if self.contains_key(sectattr.LeftMargin):
            self.set_attr(sectattr.LeftMargin, margins.left)
        if self.contains_key(sectattr.RightMargin):
            self.set_attr(sectattr.RightMargin, margins.right)
        if self.contains_key(sectattr.TopMargin):
            self.set_attr(sectattr.TopMargin, margins.top)
        if self.contains_key(sectattr.BottomMargin):
            self.set_attr(sectattr.BottomMargin, margins.bottom)

        if self.contains_key(sectattr.HeaderDistance):
            self.set_attr(sectattr.HeaderDistance, SectPr.get_default_header_footer_distance(currentLcid, True))
        if self.contains_key(sectattr.FooterDistance):
            self.set_attr(sectattr.FooterDistance, SectPr.get_default_header_footer_distance(currentLcid, True))

        if self.contains_key(sectattr.ColumnsSpacing):
            self.set_attr(sectattr.ColumnsSpacing, SectPr.get_default_space_between_columns(currentLcid, True))

    @overload
    def set_section_attr(self, key: int, value: object, /) -> None: ...
    @overload
    def set_section_attr(self, key: int, value: object, revisionsView: RevisionsView, /) -> None: ...
    def set_section_attr(self, key: int, value: object, revisionsView: RevisionsView = ..., /) -> None:
        # The PaperCode attribute specifies the producing application's unique identifier value
        # for the current paper size. If Height/Width was changed this code has no meaning.
        if revisionsView is ...:
            if (key == sectattr.PageWidth) or (key == sectattr.PageHeight):
                self.remove(sectattr.PaperCode)
            self.set_attr(key, value)
        else:
            if (key == sectattr.PageWidth) or (key == sectattr.PageHeight):
                self.remove(sectattr.PaperCode, revisionsView)
            self.set_attr(key, value, revisionsView)

    @staticmethod
    def test_mode() -> bool:
        from aspose.words_foss.model.sections.sectpr import SectPr

        return getattr(SectPr._SectPr__test_mode, "value", False)

    def update_attr(self, key: int, value: object) -> None:
        if self.get_direct_attr(key) is not None:
            self.set_attr(key, value)

    def update_defaults_by_lcid(self) -> None:
        from aspose.words_foss.model.sections.sectpr import SectPr

        if not platformutilpal.is_windows():
            return

        self._SectPr__system_lcid = systempal.get_system_default_lcid()
        sectPr = SectPr.add_culture_defaults(self._SectPr__system_lcid)

        self.update_attr(sectattr.LeftMargin, sectPr.fetch_attr(sectattr.LeftMargin))
        self.update_attr(sectattr.RightMargin, sectPr.fetch_attr(sectattr.RightMargin))
        self.update_attr(sectattr.TopMargin, sectPr.fetch_attr(sectattr.TopMargin))
        self.update_attr(sectattr.BottomMargin, sectPr.fetch_attr(sectattr.BottomMargin))
        self.update_attr(sectattr.HeaderDistance, sectPr.fetch_attr(sectattr.HeaderDistance))
        self.update_attr(sectattr.FooterDistance, sectPr.fetch_attr(sectattr.FooterDistance))
        self.update_attr(sectattr.ColumnsSpacing, sectPr.fetch_attr(sectattr.ColumnsSpacing))

    def validate_columns(self, warningCallback: IWarningCallback) -> None:
        from aspose.words_foss.model.sections.sectpr import SectPr

        # Resiliency for a document where custom columns are specified, but not correctly defined.
        if not self.columns_evenly_spaced:
            # WORDSNET-5054 Document contains definition (both incomplete) for two columns
            # but column count is set to 1. First step is to remove extra columns.
            while (self.columns_count > self.columns.count) and (self.columns.count > 0):
                # Remove extra columns.
                self.columns.remove_at(self.columns.count - 1)
                SectPr.warn_unexpected(warningCallback, warningstrings.ExtraColumnDefinitions)

            # WORDSNET-5054 Width for first column is missed. Write an explicit value for it.
            for i in range(self.columns.count):
                if self.columns[i].raw_width == 0:
                    # Write "magic" column width.
                    self.columns[i].raw_width = 9690
                    SectPr.warn_unexpected(warningCallback, warningstrings.ColumnWidthMissed)

            customColumnsDefinedCount = self.columns.count

            if customColumnsDefinedCount == 0:
                self.columns_evenly_spaced = True

            # WORDSNET-23855 The number of defined columns should never be less than the number
            # of columns specified, but the other way around seems to occur from time to time.
            if self.columns_count > customColumnsDefinedCount:
                self.columns_count = customColumnsDefinedCount

    @staticmethod
    def warn_unexpected(warningCallback: IWarningCallback, description: str) -> None:
        if warningCallback is not None:
            warningCallback.warning(WarningInfo(WarningType.UnexpectedContent, WarningSource.Unknown, description))
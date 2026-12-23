from __future__ import annotations

import functools
import threading
from typing import TYPE_CHECKING, Iterator, overload

from dotnet.collections import IComparer
from dotnet.exceptions import Exception
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
    from aspose.foundation.collections.generic.stringlistgeneric import StringListGeneric
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import InvalidOperationException
    from dotnet.globalization import CultureInfo
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss import resourceutil
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.formatting import tableattr
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.warnings import warningutil
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.model.formatting.paraprexpandflags import ParaPrExpandFlags
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
    from aspose.words_foss.model.document.warningsource import WarningSource
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')
    SortedIntegerListGeneric = _lazy_import(globals(), 'SortedIntegerListGeneric', 'aspose.foundation.collections.generic.sortedintegerlistgeneric', 'SortedIntegerListGeneric')
    StringListGeneric = _lazy_import(globals(), 'StringListGeneric', 'aspose.foundation.collections.generic.stringlistgeneric', 'StringListGeneric')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    resourceutil = _lazy_import(globals(), 'resourceutil', 'aspose.words_foss', 'resourceutil')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    warningutil = _lazy_import(globals(), 'warningutil', 'aspose.words_foss.model.warnings', 'warningutil')
    ImportFormatMode = _lazy_import(globals(), 'ImportFormatMode', 'aspose.words_foss.model.importing.importformatmode', 'ImportFormatMode')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')
    ParaPrExpandFlags = _lazy_import(globals(), 'ParaPrExpandFlags', 'aspose.words_foss.model.formatting.paraprexpandflags', 'ParaPrExpandFlags')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.importing.importcontext import ImportContext
    from aspose.words_foss.model.styles.latentstyles import LatentStyles
    from aspose.words_foss.model.text.paragraphformat import ParagraphFormat
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.styles.style import Style


def _get(coll, key):
    return coll[key] if coll.contains_key(key) else None


def _put(coll, key, value):
    if coll.contains_key(key):
        coll.remove(key)
    coll.add(key, value)


def _entries(coll):
    return [(coll.get_key(i), coll.get_by_index(i)) for i in range(coll.count)]


def _ordinal_compare(x: str, y: str) -> int:
    a = x.encode("utf-16-be", "surrogatepass")
    b = y.encode("utf-16-be", "surrogatepass")
    return (a > b) - (a < b)


class StyleCollection:
    FixedIstdCount = 15
    MaxFixedIstd = FixedIstdCount - 1
    MaxKnownSti2003 = 156
    MaxKnownSti2007 = 267
    VersionOfBuiltInNames2007 = 7
    NormalStyleName = "Normal"

    __all_styles_cache_2003: Document = None
    __all_styles_sync_root_2003 = threading.RLock()
    __all_styles_cache_2007: Document = None
    __all_styles_sync_root_2007 = threading.RLock()
    __all_styles_cache_2013: Document = None
    __all_styles_sync_root_2013 = threading.RLock()

    def __init__(self, doc: DocumentBase) -> None:
        from aspose.words_foss.model.styles.latentstyles import LatentStyles
        from aspose.words_foss.model.text.parapr import ParaPr
        from aspose.words_foss.model.text.runpr import RunPr
        self.__doc = doc
        self.__default_run_pr = RunPr()
        self.__default_para_pr = ParaPr()
        self.__styles_by_istd = SortedIntegerListGeneric()
        self.__styles_by_name = StringListGeneric()
        self.__built_in_styles_by_sti = SortedIntegerListGeneric()
        self.__latent_styles = LatentStyles()
        self.__default_font = None
        self.__default_paragraph_format = None
        self.__style_aliases_cache = None

    @overload
    def add(self, type: StyleType, name: str, /) -> Style: ...
    @overload
    def add(self, style: Style, /) -> None: ...
    def add(self, type: StyleType | Style, name: str = ..., /) -> Style | None:
        if name is ...:
            style = type
            if style is None:
                raise ArgumentNullException("style")
            if style.styles is not None:
                raise ArgumentException("Style already belongs to another collection of styles.")
            if self.__styles_by_name.contains_key(style.name):
                raise ArgumentException("Cannot add a style because a style with the same name already exists.")
            if style.built_in and self.__built_in_styles_by_sti.contains_key(int(style.style_identifier)):
                raise ArgumentException("Cannot add a style because a style with this identifier already exists.")
            self.__styles_by_istd.add(style.istd, style)
            self.__styles_by_name.add(style.name, style)
            if style.built_in:
                self.__built_in_styles_by_sti.add(int(style.style_identifier), style)
            style.set_styles(self)
            self.__style_aliases_cache = None
            return None
        from aspose.words_foss.model.styles.style import Style as _Style
        from aspose.words_foss.model.lists.listfactory import create_list
        from aspose.words_foss.model.lists.listtemplate import ListTemplate
        argumentutil.check_has_chars(name, "name")
        style = _Style.create(type, self.get_next_free_istd(), StyleIdentifier.User, name)
        if type == StyleType.List:
            lst = create_list(self.document.lists, ListTemplate.NumberDefault)
            lst.list_def.list_style_istd = style.istd
            style.para_pr.list_id = lst.list_id
        self.add(style)
        return style

    def add_alias(self, style: Style, alias: str) -> None:
        self.__styles_by_name.add(self.get_unique_style_name(alias), style)
        self.__style_aliases_cache = None

    @overload
    def add_copy(self, style: Style, /) -> Style: ...
    @overload
    def add_copy(self, style: Style, context: ImportContext, /) -> Style: ...
    def add_copy(self, style: Style, context: ImportContext = ..., /) -> Style:
        if context is ...:
            context = None
        if style is None:
            raise ArgumentException("Style can not be null.")
        copy = self.add_copy_core(style, context)
        if style.linked_istd != styleindex.Nil:
            linked_style = style.styles.get_by_istd(style.linked_istd, False)
            if linked_style is not None:
                linked_copy = self.add_copy_core(linked_style, context)
                copy.linked_istd = linked_copy.istd
                linked_copy.linked_istd = copy.istd
            else:
                copy.linked_istd = styleindex.Nil
        return copy

    def add_copy_core(self, style: Style, context: ImportContext) -> Style:
        from aspose.words_foss.model.document.document import Document
        dst_style = style.clone()
        if self.__styles_by_name.contains_key(style.name):
            dst_style.set_name_core(self.get_unique_style_name(style.name))
        else:
            dst_style.set_name_core(style.name)
        sti = styleindex.built_in_style_name_english(dst_style.name)
        istd_changed = False
        if sti != StyleIdentifier.User:
            istd_changed = styleindex.convert_to_built_in_style(dst_style, sti, None, False)
        else:
            dst_style.set_style_identifier(StyleIdentifier.User)
        if not istd_changed:
            dst_style.set_istd(self.get_next_free_istd())
        dst_style.next_istd = style.next_istd if styleindex.is_istd_reserved(style.next_istd) else dst_style.istd
        dst_style.based_on_istd = style.based_on_istd if styleindex.is_istd_reserved(style.based_on_istd) else styleindex.Nil
        self.add(dst_style)
        list_id = int(style.fetch_para_attr(paraattr.ListId))
        if style.type_ != StyleType.Character and list_id > 0:
            lst = style.document.lists.fetch_list_by_list_id_resolve_style_reference(list_id)
            dst_list = self.document.lists.add_copy(lst, False)
            dst_style.para_pr.list_id = dst_list.list_id
            for level in dst_list.list_levels:
                if level.para_style_istd == style.istd:
                    level.para_style_istd = dst_style.istd
        if dst_style.has_revisions and isinstance(dst_style.document, Document):
            dst_style.document.revisions.add_style_revisions(dst_style)
        src_doc = style.document
        if isinstance(src_doc, Document) and not src_doc.styles.is_builtin_styles_template:
            StyleCollection.copy_style_attributes(style, dst_style, context)
        return dst_style

    def add_for_load(self, style: Style, aliases: list[str]) -> None:
        if not StyleCollection.is_valid_style_type(style):
            self.get_by_sti(style.style_identifier, True)
            return
        if self.__styles_by_name.contains_key(style.name):
            style.set_name_core(self.get_unique_style_name(style.name))
        if style.built_in and self.__built_in_styles_by_sti.contains_key(int(style.style_identifier)):
            style.set_style_identifier(StyleIdentifier.User)
        self.add(style)
        if aliases is not None:
            for alias in aliases:
                if alias == StyleCollection.NormalStyleName and style.style_identifier != StyleIdentifier.Normal:
                    continue
                self.__styles_by_name.add(self.get_unique_style_name(alias), style)
            self.__style_aliases_cache = None

    @property
    def built_in_styles(self) -> StyleCollection:
        from aspose.words_foss.model.document.document import Document
        doc = self.document if self.document.node_type == NodeType.Document else self.document.main_document
        msw = doc.compatibility_options.msw_version
        if msw != MsWordVersionCore.Unspecified:
            if msw in (MsWordVersionCore.Word1997, MsWordVersionCore.Word2000,
                       MsWordVersionCore.Word2002, MsWordVersionCore.Word2003):
                return StyleCollection.built_in_styles_2003()
            if msw in (MsWordVersionCore.Word2007, MsWordVersionCore.Word2010):
                return StyleCollection.built_in_styles_2007()
            if msw in (MsWordVersionCore.Word2013, MsWordVersionCore.Word2016, MsWordVersionCore.Word2019):
                return StyleCollection.built_in_styles_2013()
        return StyleCollection.get_built_in_styles(self.get_load_format())

    @staticmethod
    def built_in_styles_2003() -> StyleCollection:
        if StyleCollection.__all_styles_cache_2003 is None:
            with StyleCollection.__all_styles_sync_root_2003:
                if StyleCollection.__all_styles_cache_2003 is None:
                    StyleCollection.__all_styles_cache_2003 = StyleCollection.read_built_in_styles_resource("Aspose.Words.Resources.AllStyles2003.docx")
        return StyleCollection.__all_styles_cache_2003.styles

    @staticmethod
    def built_in_styles_2007() -> StyleCollection:
        if StyleCollection.__all_styles_cache_2007 is None:
            with StyleCollection.__all_styles_sync_root_2007:
                if StyleCollection.__all_styles_cache_2007 is None:
                    StyleCollection.__all_styles_cache_2007 = StyleCollection.read_built_in_styles_resource("Aspose.Words.Resources.AllStyles2007.docx")
        return StyleCollection.__all_styles_cache_2007.styles

    @staticmethod
    def built_in_styles_2013() -> StyleCollection:
        if StyleCollection.__all_styles_cache_2013 is None:
            with StyleCollection.__all_styles_sync_root_2013:
                if StyleCollection.__all_styles_cache_2013 is None:
                    StyleCollection.__all_styles_cache_2013 = StyleCollection.read_built_in_styles_resource("Aspose.Words.Resources.AllStyles2013.docx")
        return StyleCollection.__all_styles_cache_2013.styles

    def cache_aliases(self) -> None:
        self.__style_aliases_cache = {}
        for i in range(self.__styles_by_name.count):
            style = self.__styles_by_name.get_by_index(i)
            name = self.__styles_by_name.get_key(i)
            if style.name != name:
                result = self.__style_aliases_cache.get(style)
                self.__style_aliases_cache[style] = stringutil.append_comma_separated(result, name)

    def calculate_difference(self, srcStyle: Style, dstStyle: Style, context: ImportContext) -> None:
        if styleindex.is_non_modifiable(dstStyle):
            return
        src_base_style = srcStyle.get_base_style()
        if src_base_style is not None:
            dst_base_style = self.find_locale_independent_match(src_base_style)
            if dst_base_style is not None:
                dstStyle.based_on_istd = dst_base_style.istd
            else:
                dstStyle.based_on_istd = StyleCollection.get_default_style_index(dstStyle.type_)
        StyleCollection.copy_style_attributes(srcStyle, dstStyle, context)

    def calculate_next_istd(self) -> int:
        return max(self.max_istd, StyleCollection.MaxFixedIstd) + 1

    def clear_quick_style_gallery(self) -> None:
        for style in self:
            if style.is_quick_style:
                style.is_quick_style = False
        for i in range(self.latent_styles.count):
            if self.latent_styles[i].quick_style:
                self.latent_styles[i].quick_style = False

    def clone(self, dstDoc: DocumentBase) -> StyleCollection:
        lhs = object.__new__(StyleCollection)
        lhs.__dict__.update(self.__dict__)
        lhs.__doc = dstDoc
        lhs.__default_run_pr = attrcollectionextension.clone(self.__default_run_pr)
        lhs.__default_para_pr = attrcollectionextension.clone(self.__default_para_pr)
        lhs.__styles_by_istd = SortedIntegerListGeneric()
        lhs.__styles_by_name = StringListGeneric()
        lhs.__built_in_styles_by_sti = SortedIntegerListGeneric()
        for i in range(self.__styles_by_istd.count):
            src_style = self.__styles_by_istd.get_by_index(i)
            lhs.add(src_style.clone())
        for name, src_style in _entries(self.__styles_by_name):
            if name != src_style.name:
                dst_style = lhs.get_by_name(src_style.name, False)
                lhs.__styles_by_name.add(name, dst_style)
        lhs.__latent_styles = self.__latent_styles.clone()
        lhs.__style_aliases_cache = None
        lhs.__default_font = None
        lhs.__default_paragraph_format = None
        return lhs

    @staticmethod
    def clone_formatting(srcStyle: Style, dstStyle: Style) -> None:
        dstStyle.clear_caches()
        StyleCollection.update_name_and_aliases(srcStyle, dstStyle)
        dstStyle.copy_generics(srcStyle)
        dstStyle.run_pr = attrcollectionextension.clone(srcStyle.run_pr)
        if dstStyle.type_ == StyleType.Character:
            return
        dstStyle.para_pr = attrcollectionextension.clone(srcStyle.para_pr)
        if dstStyle.type_ == StyleType.Table:
            from aspose.words_foss.model.styles.tablestyle import TableStyle
            TableStyle.clone_properties(srcStyle, dstStyle)

    def contains(self, styleIdentifier: StyleIdentifier) -> bool:
        return self.__built_in_styles_by_sti.contains_key(int(styleIdentifier))

    def copy_all(self, srcStyles: StyleCollection, context: ImportContext) -> None:
        for srcStyle in srcStyles:
            self.copy_style(srcStyle, context)

    @staticmethod
    def copy_para_pr(srcStyle: Style, dstStyle: Style, context: ImportContext) -> None:
        flags = ParaPrExpandFlags.DocumentDefaults | ParaPrExpandFlags.GlobalDefaults
        exp_para_pr = srcStyle.get_expanded_para_pr(flags)
        base_exp_para_pr = dstStyle.get_expanded_para_pr(flags | ParaPrExpandFlags.NoDirectFormatting)
        if srcStyle.para_pr.list_id != 0:
            srcStyle.document.lists.expand_direct_list(srcStyle.para_pr, base_exp_para_pr)
        keys_to_ignore = []
        if context is not None and (context.import_format_mode == ImportFormatMode.KeepDifferentStyles
                                    or context.import_format_options.force_copy_styles):
            keys_to_ignore = srcStyle.para_pr.get_keys()
        exp_para_pr.collapse(base_exp_para_pr, *keys_to_ignore)
        if exp_para_pr.is_explicitly_not_list_item:
            dstStyle.para_pr[paraattr.ListId] = 0
        dstStyle.para_pr.mirror_to(exp_para_pr, [paraattr.Istd, paraattr.ListId, paraattr.RsidP])
        dstStyle.para_pr = exp_para_pr

    @staticmethod
    def copy_run_pr(srcStyle: Style, dstStyle: Style, context: ImportContext) -> None:
        from aspose.words_foss.model.buildingblocks.glossarydocument import GlossaryDocument
        from aspose.words_foss.model.themes.theme import Theme
        src_theme = srcStyle.document.get_theme_internal()
        dst_theme = dstStyle.document.get_theme_internal()
        is_theme_fonts_different = (not Theme.theme_fonts_equals(src_theme, dst_theme)
                                    and not isinstance(srcStyle.document, GlossaryDocument)
                                    and not isinstance(dstStyle.document, GlossaryDocument))
        is_char_style_linked_in_src = (srcStyle.type_ == StyleType.Character
                                       and srcStyle.linked_istd != StyleIdentifier.Nil)
        expand_flags = StyleCollection.get_run_pr_expand_flags(dstStyle, is_char_style_linked_in_src)
        exp_run_pr = srcStyle.get_expanded_run_pr(expand_flags)
        if is_theme_fonts_different:
            Theme.apply(src_theme, exp_run_pr)
        is_character_style = (dstStyle.type_ == StyleType.Character
                              and dstStyle.linked_istd == styleindex.Nil
                              and not is_char_style_linked_in_src)
        if not is_character_style:
            base_run_pr = dstStyle.get_expanded_run_pr(expand_flags | RunPrExpandFlags.NoDirectFormatting)
            keys_to_ignore = []
            if context is not None and (context.import_format_mode == ImportFormatMode.KeepDifferentStyles
                                        or context.import_format_options.force_copy_styles):
                keys_to_ignore = srcStyle.run_pr.get_keys()
            exp_run_pr.collapse(base_run_pr, *keys_to_ignore)
        dstStyle.run_pr.mirror_to(exp_run_pr, [fontattr.Istd, fontattr.RsidR, fontattr.RsidRPr])
        dstStyle.run_pr = exp_run_pr

    def copy_style(self, srcStyle: Style, context: ImportContext) -> int:
        copied_istd = context.imported_istds[srcStyle.istd]
        if not IntToIntDictionary.is_null_substitute(copied_istd):
            return copied_istd
        dst_style = self.copy_style_core(srcStyle, context)
        if dst_style is None:
            return styleindex.Nil
        dst_style.based_on_istd = styleindex.Nil
        dst_style.next_istd = styleindex.Nil
        dst_style.linked_istd = styleindex.Nil
        if srcStyle.based_on_istd != styleindex.Nil:
            dst_style.based_on_istd = self.copy_style(srcStyle.get_base_style(), context)
        if srcStyle.linked_istd != styleindex.Nil:
            dst_style.linked_istd = self.copy_style(srcStyle.get_linked_style(), context)
        if srcStyle.next_istd != styleindex.Nil:
            dst_style.next_istd = self.copy_style(srcStyle.get_next_style(), context)
        if srcStyle.type_ in (StyleType.List, StyleType.Paragraph):
            src_list_id = srcStyle.para_pr.list_id
            if src_list_id != 0:
                dst_style.para_pr[paraattr.ListId] = self.document.lists.copy_list(src_list_id, context)
        return dst_style.istd

    @staticmethod
    def copy_style_attributes(srcStyle: Style, dstStyle: Style, context: ImportContext) -> None:
        t = srcStyle.type_
        if t == StyleType.Paragraph:
            StyleCollection.copy_run_pr(srcStyle, dstStyle, context)
            StyleCollection.copy_para_pr(srcStyle, dstStyle, context)
        elif t == StyleType.Character:
            StyleCollection.copy_run_pr(srcStyle, dstStyle, context)
        elif t == StyleType.List:
            pass
        elif t == StyleType.Table:
            StyleCollection.copy_table_style(srcStyle, dstStyle, context)
        else:
            raise ArgumentException("Unknown style type")

    def copy_style_core(self, srcStyle: Style, context: ImportContext) -> Style:
        from aspose.words_foss.model.document.document import Document
        dst_style = self.find_locale_independent_match(srcStyle)
        while dst_style is not None and dst_style.type_ != srcStyle.type_:
            src_style_same_type = srcStyle.styles.find_locale_independent_match_same_type(dst_style)
            if src_style_same_type is not None:
                StyleCollection.update_name_and_aliases(dst_style, src_style_same_type)
            else:
                warningutil.warn_data_loss(self.document.warning_callback, WarningSource.Unknown,
                                               warningstrings.CannotCopyStyle, srcStyle.name)
                context.imported_istds[srcStyle.istd] = styleindex.Nil
                return None
            dst_style = self.find_locale_independent_match(srcStyle)
        if dst_style is not None:
            StyleCollection.clone_formatting(srcStyle, dst_style)
        else:
            dst_style = srcStyle.clone()
            if self.__styles_by_istd.contains_key(dst_style.istd):
                dst_style.set_istd(self.get_next_free_istd())
            self.add(dst_style)
        context.imported_istds[srcStyle.istd] = dst_style.istd
        return dst_style

    def copy_styles_from_template(self, template: StyleCollection) -> None:
        from aspose.words_foss.model.importing.importcontext import ImportContext
        self.__default_run_pr = attrcollectionextension.clone(template.default_run_pr)
        self.__default_para_pr = attrcollectionextension.clone(template.default_para_pr)
        self.copy_all(template, ImportContext(template, self))

    @staticmethod
    def copy_table_style(srcTableStyle: Style, dstTableStyle: Style, context: ImportContext) -> None:
        from aspose.words_foss.model.styles.tablestyle import TableStyle
        StyleCollection.copy_run_pr(srcTableStyle, dstTableStyle, context)
        StyleCollection.copy_para_pr(srcTableStyle, dstTableStyle, context)
        dstTableStyle.row_pr = srcTableStyle.get_expanded_row_pr()
        dstTableStyle.cell_pr = srcTableStyle.get_expanded_cell_pr()
        dstTableStyle.table_pr = srcTableStyle.get_expanded_table_pr()
        base_style = dstTableStyle.get_base_style()
        if isinstance(base_style, TableStyle):
            if context is not None and context.import_format_mode == ImportFormatMode.KeepDifferentStyles:
                dstTableStyle.row_pr.collapse(base_style.get_expanded_row_pr(), *srcTableStyle.row_pr.get_keys())
                dstTableStyle.cell_pr.collapse(base_style.get_expanded_cell_pr(), *srcTableStyle.cell_pr.get_keys())
                dstTableStyle.table_pr.collapse(base_style.get_expanded_table_pr(), *srcTableStyle.table_pr.get_keys())
            else:
                dstTableStyle.row_pr.collapse(base_style.get_expanded_row_pr())
                dstTableStyle.cell_pr.collapse(base_style.get_expanded_cell_pr())
                dstTableStyle.table_pr.collapse(base_style.get_expanded_table_pr())

    @property
    def count(self) -> int:
        return self.__styles_by_istd.count

    @property
    def default_font(self) -> Font:
        if self.__default_font is None:
            from aspose.words_foss.model.text.font import Font
            self.__default_font = Font(self.default_run_pr, self.__doc)
        return self.__default_font

    @property
    def default_para_pr(self) -> ParaPr:
        return self.__default_para_pr

    @property
    def default_paragraph_format(self) -> ParagraphFormat:
        if self.__default_paragraph_format is None:
            from aspose.words_foss.model.text.paragraphformat import ParagraphFormat
            self.__default_paragraph_format = ParagraphFormat(self.default_para_pr, self)
        return self.__default_paragraph_format

    @property
    def default_run_pr(self) -> RunPr:
        return self.__default_run_pr

    @default_run_pr.setter
    def default_run_pr(self, value: RunPr) -> None:
        self.__default_run_pr = value

    @property
    def document(self) -> DocumentBase:
        return self.__doc

    def ensure_minimum(self) -> None:
        self.ensure_reserved_valid(StyleIdentifier.Normal, "Normal")
        self.ensure_reserved_valid(StyleIdentifier.DefaultParagraphFont, "Default Paragraph Font")

    def ensure_reserved_valid(self, sti: StyleIdentifier, styleName: str) -> None:
        style = self.get_by_name(styleName, False)
        if style is not None and style.style_identifier != sti:
            style.set_name_core(self.get_unique_style_name(styleName), True)
        istd = styleindex.style_identifier_to_istd(sti)
        style = self.get_by_istd(istd, True)
        if style.style_identifier != sti:
            style.set_istd(self.get_next_free_istd(), True)
            self.get_by_sti(sti, True)

    @staticmethod
    def expand_style(style: Style, removedStyle: Style) -> None:
        t = removedStyle.type_
        if t == StyleType.Character:
            style.run_pr = style.get_expanded_run_pr(RunPrExpandFlags.Normal)
        elif t == StyleType.Paragraph:
            style.run_pr = style.get_expanded_run_pr(RunPrExpandFlags.Normal)
            style.para_pr = style.get_expanded_para_pr(ParaPrExpandFlags.DocumentDefaults)
        elif t == StyleType.Table:
            style.row_pr = style.get_expanded_row_pr()
            style.cell_pr = style.get_expanded_cell_pr()
            style.table_pr = style.get_expanded_table_pr()
            style.run_pr = style.get_expanded_run_pr(RunPrExpandFlags.Normal)
            style.para_pr = style.get_expanded_para_pr(ParaPrExpandFlags.DocumentDefaults)
        elif t == StyleType.List:
            pass
        else:
            raise ArgumentException("Unexpected style type.")

    def fetch_by_istd(self, istd: int, defaultIstd: int) -> Style:
        style = self.get_by_istd(istd, istd <= StyleCollection.MaxFixedIstd)
        if style is not None:
            return style
        style = self.get_by_istd(defaultIstd, defaultIstd <= StyleCollection.MaxFixedIstd)
        if style is not None:
            return style
        raise InvalidOperationException("Cannot find a style with this istd.")

    def fetch_by_name(self, name: str) -> Style:
        style = self.get_by_name(name, True)
        if style is None:
            raise InvalidOperationException(f"Cannot find style '{name}'.")
        return style

    def fetch_by_sti(self, sti: StyleIdentifier) -> Style:
        style = self.get_by_sti(sti, True)
        if style is None:
            raise InvalidOperationException("Cannot find a style with this style identifier.")
        return style

    def find_equal_style(self, srcStyle: Style) -> Style:
        for style in self:
            if style is srcStyle:
                continue
            if srcStyle.equals(style):
                return style
        return None

    def find_locale_independent_match(self, srcStyle: Style) -> Style:
        if srcStyle.built_in:
            dst_style = self.get_by_sti(srcStyle.style_identifier, False)
            if dst_style is not None:
                return dst_style
        return self.get_by_name(srcStyle.name, False)

    def find_locale_independent_match_same_type(self, srcStyle: Style) -> Style:
        if srcStyle.built_in:
            dst_style = self.get_by_sti(srcStyle.style_identifier, False)
            if dst_style is not None and dst_style.type_ == srcStyle.type_:
                return dst_style
        return self.get_by_name_same_type(srcStyle)

    def fix_balloon_styles(self) -> None:
        style = self.get_by_sti(StyleIdentifier.BalloonText, False)
        if style is None:
            return
        StyleCollection.remove_zero_font_size(style.run_pr, fontattr.Size)
        StyleCollection.remove_zero_font_size(style.run_pr, fontattr.SizeBi)
        style = self.get_by_istd(style.linked_istd, False)
        if style is None:
            return
        StyleCollection.remove_zero_font_size(style.run_pr, fontattr.Size)
        StyleCollection.remove_zero_font_size(style.run_pr, fontattr.SizeBi)

    def fix_up_based_on_styles(self) -> None:
        temp = list(self)
        for style in temp:
            style.fix_up_based_on_missing()
        for style in temp:
            style.fix_up_based_on_circular_references()

    def fix_up_case_issue(self) -> None:
        normal_style = self.get_by_name("Normal", False)
        if normal_style is not None or self.get_by_sti(StyleIdentifier.Normal, False) is not None:
            return
        for name, style in _entries(self.__styles_by_name):
            if (style.based_on_istd == styleindex.Nil and style.base_style_name == ""
                    and CultureInfo.invariant_culture.text_info.to_upper(name) == "NORMAL"):
                normal_style = style
                break
        if normal_style is not None:
            normal_style.set_name_core("Normal", True)
            normal_style.set_style_identifier(StyleIdentifier.Normal, True)

    def get_aliases(self, style: Style, isIncludeName: bool) -> str:
        if self.__style_aliases_cache is None:
            self.cache_aliases()
        aliases = self.__style_aliases_cache.get(style)
        if not stringutil.has_chars(aliases):
            aliases = ""
        if isIncludeName:
            return stringutil.append_comma_separated(style.name, aliases)
        return aliases

    def get_built_in_style_prototype(self, sti: StyleIdentifier) -> Style:
        prototype = self.built_in_styles.get_by_sti(sti, False)
        if prototype is None:
            prototype = StyleCollection.built_in_styles_2013().get_by_sti(sti, False)
            if prototype is None:
                prototype = StyleCollection.built_in_styles_2007().get_by_sti(sti, False)
            if prototype is None:
                prototype = StyleCollection.built_in_styles_2003().get_by_sti(sti, False)
        return prototype

    @staticmethod
    def get_built_in_styles(loadFormat: LoadFormat) -> StyleCollection:
        if loadFormat in (LoadFormat.Docx, LoadFormat.Docm, LoadFormat.Dotx, LoadFormat.Dotm,
                          LoadFormat.FlatOpc, LoadFormat.FlatOpcMacroEnabled,
                          LoadFormat.FlatOpcTemplate, LoadFormat.FlatOpcTemplateMacroEnabled):
            return StyleCollection.built_in_styles_2007()
        return StyleCollection.built_in_styles_2003()

    def get_by_istd(self, istd: int, isAllowAutoCreate: bool) -> Style:
        style = _get(self.__styles_by_istd, istd)
        if style is None and isAllowAutoCreate:
            prototype = self.built_in_styles.get_by_istd(istd, False)
            if prototype is not None:
                style = self.import_style(prototype)
        return style

    def get_by_name(self, name: str, isAllowAutoCreate: bool) -> Style:
        argumentutil.check_not_null(name, "name")
        style = _get(self.__styles_by_name, name)
        if style is None and isAllowAutoCreate:
            from aspose.words_foss.model.styles import styleconvertutil
            if (styleconvertutil.xml_to_style_identifier(styleconvertutil.style_name_to_xml(name)) == StyleIdentifier.User
                    and styleconvertutil.xml_to_style_identifier(name) == StyleIdentifier.User
                    and styleconvertutil.xml_to_style_identifier(name.lower()) == StyleIdentifier.User):
                return style
            prototype = self.built_in_styles.get_by_name(name, False)
            if prototype is None:
                prototype = StyleCollection.built_in_styles_2013().get_by_name(name, False)
                if prototype is None:
                    prototype = StyleCollection.built_in_styles_2007().get_by_name(name, False)
                if prototype is None:
                    prototype = StyleCollection.built_in_styles_2003().get_by_name(name, False)
            if prototype is not None and prototype.built_in:
                style = self.import_style(prototype)
        return style

    def get_by_name_same_type(self, srcStyle: Style) -> Style:
        for i in range(self.__styles_by_name.count):
            style_name = self.__styles_by_name.get_key(i)
            if style_name == srcStyle.name or arrayutil.contains(srcStyle.aliases, style_name):
                dst_style = self.__styles_by_name.get_by_index(i)
                if dst_style.type_ == srcStyle.type_:
                    return dst_style
        return None

    def get_by_sti(self, sti: StyleIdentifier, isAllowAutoCreate: bool) -> Style:
        if sti == StyleIdentifier.User:
            raise ArgumentException("Cannot return user defined styles by style identifier.")
        style = _get(self.__built_in_styles_by_sti, int(sti))
        if style is None and isAllowAutoCreate:
            prototype = self.get_built_in_style_prototype(sti)
            if prototype is not None:
                style = self.import_style(prototype)
        return style

    @staticmethod
    def get_default_style_index(styleType: StyleType) -> int:
        if styleType == StyleType.Character:
            return styleindex.DefaultParagraphFont
        if styleType == StyleType.Paragraph:
            return styleindex.Normal
        if styleType == StyleType.Table:
            return styleindex.TableNormal
        return styleindex.Nil

    def get_dst_based_on_istd(self, srcStyle: Style, context: ImportContext) -> int:
        src_base_style = srcStyle.get_base_style()
        dst_based_on_istd = context.imported_istds[src_base_style.istd]
        if dst_based_on_istd == -2147483648:
            if styleindex.is_non_modifiable(src_base_style):
                dst_base_style = self.get_by_sti(src_base_style.style_identifier, False)
            else:
                dst_base_style = self.find_locale_independent_match(src_base_style)
                if dst_base_style is None and context.import_format_mode == ImportFormatMode.KeepDifferentStyles:
                    dst_base_style = self.find_equal_style(src_base_style)
            if dst_base_style is not None:
                dst_based_on_istd = dst_base_style.istd
        if IntToIntDictionary.is_null_substitute(dst_based_on_istd):
            return styleindex.Nil
        return dst_based_on_istd

    def get_enumerator(self) -> Iterator[Style]:
        result = []
        for name, style in _entries(self.__styles_by_name):
            if style.name == name:
                result.append(style)
        comparer = StyleCollection.ComparerByName()
        result.sort(key=functools.cmp_to_key(comparer.compare))
        return iter(result)

    def __iter__(self):
        return iter(self.get_enumerator())

    def get_load_format(self) -> LoadFormat:
        # a GlossaryDocument has no load format of its own: DOCX, as in the port (no attribute read keeps imports lazy)
        return getattr(self.__doc, "_Document__original_load_format", LoadFormat.Docx)

    def get_next_free_istd(self) -> int:
        if not self.has_free_istd():
            raise InvalidOperationException("There are too many styles in the document.")
        return self.calculate_next_istd()

    @staticmethod
    def get_run_pr_expand_flags(dstStyle: Style, isStyleLinkedInSource: bool) -> RunPrExpandFlags:
        expand_flags = RunPrExpandFlags.DocumentDefaults | RunPrExpandFlags.GlobalDefaults
        if dstStyle.type_ != StyleType.Character or dstStyle.linked_istd != styleindex.Nil:
            return expand_flags
        if not isStyleLinkedInSource:
            expand_flags = RunPrExpandFlags.Normal
        return expand_flags

    def get_unique_style_name(self, name: str) -> str:
        unique_name = name
        i = 0
        while self.__styles_by_name.contains_key(unique_name):
            unique_name = f"{name}_{i}"
            i += 1
        return unique_name

    def has_free_istd(self) -> bool:
        return self.calculate_next_istd() < styleindex.Limit

    @staticmethod
    def import_list_definition(context: ImportContext, srcStyle: Style, dstStyle: Style) -> None:
        if srcStyle.para_pr.list_id == 0:
            return
        src_list_id = srcStyle.para_pr.list_id
        dst_list_id = context.dst_lists.import_list(context, src_list_id)
        dstStyle.para_pr.list_id = dst_list_id
        if dstStyle.type_ == StyleType.List:
            dstStyle.list.list_def.list_style_istd = dstStyle.istd

    def import_related_styles(self, srcStyle: Style, dstStyle: Style, context: ImportContext) -> None:
        if srcStyle.based_on_istd != styleindex.Nil:
            dstStyle.based_on_istd = self.get_dst_based_on_istd(srcStyle, context)
        if srcStyle.type_ in (StyleType.List, StyleType.Paragraph):
            StyleCollection.import_list_definition(context, srcStyle, dstStyle)
        if srcStyle.next_istd != styleindex.Nil:
            dstStyle.next_istd = self.import_style(context, srcStyle.get_next_style()).istd
        if srcStyle.linked_istd != styleindex.Nil:
            dstStyle.linked_istd = self.import_style(context, srcStyle.get_linked_style()).istd

    @overload
    def import_style(self, srcStyle: Style, /) -> Style: ...
    @overload
    def import_style(self, context: ImportContext, srcStyle: Style, /) -> Style: ...
    def import_style(self, srcStyle: Style | ImportContext, srcStyle_2: Style = ..., /) -> Style:
        from aspose.words_foss.model.importing.importcontext import ImportContext
        if srcStyle_2 is ...:
            style = srcStyle
            context = ImportContext(style.document, self.document, ImportFormatMode.UseDestinationStyles)
        else:
            context = srcStyle
            style = srcStyle_2
        if style is None:
            raise ArgumentNullException("srcStyle")
        if style.styles is self:
            return style
        if style.based_on_istd != styleindex.Nil:
            dst_based_on_istd = self.get_dst_based_on_istd(style, context)
            if dst_based_on_istd == styleindex.Nil:
                self.import_style(context, style.get_base_style())
        if context.is_imported(style):
            return self.get_by_istd(context.imported_istds[style.istd], False)
        mode = context.import_format_mode
        if mode in (ImportFormatMode.UseDestinationStyles, ImportFormatMode.KeepDifferentStyles):
            return self.import_style_use_destination_styles(context, style)
        if mode == ImportFormatMode.KeepSourceFormatting:
            return self.import_style_keep_source_formatting(context, style)
        raise InvalidOperationException("Unknown import format action.")

    def import_style_keep_source_formatting(self, context: ImportContext, srcStyle: Style) -> Style:
        from aspose.words_foss.model.themes import themecolorupdater
        from aspose.words_foss.model.themes.theme import Theme
        if styleindex.is_non_modifiable(srcStyle):
            dst_style = self.get_by_sti(srcStyle.style_identifier, False)
            if dst_style is not None:
                return dst_style
        dst_style = srcStyle.clone()
        if context.is_theme_fonts_different:
            Theme.apply(context.src_doc.get_theme_internal(), dst_style.run_pr)
        if context.is_theme_colors_different:
            themecolorupdater.update(dst_style, context.dst_doc.get_theme_internal())
        if self.find_locale_independent_match(srcStyle) is None:
            if srcStyle.istd > StyleCollection.MaxFixedIstd:
                dst_style.set_istd(self.get_next_free_istd())
        else:
            dst_style.set_name_core(self.get_unique_style_name(srcStyle.name))
            dst_style.set_istd(self.get_next_free_istd())
            dst_style.set_style_identifier(StyleIdentifier.User)
        self.add(dst_style)
        context.imported_istds[srcStyle.istd] = dst_style.istd
        dst_style.based_on_istd = styleindex.Nil
        dst_style.next_istd = styleindex.Nil
        dst_style.linked_istd = styleindex.Nil
        self.import_related_styles(srcStyle, dst_style, context)
        if not context.src_styles.is_builtin_styles_template:
            self.calculate_difference(srcStyle, dst_style, context)
        return dst_style

    def import_style_use_destination_styles(self, context: ImportContext, srcStyle: Style) -> Style:
        dst_style = self.find_locale_independent_match(srcStyle)
        if dst_style is not None:
            if context.import_format_mode == ImportFormatMode.UseDestinationStyles:
                return dst_style
            dst_style_imported = self.import_style_keep_source_formatting(context, srcStyle)
            if context.import_format_options.keep_source_numbering:
                return dst_style_imported
            dst_style = self.find_equal_style(dst_style_imported)
            if dst_style is None:
                return dst_style_imported
            dst_style_imported.remove()
            context.imported_istds[srcStyle.istd] = dst_style.istd
            if srcStyle.linked_istd != styleindex.Nil:
                context.imported_istds[srcStyle.linked_istd] = dst_style.linked_istd
            return dst_style
        return self.import_style_keep_source_formatting(context, srcStyle)

    @property
    def is_builtin_styles_template(self) -> bool:
        return (self.__doc is StyleCollection.__all_styles_cache_2003
                or self.__doc is StyleCollection.__all_styles_cache_2007
                or self.__doc is StyleCollection.__all_styles_cache_2013)

    @property
    def is_expand_document_defaults_needed(self) -> bool:
        if len(self.__default_para_pr.get_keys()) > 0:
            return True
        for key in self.__default_run_pr.get_keys():
            if not StyleCollection.is_ignorable_default_run_attr(key):
                return True
        return False

    @staticmethod
    def is_ignorable_default_run_attr(key: int) -> bool:
        return key in (fontattr.NameAscii, fontattr.NameFarEast, fontattr.NameOther,
                       fontattr.NameBi, fontattr.LocaleId, fontattr.LocaleIdFarEast,
                       fontattr.LocaleIdBi)

    @staticmethod
    def is_valid_style_type(style: Style) -> bool:
        sti = style.style_identifier
        if sti == StyleIdentifier.DefaultParagraphFont:
            return style.type_ == StyleType.Character
        if sti == StyleIdentifier.Normal:
            return style.type_ == StyleType.Paragraph
        if sti == StyleIdentifier.TableNormal:
            return style.type_ == StyleType.Table
        return True

    @property
    def latent_styles(self) -> LatentStyles:
        return self.__latent_styles

    @property
    def max_istd(self) -> int:
        n = self.__styles_by_istd.count
        return self.__styles_by_istd.get_key(n - 1) if n > 0 else -1

    def process_char_style(self, istd: int, newIstd: int) -> None:
        for para in self.document.get_child_nodes(NodeType.Paragraph, True):
            StyleCollection.update_run_pr(para.paragraph_break_run_pr, istd, newIstd)
            for run in para.runs:
                StyleCollection.update_run_pr(run.run_pr, istd, newIstd)

    def process_list_style(self, style: Style, istd: int, newIstd: int) -> None:
        for para in self.document.get_child_nodes(NodeType.Paragraph, True):
            para_pr = para.para_pr
            if para_pr.list_id != 0 and para.list_format.list.style is not None \
                    and para.list_format.list.style.istd == istd:
                if newIstd == -1:
                    para_pr.remove(paraattr.ListId)
                    para_pr.remove(paraattr.ListLevel)
                else:
                    para_pr[paraattr.ListId] = style.list.list_id

    def process_para_style(self, istd: int, newIstd: int) -> None:
        for para in self.document.get_child_nodes(NodeType.Paragraph, True):
            para_pr = para.para_pr
            if para_pr.istd == istd:
                if newIstd == -1:
                    para_pr.remove(paraattr.Istd)
                else:
                    para_pr[paraattr.Istd] = newIstd

    def process_table_style(self, istd: int, newIstd: int) -> None:
        for row in self.document.get_child_nodes(NodeType.Row, True):
            table_pr = row.table_pr
            if table_pr.istd == istd:
                if newIstd == -1:
                    table_pr.remove(tableattr.Istd)
                else:
                    table_pr[tableattr.Istd] = newIstd

    @staticmethod
    def read_built_in_styles_resource(resourceName: str) -> Document:
        from aspose.words_foss import _builtin_resources
        stored = _builtin_resources.load_styles(resourceName)
        if stored is not None:
            return stored
        return StyleCollection._read_built_in_styles_resource_port(resourceName)

    @staticmethod
    def _read_built_in_styles_resource_port(resourceName: str) -> Document:
        from aspose.words_foss.model.document.document import Document
        from aspose.words_foss.model.loading.loadoptions import LoadOptions
        try:
            with resourceutil.fetch_resource_stream(resourceName) as stream:
                load_options = LoadOptions()
                load_options.load_format = LoadFormat.Docx
                doc = Document(stream, load_options, False)
                doc.styles.remove_locale_ids_from_styles()
                return doc
        except Exception as e:
            raise InvalidOperationException("Cannot load built in styles from an embedded resource.", e)

    def remove(self, styleName: str) -> None:
        removed_style = self.get_by_name(styleName, False)
        if removed_style is None:
            raise ArgumentException("Style not found.")
        linked_style = removed_style.get_linked_style()
        linked_style_links_count = 0
        for style in self:
            if style.based_on_istd == removed_style.istd:
                StyleCollection.expand_style(style, removed_style)
                style.based_on_istd = StyleCollection.get_default_style_index(style.type_)
                if style.type_ == StyleType.Paragraph and style.next_istd == removed_style.istd:
                    style.next_istd = style.istd
            else:
                if style.type_ == StyleType.Paragraph and style.next_istd == removed_style.istd:
                    style.next_istd = styleindex.Normal
            if linked_style is not None and style.linked_istd == linked_style.istd:
                linked_style_links_count += 1
        self.update_dom_with_istd(removed_style, removed_style.istd, -1)
        if removed_style.has_revisions:
            from aspose.words_foss.model.document.document import Document
            if isinstance(removed_style.document, Document):
                removed_style.document.revisions.remove(removed_style)
        self.remove_core(removed_style)
        if linked_style is not None and linked_style_links_count == 1:
            linked_style.linked_istd = styleindex.Nil
            self.remove(linked_style.name)

    def remove_aliases(self, style: Style) -> None:
        self.remove_from_by_name_list(style)
        self.__styles_by_name.add(style.name, style)
        self.__style_aliases_cache = None

    def remove_core(self, style: Style) -> None:
        if self.built_in_styles.get_by_name(style.name, False) is not None:
            self.__built_in_styles_by_sti.remove(int(style.style_identifier))
        self.__styles_by_istd.remove(style.istd)
        self.remove_from_by_name_list(style)
        self.__style_aliases_cache = None

    def remove_from_by_name_list(self, style: Style) -> None:
        for i in range(self.__styles_by_name.count - 1, -1, -1):
            if self.__styles_by_name.get_by_index(i) is style:
                self.__styles_by_name.remove_at(i)

    def remove_locale_ids_from_styles(self) -> None:
        for style in self:
            run_pr = style.run_pr
            run_pr.remove(fontattr.LocaleId)
            run_pr.remove(fontattr.LocaleIdBi)
            run_pr.remove(fontattr.LocaleIdFarEast)

    @staticmethod
    def remove_zero_font_size(runPr: RunPr, key: int) -> None:
        if runPr.contains(key):
            if int(runPr[key]) == 0:
                runPr.remove(key)

    def update_dom_with_istd(self, style: Style, istd: int, newIstd: int) -> None:
        t = style.type_
        if t == StyleType.Character:
            self.process_char_style(istd, newIstd)
        elif t == StyleType.Paragraph:
            self.process_para_style(istd, newIstd)
        elif t == StyleType.List:
            self.process_list_style(style, istd, newIstd)
        elif t == StyleType.Table:
            self.process_table_style(istd, newIstd)
        else:
            raise InvalidOperationException("Unknown style type.")

    def update_from_template(self, template: Document) -> None:
        from aspose.words_foss.model.importing.importcontext import ImportContext
        from aspose.words_foss.model.styles.tablestyle import TableStyle
        from aspose.words_foss.model.themes.theme import Theme
        context = ImportContext(template, self.document, ImportFormatMode.UseDestinationStyles)
        themes_equal = Theme.theme_fonts_equals(self.document.get_theme_internal(), template.get_theme_internal())
        for dst_style in self.document.styles:
            styles = template.styles
            src_style = styles.find_locale_independent_match(dst_style)
            if src_style is None:
                continue
            if dst_style.style_identifier == StyleIdentifier.Normal:
                dst_style.run_pr = attrcollectionextension.clone(styles.default_run_pr)
                dst_style.para_pr = attrcollectionextension.clone(styles.default_para_pr)
                src_style.run_pr.expand_to(dst_style.run_pr)
                src_style.para_pr.expand_to(dst_style.para_pr)
            else:
                dst_style.run_pr = attrcollectionextension.clone(src_style.run_pr)
                dst_style.para_pr = attrcollectionextension.clone(src_style.para_pr)
                if dst_style.para_pr.list_id != 0:
                    dst_style.para_pr.list_id = context.dst_lists.import_list(context, src_style.para_pr.list_id)
                dst_table_style = dst_style if isinstance(dst_style, TableStyle) else None
                src_table_style = src_style if isinstance(src_style, TableStyle) else None
                if dst_table_style is not None and src_table_style is not None:
                    dst_table_style.table_pr = attrcollectionextension.clone(src_table_style.table_pr)
                    dst_table_style.clear_conditional_styles()
                    for conditional_style in src_table_style.conditional_styles.defined_styles:
                        dst_table_style.add_conditional_style(conditional_style.clone())
            if not themes_equal:
                Theme.apply(template.get_theme_internal(), dst_style.run_pr)

    @overload
    def update_istd_map(self, style: Style, oldIstd: int, newIstd: int, /) -> None: ...
    @overload
    def update_istd_map(self) -> None: ...
    def update_istd_map(self, style: Style = ..., oldIstd: int = ..., newIstd: int = ..., /) -> None:
        if style is ...:
            new_styles_by_istd = SortedIntegerListGeneric(self.__styles_by_istd.count)
            for i in range(self.__styles_by_istd.count):
                st = self.__styles_by_istd.get_by_index(i)
                new_styles_by_istd.add(st.istd, st)
            self.__styles_by_istd = new_styles_by_istd
            return
        self.__styles_by_istd.remove(oldIstd)
        _put(self.__styles_by_istd, newIstd, style)
        self.update_model_with_istd(style, oldIstd, newIstd)

    def update_model_with_istd(self, newStyle: Style, istd: int, newIstd: int) -> None:
        self.update_styles(istd, newIstd)
        self.update_dom_with_istd(newStyle, istd, newIstd)

    @staticmethod
    def update_name_and_aliases(srcStyle: Style, dstStyle: Style) -> None:
        dst_styles = dstStyle.styles
        dst_styles.remove_from_by_name_list(dstStyle)
        _put(dst_styles.__styles_by_name, srcStyle.name, dstStyle)
        for alias in srcStyle.aliases:
            _put(dst_styles.__styles_by_name, alias, dstStyle)
        if dst_styles.__style_aliases_cache is not None:
            src_cache = srcStyle.styles.__style_aliases_cache
            if src_cache is not None and srcStyle in src_cache:
                dst_styles.__style_aliases_cache[dstStyle] = src_cache[srcStyle]
            else:
                dst_styles.__style_aliases_cache.pop(dstStyle, None)

    def update_name_map(self, newStyle: Style, oldName: str, newName: str) -> None:
        self.__styles_by_name.remove(oldName)
        old_style = _get(self.__styles_by_name, newName)
        _put(self.__styles_by_name, newName, newStyle)
        if old_style is not None and old_style is not newStyle and old_style.name == newName:
            self.remove_from_by_name_list(old_style)
        self.__style_aliases_cache = None

    @staticmethod
    def update_run_pr(runPr: RunPr, istd: int, newIstd: int) -> None:
        if runPr.istd == istd:
            if newIstd == -1:
                runPr.remove(fontattr.Istd)
            else:
                runPr[fontattr.Istd] = newIstd

    def update_sti_map(self, style: Style, oldSti: StyleIdentifier, newSti: StyleIdentifier) -> None:
        if style.built_in:
            self.__built_in_styles_by_sti.remove(int(oldSti))
        if newSti != StyleIdentifier.User:
            _put(self.__built_in_styles_by_sti, int(newSti), style)

    def update_styles(self, istd: int, newIstd: int) -> None:
        for style in self:
            if style.based_on_istd == istd:
                style.based_on_istd = newIstd
            if style.next_istd == istd:
                style.next_istd = newIstd
            if style.linked_istd == istd:
                style.linked_istd = newIstd

    def validate(self) -> None:
        self.fix_balloon_styles()
        table_normal = self.get_by_name("Table Normal", False)
        if table_normal is not None and table_normal.type_ != StyleType.Table:
            self.remove_core(table_normal)

    def __getitem__(self, name: str | StyleIdentifier | int) -> Style:
        if isinstance(name, str):
            return self.get_by_name(name, True)
        if isinstance(name, StyleIdentifier):
            return self.get_by_sti(name, True)
        return self.__styles_by_istd.get_by_index(name)

    class ComparerByName(IComparer):
        def compare(self, x: Style, y: Style) -> int:
            return _ordinal_compare(x.name, y.name)


from inspect import getattr_static as _static

StyleCollection.add = _api.keywords(_static(StyleCollection, 'add'), False, [['type', 'name'], ['style']])
StyleCollection.add_copy = _api.keywords(_static(StyleCollection, 'add_copy'), False, [['style'], ['style', 'context']])
StyleCollection.get_by_name = _api.keywords(_static(StyleCollection, 'get_by_name'), False, [['name', 'isAllowAutoCreate']])
StyleCollection.get_by_name = _api.indexer(_static(StyleCollection, 'get_by_name'))
StyleCollection.get_by_style_identifier = _api.indexer(None)

from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
    from aspose.foundation.collections.bidirectionalmaps.inttointbidirectionalmap import IntToIntBidirectionalMap
    from aspose.words_foss.model.text.complexfontname import ComplexFontName
    from dotnet.collections import SortedList
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.document.importformatoptions import ImportFormatOptions
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.themes.theme import Theme
    from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')
    IntToIntBidirectionalMap = _lazy_import(globals(), 'IntToIntBidirectionalMap', 'aspose.foundation.collections.bidirectionalmaps.inttointbidirectionalmap', 'IntToIntBidirectionalMap')
    ComplexFontName = _lazy_import(globals(), 'ComplexFontName', 'aspose.words_foss.model.text.complexfontname', 'ComplexFontName')
    SortedList = _lazy_import(globals(), 'SortedList', 'dotnet.collections', 'SortedList')
    ImportFormatMode = _lazy_import(globals(), 'ImportFormatMode', 'aspose.words_foss.model.importing.importformatmode', 'ImportFormatMode')
    ImportFormatOptions = _lazy_import(globals(), 'ImportFormatOptions', 'aspose.words_foss.model.document.importformatoptions', 'ImportFormatOptions')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    Theme = _lazy_import(globals(), 'Theme', 'aspose.words_foss.model.themes.theme', 'Theme')

if TYPE_CHECKING:
    from aspose.words_foss.model.lists.listcollection import ListCollection
    from aspose.words_foss.model.styles.stylecollection import StyleCollection


class ImportContext:
    @overload
    def __init__(self, srcStyles: StyleCollection, dstStyles: StyleCollection, /) -> None: ...

    @overload
    def __init__(self, srcDoc: DocumentBase, dstDoc: DocumentBase, importFormatMode: ImportFormatMode, /) -> None: ...

    @overload
    def __init__(self, srcDoc: DocumentBase, dstDoc: DocumentBase, importFormatMode: ImportFormatMode, importFormatOptions: ImportFormatOptions, /) -> None: ...

    @overload
    def __init__(self, srcDoc: DocumentBase, dstDoc: DocumentBase, importFormatMode: ImportFormatMode, importFormatOptions: ImportFormatOptions, importedIstds: IntToIntBidirectionalMap, /) -> None: ...

    def __init__(self, srcStyles: StyleCollection | DocumentBase, dstStyles: StyleCollection | DocumentBase, importFormatMode: ImportFormatMode = ..., importFormatOptions: ImportFormatOptions = ..., importedIstds: IntToIntBidirectionalMap = ..., /) -> None:
        # this(srcStyles.Document, dstStyles.Document, ImportFormatMode.KeepSourceFormatting)
        if importFormatMode is ...:
            srcDoc = srcStyles.document
            dstDoc = dstStyles.document
            importFormatMode = ImportFormatMode.KeepSourceFormatting
        else:
            srcDoc = srcStyles
            dstDoc = dstStyles

        # An argument left out is null in C#.
        if importFormatOptions is ...:
            importFormatOptions = None
        if importedIstds is ...:
            importedIstds = None

        from aspose.words_foss.model.document.document import Document

        # Field initializers, in declaration order.
        self.__imported_list_ids: IntToIntDictionary = IntToIntDictionary()
        self.__imported_list_def_ids: IntToIntDictionary = IntToIntDictionary()
        self.__imported_picture_bullet_ids: IntToIntDictionary = IntToIntDictionary()
        self.__imported_comment_ids: IntToIntDictionary = IntToIntDictionary()
        self.__imported_sdt_ids: IntToIntDictionary = IntToIntDictionary()
        self.__non_reusable_list_def_id: int = 9223372036854775807
        self.__topmost_node: Node = None
        self.__theme_difference: SortedList[ThemeFontCore, str] = SortedList()


        self.__src_doc: DocumentBase = srcDoc
        self.__dst_doc: DocumentBase = dstDoc
        self.__import_format_mode: ImportFormatMode = importFormatMode

        self.__import_format_options: ImportFormatOptions = importFormatOptions
        if self.__import_format_options is None:
            # WORDSNET-24169 Use "UseExistingLists" by default to avoid creating new lists and list definitions.
            options = ImportFormatOptions()
            options.use_existing_lists = True
            self.__import_format_options = options

        self.__imported_istds: IntToIntBidirectionalMap = (
            importedIstds if importedIstds is not None else IntToIntBidirectionalMap()
        )

        # It seems, Word relies on the original state of themes,
        # so it should be called here before any changes to themes were made.

        # AM. I think we should not compensate theme difference if node is imported from glossary.
        if isinstance(srcDoc, Document) or isinstance(dstDoc, Document):
            self.calculate_theme_difference(srcDoc.get_theme_internal(), dstDoc.get_theme_internal())

        self.__is_theme_colors_different: bool = not Theme.theme_colors_equals(
            srcDoc.get_theme_internal(), dstDoc.get_theme_internal()
        )

    def apply_theme_difference(self, runPr: RunPr) -> None:
        from aspose.words_foss.model.themes import themecolorupdater

        if self.is_theme_fonts_different:
            for key in RunPr.FontNameAttributes:
                if runPr.contains(key):
                    office_font: ComplexFontName = runPr[key]

                    if office_font.is_theme_font and self.__theme_difference.contains_key(office_font.theme_font_core):
                        runPr.set_attr(key, ComplexFontName.from_name(self.__theme_difference[office_font.theme_font_core]))

        if self.is_theme_colors_different:
            # In common both Color and ThemeColor are present, so we may need to just delete ThemeColor.
            # But it will be incorrect if only ThemeColor specified. We need to correctly resolve this color.

            if not runPr.contains(fontattr.Color):
                themecolorupdater.update(runPr, self.dst_doc.get_theme_internal())

            runPr.remove(fontattr.ThemeColor)

    def calculate_theme_difference(self, srcTheme: Theme, dstTheme: Theme) -> None:
        # The same document, nothing to do.
        if srcTheme is dstTheme:
            return

        for theme_font in RunPr.ThemeFontAttrs:
            office_font_a = ComplexFontName.from_theme(theme_font)
            office_font_b = ComplexFontName.from_theme(theme_font)

            # Fonts are different, save resolved value.
            if office_font_a.resolve(srcTheme) != office_font_b.resolve(dstTheme):
                self.__theme_difference[theme_font] = office_font_a.resolve(srcTheme)

    def can_reuse_list_def_id(self, listDefId: int) -> bool:
        # WORDSNET-17534 The new ImportFormatOptions.KeepSourceNumbering option is introduced.
        return (not self.__import_format_options.keep_source_numbering) and (self.__non_reusable_list_def_id != listDefId)

    @property
    def dst_doc(self) -> DocumentBase:
        return self.__dst_doc

    @property
    def dst_lists(self) -> 'ListCollection':
        return self.__dst_doc.lists

    @property
    def dst_styles(self) -> 'StyleCollection':
        return self.__dst_doc.styles

    @property
    def import_format_mode(self) -> ImportFormatMode:
        return self.__import_format_mode

    @import_format_mode.setter
    def import_format_mode(self, value: ImportFormatMode) -> None:
        self.__import_format_mode = value

    @property
    def import_format_options(self) -> ImportFormatOptions:
        return self.__import_format_options

    @property
    def imported_comment_ids(self) -> IntToIntDictionary:
        return self.__imported_comment_ids

    @property
    def imported_istds(self) -> IntToIntBidirectionalMap:
        return self.__imported_istds

    @property
    def imported_list_def_ids(self) -> IntToIntDictionary:
        return self.__imported_list_def_ids

    @property
    def imported_list_ids(self) -> IntToIntDictionary:
        return self.__imported_list_ids

    @property
    def imported_picture_bullet_ids(self) -> IntToIntDictionary:
        return self.__imported_picture_bullet_ids

    @property
    def imported_sdt_ids(self) -> IntToIntDictionary:
        return self.__imported_sdt_ids

    def is_imported(self, style: Style) -> bool:
        return self.__imported_istds[style.istd] != -2147483648

    @property
    def is_theme_colors_different(self) -> bool:
        return self.__is_theme_colors_different

    @property
    def is_theme_fonts_different(self) -> bool:
        return self.__theme_difference.count > 0

    def set_non_reusable_list_def_id(self, nonReusableListDefId: int) -> None:
        self.__non_reusable_list_def_id = nonReusableListDefId

    @property
    def src_doc(self) -> DocumentBase:
        return self.__src_doc

    @property
    def src_lists(self) -> 'ListCollection':
        return self.__src_doc.lists

    @property
    def src_styles(self) -> 'StyleCollection':
        return self.__src_doc.styles

    @property
    def topmost_node(self) -> Node:
        return self.__topmost_node

    @topmost_node.setter
    def topmost_node(self, value: Node) -> None:
        self.__topmost_node = value
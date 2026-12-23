from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.styles.styletype import StyleType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.formatting import tableattr
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    Style = _lazy_import(globals(), 'Style', 'aspose.words_foss.model.styles.style', 'Style')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')

if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.styles.stylecollection import StyleCollection
    from aspose.words_foss.model.tables.tablepr import TablePr


class DuplicateStyleRemover_partial_part_2:
    def add_to_replacing_style_map(self, styles: list[Style]) -> None:
        from aspose.words_foss.model.validation.duplicatestyleremover import DuplicateStyleRemover

        if len(styles) < 2:
            return  # No duplicate styles.

        istd_to_replace_with = styles[0].istd

        for style in styles:
            if (style.istd == istd_to_replace_with) or not DuplicateStyleRemover.can_replace_style(style):
                continue

            replacing_style_map = self._DuplicateStyleRemover__replacing_style_map
            if style.istd in replacing_style_map:
                raise ArgumentException(
                    f"An item with the same key has already been added. Key: {style.istd}")
            replacing_style_map[style.istd] = istd_to_replace_with
            self._DuplicateStyleRemover__styles_to_remove.append(style)

    @staticmethod
    def collect_referenced_style(style: Style, styleList: list[Style], nesting: int, takeAllBaseStyles: bool) -> None:
        if style is None:
            return

        styleList.append(style)

        if takeAllBaseStyles or (nesting > 0):
            DuplicateStyleRemover_partial_part_2.collect_referenced_styles(
                style, styleList, nesting - 1, takeAllBaseStyles)

    @staticmethod
    def collect_referenced_styles(style: Style, styleList: list[Style], nesting: int, takeAllBaseStyles: bool) -> None:
        if takeAllBaseStyles or nesting > 0:
            DuplicateStyleRemover_partial_part_2.collect_referenced_style(
                style.get_base_style(), styleList, nesting, takeAllBaseStyles)

        if nesting > 0:
            DuplicateStyleRemover_partial_part_2.collect_referenced_style(
                style.get_linked_style(), styleList, nesting, False)
            DuplicateStyleRemover_partial_part_2.collect_referenced_style(
                style.get_next_style(), styleList, nesting, False)

    @staticmethod
    def execute(doc: DocumentBase) -> None:
        from aspose.words_foss.model.validation.duplicatestyleremover import DuplicateStyleRemover

        remover = DuplicateStyleRemover()
        remover.execute_core(doc)

    def execute_core(self, doc: DocumentBase) -> None:
        self.fill_replacing_style_map(doc.styles)

        if len(self._DuplicateStyleRemover__styles_to_remove) == 0:
            return

        for style in self._DuplicateStyleRemover__styles_to_remove:
            doc.styles.remove_core(style)

        # Visit all document content to replace style references.
        self.run(doc)

        self.replace_base_linked_and_next_styles(doc)
        self.replace_list_styles(doc)

    @staticmethod
    def extract_equal_styles(styles: list[Style], extractedEqualStyles: list[Style]) -> bool:
        from aspose.words_foss.model.validation.duplicatestyleremover import DuplicateStyleRemover

        extractedEqualStyles.clear()
        min_istd_style_index = -1  # Index of a style that has the smallest Istd.

        for i in range(len(styles)):
            style = styles[i]
            if style is None:
                continue

            # Skip a style if it doesn't equal to the first one.
            if (len(extractedEqualStyles) > 0) and not style.equals(extractedEqualStyles[0]):
                continue

            # Let's keep a style with the lowest Istd so that built-in styles take precedence.
            if DuplicateStyleRemover.can_replace_with_style(style) and (
                    (min_istd_style_index < 0)
                    or (extractedEqualStyles[min_istd_style_index].istd > style.istd)):
                min_istd_style_index = len(extractedEqualStyles)

            extractedEqualStyles.append(style)

            styles[i] = None

        has_extracted = len(extractedEqualStyles) > 0

        if min_istd_style_index < 0:
            # There is no style that can be used to replace other styles with: clear the list.
            extractedEqualStyles.clear()
        elif min_istd_style_index < 0:
            # Move the style that will be used to replace other styles to the top of the list.
            tmp = extractedEqualStyles[0]
            extractedEqualStyles[0] = extractedEqualStyles[min_istd_style_index]
            extractedEqualStyles[min_istd_style_index] = tmp

        return has_extracted

    def fill_replacing_style_map(self, styles: StyleCollection) -> None:
        hashes = self.get_styles_by_hash_map(styles)
        equal_styles: list[Style] = []

        for styles_of_hash in hashes.values():
            if len(styles_of_hash) == 1:
                continue  # No style duplicates.

            while self.extract_equal_styles(styles_of_hash, equal_styles):
                self.add_to_replacing_style_map(equal_styles)

    @overload
    @staticmethod
    def get_style_hash_code_for_equality(style: Style, /) -> int: ...
    @overload
    @staticmethod
    def get_style_hash_code_for_equality(style: Style, includeReferencedStyles: bool, /) -> int: ...
    @staticmethod
    def get_style_hash_code_for_equality(style: Style, includeReferencedStyles: bool = ..., /) -> int:
        if includeReferencedStyles is ...:
            includeReferencedStyles = True

        def mix(h: int, value: int) -> int:
            return ((h * 397) ^ value) & 0xFFFFFFFF

        hash_code = hash(style.type_)
        hash_code = mix(hash_code, hash(style.is_heading))
        hash_code = mix(hash_code, hash(style.is_quick_style))
        hash_code = mix(hash_code, hash(style.automatically_update))
        hash_code = mix(hash_code, hash(style.locked))
        hash_code = mix(hash_code, hash(style.unhide_when_used))
        hash_code = mix(hash_code, hash(style.personal_compose))
        hash_code = mix(hash_code, hash(style.personal_reply))
        hash_code = mix(hash_code, hash(style.personal))
        hash_code = mix(hash_code, hash(style.lids_set))
        hash_code = mix(hash_code, hash(style.is_top_level_para_style))
        hash_code = mix(hash_code, hash(style.has_revisions))

        type_ = style.type_
        if type_ == StyleType.Character:
            hash_code = mix(hash_code, style.run_pr.get_hash_code(Style.ComparisonIgnorableKeys))
        elif type_ == StyleType.Paragraph:
            hash_code = mix(hash_code, style.run_pr.get_hash_code(Style.ComparisonIgnorableKeys))
            hash_code = mix(hash_code, style.para_pr.get_hash_code(Style.ComparisonIgnorableKeys))
        elif type_ == StyleType.Table:
            hash_code = mix(hash_code, style.run_pr.get_hash_code(Style.ComparisonIgnorableKeys))
            hash_code = mix(hash_code, style.para_pr.get_hash_code(Style.ComparisonIgnorableKeys))

            table_style = style
            for conditional_style in table_style.conditional_styles.defined_styles:
                if conditional_style.has_formatting:
                    hash_code = mix(hash_code, conditional_style.get_hash_code())

            hash_code = mix(hash_code, table_style.cell_pr.get_hash_code(Style.ComparisonIgnorableKeys))
            hash_code = mix(hash_code, table_style.row_pr.get_hash_code(Style.ComparisonIgnorableKeys))
            hash_code = mix(hash_code, table_style.table_pr.get_hash_code(Style.ComparisonIgnorableKeys))
        elif type_ == StyleType.List:
            pass  # List hash is taken below.
        else:
            raise InvalidOperationException(f"Unexpected style type '{type_.name}'.")

        list_ = style.get_list_internal()
        if list_ is not None:
            hash_code = mix(hash_code, list_.get_hash_code())

        if not includeReferencedStyles:
            return hash_code

        # To prevent cycling, collect all referenced styles and take their hash codes with includeReferencedStyles
        # set to 'false'.

        referenced_styles: list[Style] = []

        max_nesting = 4
        DuplicateStyleRemover_partial_part_2.collect_referenced_styles(style, referenced_styles, max_nesting, True)

        hash_by_istd: dict[int, int] = {}
        hash_by_istd[style.istd] = hash_code

        for referenced_style in referenced_styles:
            if referenced_style.istd in hash_by_istd:
                hash_value = hash_by_istd[referenced_style.istd]
            else:
                hash_value = DuplicateStyleRemover_partial_part_2.get_style_hash_code_for_equality(
                    referenced_style, False)
                hash_by_istd[referenced_style.istd] = hash_value

            hash_code = mix(hash_code, hash_value)

        return hash_code

    @staticmethod
    def get_styles_by_hash_map(styles: StyleCollection) -> dict[int, list[Style]]:
        from aspose.words_foss.model.validation.duplicatestyleremover import DuplicateStyleRemover

        styles_by_hash: dict[int, list[Style]] = {}

        for style in styles:
            if not DuplicateStyleRemover.can_replace_with_style(style) and not DuplicateStyleRemover.can_replace_style(style):
                continue

            hash_code = DuplicateStyleRemover_partial_part_2.get_style_hash_code_for_equality(style)

            styles_of_hash = dictionaryextension.get_value_or_null(styles_by_hash, hash_code)
            if styles_of_hash is None:
                styles_of_hash = []
                styles_by_hash[hash_code] = styles_of_hash

            styles_of_hash.append(style)

        return styles_by_hash

    def on_para_pr(self, paraPr: ParaPr) -> None:
        self.replace_style(paraPr, paraattr.Istd)

    def on_row_pr(self, tablePr: TablePr) -> None:
        self.replace_style(tablePr, tableattr.Istd)

    def on_run_pr(self, runPr: RunPr) -> None:
        self.replace_style(runPr, fontattr.Istd)

    def replace_list_styles(self, doc: DocumentBase) -> None:
        replacing_style_map = self._DuplicateStyleRemover__replacing_style_map

        for list_def in doc.lists.list_defs:
            list_style_istd = list_def.list_style_istd
            if list_style_istd in replacing_style_map:
                list_def.list_style_istd = replacing_style_map[list_style_istd]

            for level in list_def.levels:
                para_style_istd = level.para_style_istd
                if para_style_istd in replacing_style_map:
                    level.para_style_istd = replacing_style_map[para_style_istd]

    def replace_style(self, properties: AttrCollection, styleAttribute: int) -> None:
        value = properties.get_direct_attr(styleAttribute)
        if value is None:
            return

        istd = int(value)
        replacing_style_map = self._DuplicateStyleRemover__replacing_style_map
        if istd in replacing_style_map:
            properties.set_attr(styleAttribute, replacing_style_map[istd])
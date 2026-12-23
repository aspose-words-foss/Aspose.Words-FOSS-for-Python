from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation.base.language import Language
from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.formatting import tableattr
    from aspose.words_foss.model.document import warningstrings
    from aspose.foundation.base import localeclassifier
    from aspose.foundation.fonts import fontutil
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore
    from aspose.words_foss.model.document.visitoraction import VisitorAction
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    localeclassifier = _lazy_import(globals(), 'localeclassifier', 'aspose.foundation.base', 'localeclassifier')
    fontutil = _lazy_import(globals(), 'fontutil', 'aspose.foundation.fonts', 'fontutil')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    ThemeFontCore = _lazy_import(globals(), 'ThemeFontCore', 'aspose.words_foss.model.drawing.core.dml.themes.themefontcore', 'ThemeFontCore')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.lists.listcollection import ListCollection
    from aspose.words_foss.model.loading.loadoptions import LoadOptions
    from aspose.words_foss.model.styles.stylecollection import StyleCollection
    from aspose.words_foss.model.tables.table import Table


class DocumentPostLoader_partial_part_4:
    def apply_language_preferences(self, doc: Document) -> None:
        from aspose.words_foss.model.loading.languagepreferences import LanguagePreferences
        from aspose.words_foss.model.text.complexfontname import ComplexFontName

        if LanguagePreferences.test_mode():
            return

        if self._DocumentPostLoader__load_options is None:
            return

        preferences = self._DocumentPostLoader__load_options.language_preferences

        default_run_pr = doc.styles.default_run_pr

        default_run_pr.set_attr_no_override(fontattr.LocaleId, preferences.locale_id)
        default_run_pr.set_attr_no_override(fontattr.LocaleIdFarEast, preferences.locale_id_far_east)
        default_run_pr.set_attr_no_override(fontattr.LocaleIdBi, preferences.locale_id_bi)

        # The setting is propagated to layout to imitate MS Word behavior with Asian preferred language set.
        # See Test26100Kinsoku().
        preferred_editing_language = Language(int(preferences.locale_id_far_east_by_default_language))
        doc.doc_pr.PreferredEditingLanguage = preferred_editing_language

        # WORDSNET-24172 Set additional properties for Asian languages to mimic Word.
        # Looks strange a bit, but Word only changes in one direction.
        # When one of the Asian languages is set as the default language it makes changes.
        # But, when NOT an Asian language is set, Word does nothing.
        if localeclassifier.is_chinese_or_japanese(int(preferences.default_editing_language)):
            doc.doc_pr.CompatibilityOptions.use_fe_layout = True

            theme = doc.get_theme_internal()
            if (theme is not None) and (theme.theme_font_languages is not None):
                theme.theme_font_languages.EastAsia = preferred_editing_language

            # WORDSNET-25854 Do not override East Asian font if it is already so.
            font_name = default_run_pr.complex_name_far_east.resolve(theme)
            if not fontutil.is_asian_font(doc.font_provider, font_name):
                default_run_pr.set_attr(
                    fontattr.NameFarEast,
                    ComplexFontName.from_theme(ThemeFontCore.MinorEastAsia),
                )

            # Dmatv: this ensures setting correct font for Chinese and Japanese.
            # Checked by Test23520().
            default_run_pr.locale_id_far_east = int(preferred_editing_language)

    def execute(self, doc: Document, loadOptions: LoadOptions, detectedFormat: LoadFormat) -> None:
        from aspose.words_foss.model.progress.postloadingprogressprocessor import PostLoadingProgressProcessor

        self._DocumentPostLoader__load_options = loadOptions

        # WORDSNET-16401 The language preferences are introduced to set up initial locales.
        self.apply_language_preferences(doc)

        self._DocumentPostLoader__progress_processor = (
            PostLoadingProgressProcessor(doc, loadOptions)
            if (loadOptions.load_format != LoadFormat.Pdf) and (detectedFormat != LoadFormat.Pdf)
            else None
        )
        doc.accept(self)

        # Reset reference to avoid progress call invocation for the glossary document.
        self._DocumentPostLoader__progress_processor = None

        if doc.glossary_document is not None:
            doc.glossary_document.accept(self)

        # WORDSNET-25580 Validate styles numbering references.
        self.validate_style_list_links(doc.styles, doc.lists)

        # Synchronize public font embedding options stored in FontInfos
        # and internal font embedding options stored in DocPr.
        doc.font_infos.update_embed_font_options(doc.doc_pr)

        # WORDSNET-14959. MS Word versions 2007 - 2019 get LCID from Windows registry.
        if loadOptions.use_system_lcid:
            doc.first_section.sect_pr.update_defaults_by_lcid()

        if (doc.get_theme_internal() is None) and doc.styles.default_run_pr.has_theme_font:
            from aspose.words_foss.model.themes.theme import Theme

            doc.set_theme_internal(Theme.built_in_theme().clone())

    @staticmethod
    def remove_same_width_before(table: Table) -> None:
        # Nothing to do for no rows.
        if table is None or table.first_row is None:
            return

        first_row_pr = table.first_row.table_pr

        if first_row_pr is None:
            return

        grid_before = first_row_pr.grid_before
        width_before = first_row_pr.width_before
        width_before_original = first_row_pr.width_before_original

        # No point scanning the table if there is no grid/width before on row 1.
        if grid_before == 0 and width_before.value_raw == 0 and width_before_original.value_raw == 0:
            return

        all_rows_have_same_attrs = True
        any_row_has_revision = False
        for row in table.rows:
            row_pr = row.table_pr

            if row_pr is None:
                # Prevent removing gridBefore as default zeros in this case do not match the first row.
                all_rows_have_same_attrs = False
                break

            any_row_has_revision = row_pr.has_revisions or row_pr.has_empty_format_revision
            if any_row_has_revision:
                break

            all_rows_have_same_attrs = (
                (grid_before == row_pr.grid_before)
                and width_before.equals(row_pr.width_before)
                and width_before_original.equals(row_pr.width_before_original)
            )

            # TODO actually, a situation with rows have zero widths before of different types is possible.

            if not all_rows_have_same_attrs:
                break

        # Do not apply the logic to tables with revisions, it was not tested with them.
        if (not any_row_has_revision) and all_rows_have_same_attrs:
            for row in table.rows:
                row_pr = row.table_pr
                row_pr.remove(tableattr.Sys_GridBefore)
                row_pr.remove(tableattr.WidthBeforeOriginal)

            # The tables in WORDSNET-21928 and WORDSNET-21935 for which the logic applies also have
            # tblGrid elements with the first column corresponding to the invalid "gridBefore".
            # This column should be removed from tblGrid as well.
            # Otherwise it will affect taking the default width from tblGrid for
            # cells with "auto" preferred width in a fixed layout table. 21928 and 21935 both have this case.
            from aspose.words_foss.model.validation.documentpostloader import DocumentPostLoader

            DocumentPostLoader.remove_first_columns_from_grid(table.table_pr, grid_before)

    def validate_style_list_links(self, styles: StyleCollection, lists: ListCollection) -> None:
        # Style to ListId + ListLevel references table.
        ref_count = {}

        # Loop for all styles and collect references to list levels.
        for istd in range(styles.max_istd):
            style = styles.get_by_istd(istd, False)

            if style is None or style.built_in or style.para_pr.list_id == 0:
                continue

            list_id = style.para_pr.list_id
            list_ = lists.get_list_by_list_id(list_id)

            if list_ is None:
                continue

            # Seems lists that are definition for a style is not counted.
            if list_.list_def.list_style_istd == istd:
                continue

            list_level = 0

            # Find level referenced either by ListLevel attribute or ParaStyleIstd.
            if style.para_pr.contains_key(paraattr.ListLevel):
                list_level = int(style.para_pr[paraattr.ListLevel])
            else:
                list_def = list_.list_def
                for level in list_def.levels:
                    if level.para_style_istd == style.istd:
                        list_level = level.level_number
                        break

            # Fill reference count table.
            if list_id not in ref_count:
                ref_count[list_id] = {}

            if list_level not in ref_count[list_id]:
                ref_count[list_id][list_level] = []

            ref_count[list_id][list_level].append(style)

        # Unlink extra styles referenced to certain list level.
        for list_ in lists:
            for level in list_.list_def.levels:
                if level.number_style == NumberStyle.Bullet:
                    continue

                if (list_.list_id not in ref_count) or (level.level_number not in ref_count[list_.list_id]):
                    continue

                ref_styles = ref_count[list_.list_id][level.level_number]
                if ref_styles is None:
                    continue

                if len(ref_styles) > 1:
                    for i in range(1, len(ref_styles)):
                        invalid_styles = ref_styles[i]
                        invalid_styles.para_pr.remove(paraattr.ListId)
                        invalid_styles.para_pr.remove(paraattr.ListLevel)
                        level.para_pr.expand_to(invalid_styles.para_pr)

                        self.warn(
                            WarningType.UnexpectedContent,
                            WarningSource.Validator,
                            warningstrings.RemovedStyleListReference.format(invalid_styles.name),
                        )

    def visit_table_end(self, table: Table) -> VisitorAction:
        from aspose.words_foss.model.document.document import Document

        combined_table = table
        if self.read_formatting:
            # Do not bother with table merging and grid update if not in the main document.
            is_main_document = isinstance(table.document, Document)
            if is_main_document:
                from aspose.words_foss.model.tables import docrtfgridhandler

                # Get grid and cell spans from cell widths for doc/rtf documents.
                docrtfgridhandler.get_grid_and_spans_from_cell_widths(table)

                # Combine the adjacent tables.
                combined_table = self._DocumentPostLoader__table_merger.join_adjacent_tables_combine_grids(table)

                # Sometimes, adjacent tables with similar properties are merged in the model.
                # Grid must be calculated for the merged table,
                # calculating for separate tables before merge may not be accurate.
                wait_for_merged_tables_before_grid_update = combined_table is None
                if not wait_for_merged_tables_before_grid_update:
                    # Now the grid can be updated for the merged table.

                    # WORDSNET-21928 remove unneeded gridBefore/widthBefore.
                    # Ideally that should be done by table grid calculation below,
                    # but currently it does not yet handle tables with gridBefore.
                    is_merged_table = table is not combined_table
                    # Do not strip gridBefore from merged tables however.
                    # Though it is probably OK, the case is tricky and it was not investigated per 21928.
                    # For now it seems safer just to keep the old logic for merged adjacent tables.
                    if not is_merged_table:
                        self.remove_same_width_before(combined_table)
                    # New grid algorithm may become applicable if same gridBefore attributes were actually removed.

                    from aspose.words_foss.model.validation.documentpostloader import DocumentPostLoader

                    DocumentPostLoader.update_nested_table_grids(combined_table, self.nested_tables, True)

        # Validate indents after combining adjacent tables.
        if combined_table is not None:
            for row in table.rows:
                row.validate_aligned_indent()

        return VisitorAction.Continue
from __future__ import annotations
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.text.inlinehelper import fetch_attr
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
    from aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil import FieldIndexAndTablesUtil
    from aspose.words_foss.model.fields.fieldtexthelper import FieldTextHelper
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FieldIndexAndTablesUtil = _lazy_import(globals(), 'FieldIndexAndTablesUtil', 'aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil', 'FieldIndexAndTablesUtil')
    FieldTextHelper = _lazy_import(globals(), 'FieldTextHelper', 'aspose.words_foss.model.fields.fieldtexthelper', 'FieldTextHelper')


class FieldIndex_partial_part_1:
    @staticmethod
    def get_style_identifier(subentryLevel: int) -> StyleIdentifier:
        styles = {
            1: StyleIdentifier.Index1,
            2: StyleIdentifier.Index2,
            3: StyleIdentifier.Index3,
            4: StyleIdentifier.Index4,
            5: StyleIdentifier.Index5,
            6: StyleIdentifier.Index6,
            7: StyleIdentifier.Index7,
            8: StyleIdentifier.Index8,
            9: StyleIdentifier.Index9,
        }
        if subentryLevel not in styles:
            raise ArgumentOutOfRangeException("subentryLevel")
        return styles[subentryLevel]

    @staticmethod
    def invert_attr_bool_ex(runAttrSource: IRunAttrSource, key: int) -> None:
        value = fetch_attr(runAttrSource, key)
        runAttrSource.set_run_attr(key, value.invert())

    def write_heading(self, startChar: str) -> None:
        FieldIndexAndTablesUtil.set_up_entry_paragraph(
            self, self._FieldIndex__write_context.document_builder, StyleIdentifier.IndexHeading
        )
        FieldIndexAndTablesUtil.ensure_entry_paragraph_tab_stop(
            self._FieldIndex__write_context.document_builder, None
        )

        current_paragraph = self._FieldIndex__write_context.document_builder.current_paragraph
        FieldIndexAndTablesUtil.set_font_for_tab_stop_or_paragraph_break(
            self._FieldIndex__write_context.document_builder.document, current_paragraph
        )
        current_paragraph.para_pr.keep_with_next = True

        heading = self._FieldIndex__write_context.field_code.get_heading(startChar)
        FieldTextHelper.write_text_bidi_aware(
            self, self._FieldIndex__write_context.document_builder, heading
        )
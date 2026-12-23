from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexformat import FieldIndexFormat
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    AttrCollection = _lazy_import(globals(), 'AttrCollection', 'aspose.words_foss.model.formatting.attrcollection', 'AttrCollection')
    FieldIndexFormat = _lazy_import(globals(), 'FieldIndexFormat', 'aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexformat', 'FieldIndexFormat')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexformatapplier import FieldIndexFormatApplier


class FieldIndexFormatApplier_partial_part_2:
    @staticmethod
    def apply(document: "Document", format: FieldIndexFormat) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexformatapplier import FieldIndexFormatApplier

        definition = FieldIndexFormatApplier._FieldIndexFormatApplier__definitions[format]
        for key, value in definition.styles.items():
            document_style = document.styles[key]
            document_style.run_pr = attrcollectionextension.clone(value.run_pr)
            document_style.para_pr = attrcollectionextension.clone(value.para_pr)

    @staticmethod
    def identify(document: "Document") -> FieldIndexFormat:
        from aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexformatapplier import FieldIndexFormatApplier

        for key, value in FieldIndexFormatApplier._FieldIndexFormatApplier__definitions.items():
            if key == FieldIndexFormat.Template:
                continue
            if FieldIndexFormatApplier.is_format_applied(document, value):
                return key
        return FieldIndexFormat.Template

    @overload
    @staticmethod
    def is_format_applied(document: DocumentBase, formatDefinition: "FieldIndexFormatApplier.FieldIndexFormatDefinition", /) -> bool: ...

    @overload
    @staticmethod
    def is_format_applied(style: "FieldIndexFormatApplier.IAttrSource", format: AttrCollection, /, *ignoredKeys: int) -> bool: ...

    @staticmethod
    def is_format_applied(document: "DocumentBase | FieldIndexFormatApplier.IAttrSource", formatDefinition: "FieldIndexFormatApplier.FieldIndexFormatDefinition | AttrCollection", /, *ignoredKeys: int) -> bool:
        if isinstance(formatDefinition, AttrCollection):
            style = document
            attr_format = formatDefinition
            for i in range(attr_format.count):
                key = attr_format.get_key(i)
                if key in ignoredKeys:
                    continue
                expected_value = attr_format[key]
                actual_value = style.fetch_attr(key)
                if not (expected_value == actual_value):
                    return False
            return True

        from aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexformatapplier import FieldIndexFormatApplier

        for key, value in formatDefinition.styles.items():
            document_style = document.styles[key]

            if not FieldIndexFormatApplier.is_format_applied(
                FieldIndexFormatApplier.StyleRunPrAttrSource(document_style),
                value.run_pr,
                fontattr.NameAscii,
                fontattr.NameOther,
                fontattr.NameBi,
                fontattr.SizeBi,
                fontattr.BoldBi,
                fontattr.ItalicBi,
            ):
                return False

            if not FieldIndexFormatApplier.is_format_applied(
                FieldIndexFormatApplier.StyleParaPrAttrSource(document_style),
                value.para_pr,
                paraattr.LeftIndent,
                paraattr.FirstLineIndent,
            ):
                return False

        return True
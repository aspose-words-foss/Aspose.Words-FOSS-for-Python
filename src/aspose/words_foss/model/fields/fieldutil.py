from __future__ import annotations
from aspose.words_foss.model.fields.fieldutil_partial_part_1 import add_map_entry, build_field_result_node_range, ends_with_field_end, get_cached_bookmark, get_effective_field_locked, get_field_old_result_removal_node_join_mode, get_field_result_removal_node_join_mode, is_dynamic_bookmark, is_field_result_invisible, preserve_double_quotes_in_result, preserve_escaping_backslashes_in_result, retain_original_formatting
from aspose.words_foss.model.fields.fieldutil_partial_part_2 import disable_result_spell_checking, fetch_field_code, field_type_to_string, get_verbatim_argument_index, ignore_switches_in_field_type, ignore_symbolic_quotes, is_image_field_result, open_stream, requires_update_fields_in_result

import re
from typing import overload

from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
from aspose.foundation.collections.auto.stringtointdictionary import StringToIntDictionary
from aspose.words_foss.model.fields.fieldtype import FieldType
from aspose.words_foss.model.fields.fieldutil_partial_part_1 import add_map_entry
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldutil_partial_part_1 import extract_first_last_node
    from aspose.words_foss.model.fields.fieldutil_partial_part_1 import has_constant_field_result_visibility
    from aspose.words_foss.model.fields.fieldutil_partial_part_2 import can_have_private_data
    from aspose.words_foss.model.fields.fieldutil_partial_part_2 import get_local_path_safely
    from aspose.words_foss.model.fields.fieldutil_partial_part_2 import is_uri_http_or_https
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.fields.fieldseparatorpresence import FieldSeparatorPresence
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FieldSeparatorPresence = _lazy_import(globals(), 'FieldSeparatorPresence', 'aspose.words_foss.model.fields.fieldseparatorpresence', 'FieldSeparatorPresence')


__field_names_to_types: StringToIntDictionary = StringToIntDictionary(False)
__field_types_to_names: IntToObjDictionary[str] = IntToObjDictionary()
__field_code_regex: re.Pattern[str] = re.compile(r'^"?\\?([\w!#-~]*)"?')


def always_considers_locale(fieldType: FieldType) -> bool:
    return fieldType in (
        FieldType.FieldDate,
        FieldType.FieldTime,
        FieldType.FieldCreateDate,
        FieldType.FieldPrintDate,
        FieldType.FieldSaveDate,
    )


def fetch_field_code_safe(fieldType: FieldType) -> str:
    return __field_types_to_names[int(fieldType)]


@overload
def get_field_type(fieldCode: str, /) -> FieldType: ...
@overload
def get_field_type(fieldTypeId: int, /) -> FieldType: ...
def get_field_type(fieldCode: str | int, /) -> FieldType:
    if not isinstance(fieldCode, str):
        for member in FieldType:
            if member.value == fieldCode:
                return member
        return FieldType.FieldNone

    fieldCode = fieldCode.strip()

    if not stringutil.has_chars(fieldCode):
        return FieldType.FieldNone

    # WORDSNET-940 where a formula field is not recognized.
    if fieldCode[0] == "=":
        return FieldType.FieldFormula

    fieldCode = get_first_word(fieldCode)
    fieldType = __field_names_to_types[fieldCode]

    if StringToIntDictionary.is_null_substitute(fieldType):
        return FieldType.FieldNone
    return FieldType(fieldType)


def get_first_word(fieldCode: str) -> str:
    matchResult = __field_code_regex.search(fieldCode)
    if matchResult is None:
        return ""
    return matchResult.group(1)


def get_separator_presence(fieldType: FieldType) -> FieldSeparatorPresence:
    if fieldType in (
        FieldType.FieldAdvance,
        FieldType.FieldAutoNum,
        FieldType.FieldAutoNumLegal,
        FieldType.FieldAutoNumOutline,
        FieldType.FieldBidiOutline,
        FieldType.FieldGoToButton,
        FieldType.FieldFormDropDown,
        FieldType.FieldFormCheckBox,
        FieldType.FieldListNum,
        FieldType.FieldMacroButton,
        FieldType.FieldPrint,
        FieldType.FieldSymbol,
        FieldType.FieldDisplayBarcode,
        FieldType.FieldBarcode,
    ):
        # These field types usually do not have a separator. If we output a separator for
        # these fields into the DOC file, the file could come out corrupted.
        return FieldSeparatorPresence.Never

    if fieldType in (
        FieldType.FieldNone,
        FieldType.FieldNext,
        FieldType.FieldNextIf,
        FieldType.FieldSkipIf,
    ):
        # These fields may or may not have a separator.
        return FieldSeparatorPresence.Sometimes

    if is_dead(fieldType):
        # According to MS SPEC, dead fields cannot have a separator.
        return FieldSeparatorPresence.Never

    # All other fields can have a separator and most of the time they do have it.
    return FieldSeparatorPresence.Always


def is_computed_by_layout(fieldType: FieldType) -> bool:
    return fieldType in (
        FieldType.FieldPage,
        FieldType.FieldNumPages,
        FieldType.FieldPageRef,
        FieldType.FieldSectionPages,
        FieldType.FieldSection,
    )


def is_dead(fieldType: FieldType) -> bool:
    # The Macro field can be dead or live. It is ignored here so it will get written as live.
    return fieldType in (
        FieldType.FieldIndexEntry,
        FieldType.FieldTOAEntry,
        FieldType.FieldTOCEntry,
        FieldType.FieldPrivate,
        FieldType.FieldRefDoc,
    )


def is_form_field(fieldType: FieldType) -> bool:
    return fieldType in (
        FieldType.FieldFormTextInput,
        FieldType.FieldFormCheckBox,
        FieldType.FieldFormDropDown,
    )


def is_updated_with_layout_in_header_footer(fieldType: FieldType) -> bool:
    if fieldType in (
        FieldType.FieldStyleRef,
        FieldType.FieldNoteRef,
        FieldType.FieldSequence,
    ):
        return True
    return is_computed_by_layout(fieldType)


def is_updated_without_layout_in_header_footer(fieldType: FieldType) -> bool:
    return not is_updated_with_layout_in_header_footer(fieldType)


def produces_bookmark_as_result(fieldType: FieldType) -> bool:
    return fieldType in (
        FieldType.FieldSet,
        FieldType.FieldAsk,
    )


def requires_layout_document_on_update(fieldType: FieldType) -> bool:
    if fieldType in (
        FieldType.FieldIndex,
        FieldType.FieldNoteRef,
        FieldType.FieldTOA,
    ):
        return True
    return is_computed_by_layout(fieldType)


def _static_init() -> None:
    add_map_entry("", FieldType.FieldNone)
    add_map_entry("=", FieldType.FieldFormula)
    add_map_entry("ADDIN", FieldType.FieldAddin)
    add_map_entry("ADDRESSBLOCK", FieldType.FieldAddressBlock)
    add_map_entry("ADVANCE", FieldType.FieldAdvance)
    add_map_entry("ASK", FieldType.FieldAsk)
    add_map_entry("AUTHOR", FieldType.FieldAuthor)
    add_map_entry("AUTONUM", FieldType.FieldAutoNum)
    add_map_entry("AUTONUMLGL", FieldType.FieldAutoNumLegal)
    add_map_entry("AUTONUMOUT", FieldType.FieldAutoNumOutline)
    add_map_entry("AUTOTEXT", FieldType.FieldAutoText)
    add_map_entry("AUTOTEXTLIST", FieldType.FieldAutoTextList)
    add_map_entry("BARCODE", FieldType.FieldBarcode)
    add_map_entry("BIBLIOGRAPHY", FieldType.FieldBibliography)
    add_map_entry("BIDIOUTLINE", FieldType.FieldBidiOutline)
    add_map_entry("CITATION", FieldType.FieldCitation)
    add_map_entry("COMMENTS", FieldType.FieldComments)
    add_map_entry("COMPARE", FieldType.FieldCompare)
    add_map_entry("CREATEDATE", FieldType.FieldCreateDate)
    add_map_entry("DATA", FieldType.FieldData)
    add_map_entry("DATABASE", FieldType.FieldDatabase)
    add_map_entry("DATE", FieldType.FieldDate)
    add_map_entry("DDE", FieldType.FieldDDE)
    add_map_entry("DDEAUTO", FieldType.FieldDDEAuto)
    add_map_entry("DISPLAYBARCODE", FieldType.FieldDisplayBarcode)
    add_map_entry("MERGEBARCODE", FieldType.FieldMergeBarcode)
    add_map_entry("DOCPROPERTY", FieldType.FieldDocProperty)
    add_map_entry("DOCVARIABLE", FieldType.FieldDocVariable)
    add_map_entry("EDITTIME", FieldType.FieldEditTime)
    add_map_entry("EMBED", FieldType.FieldEmbed)
    add_map_entry("EQ", FieldType.FieldEquation)
    add_map_entry("FILENAME", FieldType.FieldFileName)
    add_map_entry("FILESIZE", FieldType.FieldFileSize)
    add_map_entry("FILLIN", FieldType.FieldFillIn)
    add_map_entry("FOOTNOTEREF", FieldType.FieldFootnoteRef)
    add_map_entry("FORMTEXT", FieldType.FieldFormTextInput)
    add_map_entry("FORMCHECKBOX", FieldType.FieldFormCheckBox)
    add_map_entry("FORMDROPDOWN", FieldType.FieldFormDropDown)
    add_map_entry("GLOSSARY", FieldType.FieldGlossary)
    add_map_entry("GOTOBUTTON", FieldType.FieldGoToButton)
    add_map_entry("GREETINGLINE", FieldType.FieldGreetingLine)
    add_map_entry("HYPERLINK", FieldType.FieldHyperlink)
    add_map_entry("IF", FieldType.FieldIf)
    add_map_entry("IMPORT", FieldType.FieldImport)
    add_map_entry("INCLUDE", FieldType.FieldInclude)
    add_map_entry("INCLUDEPICTURE", FieldType.FieldIncludePicture)
    add_map_entry("INCLUDETEXT", FieldType.FieldIncludeText)
    add_map_entry("INDEX", FieldType.FieldIndex)
    add_map_entry("INFO", FieldType.FieldInfo)
    add_map_entry("KEYWORDS", FieldType.FieldKeyword)
    add_map_entry("LASTSAVEDBY", FieldType.FieldLastSavedBy)
    add_map_entry("LINK", FieldType.FieldLink)
    add_map_entry("LISTNUM", FieldType.FieldListNum)
    add_map_entry("MACROBUTTON", FieldType.FieldMacroButton)
    add_map_entry("MERGEFIELD", FieldType.FieldMergeField)
    add_map_entry("MERGEREC", FieldType.FieldMergeRec)
    add_map_entry("MERGESEQ", FieldType.FieldMergeSeq)
    add_map_entry("NEXT", FieldType.FieldNext)
    add_map_entry("NEXTIF", FieldType.FieldNextIf)
    add_map_entry("NOTEREF", FieldType.FieldNoteRef)
    add_map_entry("NUMCHARS", FieldType.FieldNumChars)
    add_map_entry("NUMPAGES", FieldType.FieldNumPages)
    add_map_entry("NUMWORDS", FieldType.FieldNumWords)
    add_map_entry("OCX", FieldType.FieldOcx)
    add_map_entry("PAGE", FieldType.FieldPage)
    add_map_entry("PAGEREF", FieldType.FieldPageRef)
    add_map_entry("PRINT", FieldType.FieldPrint)
    add_map_entry("PRINTDATE", FieldType.FieldPrintDate)
    add_map_entry("PRIVATE", FieldType.FieldPrivate)
    add_map_entry("PRIVE", FieldType.FieldPrivate, False)
    add_map_entry("PRIVATESPAN", FieldType.FieldPrivate, False)
    add_map_entry("QUOTE", FieldType.FieldQuote)
    add_map_entry("RD", FieldType.FieldRefDoc)
    add_map_entry("REF", FieldType.FieldRef)
    add_map_entry("REVNUM", FieldType.FieldRevisionNum)
    add_map_entry("SAVEDATE", FieldType.FieldSaveDate)
    add_map_entry("SECTION", FieldType.FieldSection)
    add_map_entry("SECTIONPAGES", FieldType.FieldSectionPages)
    add_map_entry("SEQ", FieldType.FieldSequence)
    add_map_entry("SET", FieldType.FieldSet)
    add_map_entry("SHAPE", FieldType.FieldShape)
    add_map_entry("SKIPIF", FieldType.FieldSkipIf)
    add_map_entry("STYLEREF", FieldType.FieldStyleRef)
    add_map_entry("SUBJECT", FieldType.FieldSubject)
    add_map_entry("SYMBOL", FieldType.FieldSymbol)
    add_map_entry("TA", FieldType.FieldTOAEntry)
    add_map_entry("TC", FieldType.FieldTOCEntry)
    add_map_entry("TE", FieldType.FieldTOCEntry, False)
    add_map_entry("INHALT", FieldType.FieldTOCEntry, False)
    add_map_entry("TEMPLATE", FieldType.FieldTemplate)
    add_map_entry("TIME", FieldType.FieldTime)
    add_map_entry("TITLE", FieldType.FieldTitle)
    add_map_entry("TOA", FieldType.FieldTOA)
    add_map_entry("TOC", FieldType.FieldTOC)
    add_map_entry("USERADDRESS", FieldType.FieldUserAddress)
    add_map_entry("USERINITIALS", FieldType.FieldUserInitials)
    add_map_entry("USERNAME", FieldType.FieldUserName)
    add_map_entry("XE", FieldType.FieldIndexEntry)
    add_map_entry("EX", FieldType.FieldIndexEntry, False)
    add_map_entry("E", FieldType.FieldIndexEntry, False)


_static_init()
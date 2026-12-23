from __future__ import annotations
from aspose.foundation.base.language import Language
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import localeconverter
    from aspose.foundation.base import stringutil
else:
    localeconverter = _lazy_import(globals(), 'localeconverter', 'aspose.foundation.base', 'localeconverter')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')


def additional_locale_to_tag(localeId: int) -> str:
    # We normally use DOCX language tags, because in most cases they confirm with BCP 47. However, there are some
    # non-compliant tags in the DOCX set that we have to correct manually.
    if localeId == int(Language.SpanishSpainTraditionalSort):
        # We cannot preserve the sorting method in this case.
        return "es-ES"
    if localeId == int(Language.FrenchWestIndies):
        return "fr-029"
    return ""


def additional_tag_to_locale(tag: str) -> int:
    # This method parses language tags that we support in addition to DOCX and WML language tags.
    # Language tags are case-insensitive, see RFC 5646 section "2.1.1. Formatting of Language Tags".
    if tag.lower() == "fr-029":
        return int(Language.FrenchWestIndies)
    return int(Language.InvariantCulture)


def locale_to_tag(localeId: int) -> str:
    tag = additional_locale_to_tag(localeId)
    if stringutil.has_chars(tag):
        return tag

    tag = localeconverter.locale_to_docx_tag(localeId)
    return tag


def tag_to_locale(tag: str) -> int:
    # First, check if this is an additional language tag that we support.
    locale_id = additional_tag_to_locale(tag)
    if locale_id != int(Language.InvariantCulture):
        return locale_id

    # Try to parse the value as a DOCX language tag.
    locale_id = localeconverter.docx_tag_to_locale(tag)

    # If the value is not a valid DOCX language tag, try parse it as a WML tag. Note that MS Word writes WML language
    # tags to HTML documents it generates and this part allows us to correctly load language info from such documents.
    if locale_id == int(Language.InvariantCulture):
        locale_id = localeconverter.wml_tag_to_locale(tag.upper())

    return locale_id
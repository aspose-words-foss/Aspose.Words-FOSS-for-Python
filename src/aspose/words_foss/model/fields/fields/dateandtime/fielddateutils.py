from __future__ import annotations

from typing import TYPE_CHECKING, TypeVar

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import languageonly
    from aspose.words_foss.model.datetimeformatting.calendartype import CalendarType
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.globalization import CultureInfo
    from aspose.words_foss.model.fields.fieldupdateculturesource import FieldUpdateCultureSource
else:
    languageonly = _lazy_import(globals(), 'languageonly', 'aspose.foundation.base', 'languageonly')
    CalendarType = _lazy_import(globals(), 'CalendarType', 'aspose.words_foss.model.datetimeformatting.calendartype', 'CalendarType')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    FieldUpdateCultureSource = _lazy_import(globals(), 'FieldUpdateCultureSource', 'aspose.words_foss.model.fields.fieldupdateculturesource', 'FieldUpdateCultureSource')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field

T = TypeVar("T")


def get_lunar_calendar_via_current_thread(field: Field) -> CalendarType:
    language_id = CultureInfo.current_culture.LCID
    language_id_bi = field.field_code_cache.language_id_bi

    if languageonly.compare(language_id, languageonly.Arabic):
        return CalendarType.Hijri

    if languageonly.compare(language_id, languageonly.Hebrew):
        return CalendarType.Hebrew

    if not languageonly.compare(language_id, languageonly.English):
        return CalendarType.Gregorian

    if languageonly.compare(language_id_bi, languageonly.Arabic):
        return CalendarType.Hijri

    if languageonly.compare(language_id_bi, languageonly.Hebrew):
        return CalendarType.Hebrew

    return CalendarType.Gregorian


def get_lunar_calendar_via_field_code(field: Field) -> CalendarType:
    language_id = field.field_code_cache.language_id
    language_id_bi = field.field_code_cache.language_id_bi

    if not field.field_code_cache.bidi and not languageonly.compare(language_id, languageonly.English):
        return CalendarType.Gregorian

    if languageonly.compare(language_id_bi, languageonly.Arabic):
        return CalendarType.Hijri

    if languageonly.compare(language_id_bi, languageonly.Hebrew):
        return CalendarType.Hebrew

    return CalendarType.Gregorian


def resolve_calendar_type(field: T) -> CalendarType:
    if field.use_lunar_calendar:
        culture_source = field.fetch_document().field_options.field_update_culture_source
        if culture_source == FieldUpdateCultureSource.CurrentThread:
            return get_lunar_calendar_via_current_thread(field)
        elif culture_source == FieldUpdateCultureSource.FieldCode:
            return get_lunar_calendar_via_field_code(field)
        else:
            raise ArgumentOutOfRangeException()

    if field.use_saka_era_calendar:
        return CalendarType.SakaEra

    if field.use_um_al_qura_calendar:
        return CalendarType.UmAlQura

    return CalendarType.Gregorian
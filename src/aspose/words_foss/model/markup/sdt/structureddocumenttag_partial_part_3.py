from __future__ import annotations
import datetime

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.run import Run
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text import inlinehelper
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.markup.sdt.sdtcalendartype import SdtCalendarType
    from aspose.words_foss.model.markup.sdt.sdtcheckboxstateinfo import SdtCheckBoxStateInfo
    from aspose.words_foss.model.markup.sdt.sdtdatestorageformat import SdtDateStorageFormat
    from aspose.words_foss.model.markup.sdt.sdtlistitemcollection import SdtListItemCollection
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    inlinehelper = _lazy_import(globals(), 'inlinehelper', 'aspose.words_foss.model.text', 'inlinehelper')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    SdtCheckBoxStateInfo = _lazy_import(globals(), 'SdtCheckBoxStateInfo', 'aspose.words_foss.model.markup.sdt.sdtcheckboxstateinfo', 'SdtCheckBoxStateInfo')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')


class StructuredDocumentTag_partial_part_3:
    def assert_non_empty_control_properties(self) -> None:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        if self.control_properties is None:
            raise InvalidOperationException(
                StructuredDocumentTag._StructuredDocumentTag__error_please_report)

    @property
    def calendar_type(self) -> SdtCalendarType:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        self.validate_usage(
            self.sdt_type == SdtType.Date,
            StructuredDocumentTag._StructuredDocumentTag__error_calendar_type)
        return self.control_properties.calendar_type

    @calendar_type.setter
    def calendar_type(self, value: SdtCalendarType) -> None:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        from aspose.words_foss.model.markup.sdt import sdtcontentupdater
        self.validate_usage(
            self.sdt_type == SdtType.Date,
            StructuredDocumentTag._StructuredDocumentTag__error_calendar_type)
        self.control_properties.calendar_type = value
        sdtcontentupdater.update_non_bound_data_content(self)

    @property
    def content_checked(self) -> bool:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        self.validate_usage(
            self.sdt_type == SdtType.Checkbox,
            StructuredDocumentTag._StructuredDocumentTag__error_checkbox_content_checked)

        first_run = self.get_child(NodeType.Run, 0, True)
        if isinstance(first_run, Run):
            character_text = first_run.text
            if len(character_text) == 1 and ord(character_text) <= 0xFFFF:
                character_code = ord(character_text[0])
                check_box = self.control_properties

                if character_code == check_box.checked_state_info.character_code:
                    return True

                if character_code == check_box.unchecked_state_info.character_code:
                    return False

        # AM. I think it'd better do not throw here.
        return False

    @property
    def date_display_format(self) -> str:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        self.validate_usage(
            self.sdt_type == SdtType.Date,
            StructuredDocumentTag._StructuredDocumentTag__error_date_display_format)
        return self.control_properties.date_format

    @date_display_format.setter
    def date_display_format(self, value: str) -> None:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        from aspose.words_foss.model.markup.sdt import sdtcontentupdater
        argumentutil.check_not_null(value, "value")
        self.validate_usage(
            self.sdt_type == SdtType.Date,
            StructuredDocumentTag._StructuredDocumentTag__error_date_display_format)
        self.control_properties.date_format = value
        sdtcontentupdater.update_non_bound_data_content(self)

    @property
    def date_display_locale(self) -> int:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        self.validate_usage(
            self.sdt_type == SdtType.Date,
            StructuredDocumentTag._StructuredDocumentTag__error_date_display_locale)
        return self.control_properties.lid

    @date_display_locale.setter
    def date_display_locale(self, value: int) -> None:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        from aspose.words_foss.model.markup.sdt import sdtcontentupdater
        self.validate_usage(
            self.sdt_type == SdtType.Date,
            StructuredDocumentTag._StructuredDocumentTag__error_date_display_locale)
        self.control_properties.lid = value
        sdtcontentupdater.update_non_bound_data_content(self)

    @property
    def date_storage_format(self) -> SdtDateStorageFormat:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        self.validate_usage(
            self.sdt_type == SdtType.Date,
            StructuredDocumentTag._StructuredDocumentTag__error_date_storage_format)
        return self.control_properties.store_mapped_data_as

    @date_storage_format.setter
    def date_storage_format(self, value: SdtDateStorageFormat) -> None:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        from aspose.words_foss.model.markup.sdt import sdtcontentupdater
        self.validate_usage(
            self.sdt_type == SdtType.Date,
            StructuredDocumentTag._StructuredDocumentTag__error_date_storage_format)
        self.control_properties.store_mapped_data_as = value
        sdtcontentupdater.update_non_bound_data_content(self)

    @property
    def full_date(self) -> datetime.datetime:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        self.validate_usage(
            self.sdt_type == SdtType.Date,
            StructuredDocumentTag._StructuredDocumentTag__error_full_date)
        return self.control_properties.full_date

    @full_date.setter
    def full_date(self, value: datetime.datetime) -> None:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        from aspose.words_foss.model.markup.sdt import sdtcontentupdater
        self.validate_usage(
            self.sdt_type == SdtType.Date,
            StructuredDocumentTag._StructuredDocumentTag__error_full_date)
        self.control_properties.full_date = value
        sdtcontentupdater.update_non_bound_data_content(self)

    @property
    def is_repeating_section(self) -> bool:
        return self.sdt_type == SdtType.RepeatingSection

    @property
    def is_updateable(self) -> bool:
        return self.sdt_type in (
            SdtType.PlainText,
            SdtType.RichText,
            SdtType.Date,
            SdtType.DropDownList,
            SdtType.ComboBox,
            SdtType.Picture,
            SdtType.RepeatingSection,
            SdtType.Checkbox,
        )

    @property
    def list_items(self) -> SdtListItemCollection:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        self.validate_usage(
            (self.sdt_type == SdtType.ComboBox) or (self.sdt_type == SdtType.DropDownList),
            StructuredDocumentTag._StructuredDocumentTag__error_list_items)
        return self.control_properties.list_items

    @property
    def multiline(self) -> bool:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        self.validate_usage(
            (self.sdt_type == SdtType.RichText) or (self.sdt_type == SdtType.PlainText),
            StructuredDocumentTag._StructuredDocumentTag__error_multiline)
        return self.control_properties.is_multiline

    @multiline.setter
    def multiline(self, value: bool) -> None:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        self.validate_usage(
            (self.sdt_type == SdtType.RichText) or (self.sdt_type == SdtType.PlainText),
            StructuredDocumentTag._StructuredDocumentTag__error_multiline)
        self.control_properties.is_multiline = value

    @property
    def need_to_update_content(self) -> bool:
        return (self.sdt_type == SdtType.Date) and self.control_properties.need_to_update_content

    def set_checked_symbol(self, characterCode: int, fontName: str) -> None:
        self.set_symbol(characterCode, fontName, True)

    def set_symbol(self, characterCode: int, fontName: str, isCheckedSymbol: bool) -> None:
        from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
        if isCheckedSymbol:
            error_message = StructuredDocumentTag._StructuredDocumentTag__error_checkbox_set_checked_symbol
        else:
            error_message = StructuredDocumentTag._StructuredDocumentTag__error_checkbox_set_unchecked_symbol
        self.validate_usage(self.sdt_type == SdtType.Checkbox, error_message)

        sdt_checkbox = self.control_properties
        if isCheckedSymbol:
            sdt_checkbox.checked_state_info = SdtCheckBoxStateInfo(fontName, characterCode)
        else:
            sdt_checkbox.unchecked_state_info = SdtCheckBoxStateInfo(fontName, characterCode)

        self.update_checkbox_content(isCheckedSymbol)

    def set_unchecked_symbol(self, characterCode: int, fontName: str) -> None:
        self.set_symbol(characterCode, fontName, False)

    def validate_usage(self, validCondition: bool, errorMessage: str) -> None:
        self.assert_non_empty_control_properties()

        if not validCondition:
            raise InvalidOperationException(errorMessage)

    @property
    def visible_text(self) -> str:
        visible_text_builder = StringBuilder()

        sdt_content = self.get_child_nodes(NodeType.Run, True)
        for run in sdt_content:
            # Do not count hidden text.
            if inlinehelper.fetch_attr(run, fontattr.Hidden) == AttrBoolEx.True_:
                continue

            # WORDSNET-24644 Do not count text marked for deletion.
            if run.is_delete_revision:
                continue

            visible_text_builder.append(run.text)

        return visible_text_builder.to_string()


from inspect import getattr_static as _static

StructuredDocumentTag_partial_part_3.set_checked_symbol = _api.keywords(_static(StructuredDocumentTag_partial_part_3, 'set_checked_symbol'), False, [['characterCode', 'fontName']])
StructuredDocumentTag_partial_part_3.set_unchecked_symbol = _api.keywords(_static(StructuredDocumentTag_partial_part_3, 'set_unchecked_symbol'), False, [['characterCode', 'fontName']])

from __future__ import annotations
from aspose.words_foss.rw.html.reader.htmlcontrolreader import HtmlControlReader
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.rw.html.css.documentstyleresolver.documentformatter import DocumentFormatter
    from aspose.words_foss.model.fields.formfields.dropdownitemcollection import DropDownItemCollection
    from aspose.words_foss.model.fields.formfields.formfield import FormField
    from aspose.words_foss.rw.html.reader.htmloptionelementinfo import HtmlOptionElementInfo
    from aspose.words_foss.model.fields.formfields.textformfieldtype import TextFormFieldType
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DropDownItemCollection = _lazy_import(globals(), 'DropDownItemCollection', 'aspose.words_foss.model.fields.formfields.dropdownitemcollection', 'DropDownItemCollection')
    FormField = _lazy_import(globals(), 'FormField', 'aspose.words_foss.model.fields.formfields.formfield', 'FormField')
    TextFormFieldType = _lazy_import(globals(), 'TextFormFieldType', 'aspose.words_foss.model.fields.formfields.textformfieldtype', 'TextFormFieldType')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class HtmlControlAsFormFieldReader(HtmlControlReader):
    def __init__(self, builder: DocumentBuilder, documentFormatter: DocumentFormatter) -> None:
        super().__init__(builder, documentFormatter)

    def add_item_to_form_field_drop_down(self, formField: FormField, innerText: str, isSelectedItem: bool) -> None:
        if formField.drop_down_items.count < DropDownItemCollection.MaxItemsCount:
            formField.drop_down_items.add(innerText)
        else:
            lost_item_text = innerText

            if isSelectedItem:
                lost_item_text = formField.drop_down_items[DropDownItemCollection.MaxItemsCount - 1]
                formField.drop_down_items[DropDownItemCollection.MaxItemsCount - 1] = innerText

            self.warn(
                WarningType.DataLoss,
                'Item "{}" has been lost while adding DropDown elements.'.format(lost_item_text or ''),
            )

        if isSelectedItem:
            formField.drop_down_selected_index = formField.drop_down_items.count - 1

    def create_form_field_drop_down(self, name: str) -> FormField:
        self.formatter.to_font(self.builder.font, self.builder.current_paragraph.paragraph_style)
        form_field_drop_down = self.builder.insert_combo_box(name, [""], 0)
        self.formatter.to_font(form_field_drop_down.font, self.builder.current_paragraph.paragraph_style)
        form_field_drop_down.drop_down_items.clear()
        form_field_drop_down.enabled = True
        return form_field_drop_down

    def insert_as_text(self, name: str, value: str, enabled: bool, maxLength: int, textType: TextFormFieldType) -> None:
        # Password char isn't displayed as "*"
        self.formatter.to_font(self.builder.font, self.builder.current_paragraph.paragraph_style)
        text_input = self.builder.insert_text_input(name, textType, "", value, maxLength)
        text_input.enabled = enabled
        if not stringutil.has_chars(value):
            text_input.field.result = FormField.DefaultTextInputValue

    def insert_checkbox_control(self, name: str, disabled: bool, editable: bool, isChecked: bool) -> None:
        check_box = self.builder.insert_check_box(name, isChecked, mathutil.double_to_int(self.builder.font.size))
        check_box.enabled = not disabled

    def insert_date_control(self, name: str, editable: bool, value: str, maxLength: int) -> None:
        self.insert_as_text(name, value, editable, maxLength, TextFormFieldType.Date)

    def insert_drop_down_control(self, name: str, enabled: bool, items: list[HtmlOptionElementInfo]) -> None:
        form_field = self.create_form_field_drop_down(name)
        for html_option_info in items:
            self.add_item_to_form_field_drop_down(form_field, html_option_info.text, html_option_info.is_selected)

    def insert_text_control(self, name: str, value: str, enabled: bool, maxLength: int, placeholder: str) -> None:
        self.insert_as_text(name, value, enabled, maxLength, TextFormFieldType.Regular)

    def warn(self, warningType: WarningType, description: str) -> None:
        if self.builder.document.warning_callback is not None:
            self.builder.document.warning_callback.warning(
                WarningInfo(warningType, WarningSource.Html, description)
            )
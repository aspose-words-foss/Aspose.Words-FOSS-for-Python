from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx.docxenum import docx_to_text_form_field_type
    from aspose.words_foss.model.fields.formfields.formfieldpr import FormFieldPr
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
else:
    docx_to_text_form_field_type = _lazy_import(globals(), 'docx_to_text_form_field_type', 'aspose.words_foss.model.nrx.docxenum', 'docx_to_text_form_field_type')
    FormFieldPr = _lazy_import(globals(), 'FormFieldPr', 'aspose.words_foss.model.fields.formfields.formfieldpr', 'FormFieldPr')


def read(xmlReader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> None:
    form_field_pr = FormFieldPr()
    while xmlReader.read_child("ffData"):
        element = xmlReader.local_name
        if element == "name":
            form_field_pr.name = xmlReader.read_val()
        elif element == "enabled":
            form_field_pr.enabled = xmlReader.read_bool_val()
        elif element == "calcOnExit":
            form_field_pr.calc_on_exit = xmlReader.read_bool_val()
        elif element == "entryMacro":
            form_field_pr.entry_macro = xmlReader.read_val()
        elif element == "exitMacro":
            form_field_pr.exit_macro = xmlReader.read_val()
        elif element == "helpText":
            form_field_pr.own_help_text = True  # This is a default if type is missing.
            while xmlReader.move_to_next_attribute():
                attribute = xmlReader.local_name
                if attribute == "type":
                    form_field_pr.own_help_text = (xmlReader.value == "text")
                elif attribute == "val":
                    form_field_pr.help_text = xmlReader.value
                else:
                    pass
        elif element == "statusText":
            form_field_pr.own_status_text = True  # This is a default if type is missing.
            while xmlReader.move_to_next_attribute():
                attribute = xmlReader.local_name
                if attribute == "type":
                    form_field_pr.own_status_text = (xmlReader.value == "text")
                elif attribute == "val":
                    form_field_pr.status_text = xmlReader.value
                else:
                    pass
        elif element == "textInput":
            read_text_input(xmlReader, form_field_pr)
        elif element == "checkBox":
            read_check_box(xmlReader, form_field_pr, complianceInfo)
        elif element == "ddList":
            read_drop_down_list(xmlReader, form_field_pr)
        else:
            xmlReader.ignore_element()

    # Store formFieldPr on the stack for further processing.
    xmlReader.push_form_field_pr(form_field_pr)


def read_check_box(partReader: NrxXmlReader, formFieldPr: FormFieldPr, complianceInfo: OoxmlComplianceInfo) -> None:
    while partReader.read_child("checkBox"):
        element = partReader.local_name
        if element == "size":
            formFieldPr.check_box_size_auto = False
            formFieldPr.check_box_size_half_points = partReader.read_val_as_half_points(complianceInfo)
        elif element == "sizeAuto":
            formFieldPr.check_box_size_auto = partReader.read_bool_val()
        elif element == "default":
            formFieldPr.check_box_default = partReader.read_bool_val()
        elif element == "checked":
            formFieldPr.check_box_checked = partReader.read_bool_val()
        else:
            partReader.ignore_element()


def read_drop_down_list(partReader: NrxXmlReader, formFieldPr: FormFieldPr) -> None:
    while partReader.read_child("ddList"):
        element = partReader.local_name
        if element == "default":
            formFieldPr.drop_down_default = partReader.read_int_val()
        elif element == "result":
            formFieldPr.drop_down_result = partReader.read_int_val()
        elif element == "listEntry":
            formFieldPr.drop_down_items.add(partReader.read_val())
        else:
            partReader.ignore_element()


def read_text_input(partReader: NrxXmlReader, formFieldPr: FormFieldPr) -> None:
    while partReader.read_child("textInput"):
        element = partReader.local_name
        if element == "maxLength":
            formFieldPr.text_input_max_length = partReader.read_int_val()
        elif element == "type":
            formFieldPr.text_input_type = docx_to_text_form_field_type(partReader.read_val())
        elif element == "default":
            formFieldPr.text_input_default = partReader.read_val()
        elif element == "format":
            formFieldPr.text_input_format = partReader.read_val()
        else:
            partReader.ignore_element()
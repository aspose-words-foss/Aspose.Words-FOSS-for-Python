from __future__ import annotations
from aspose.words_foss.model.fields.formfields.formfield_partial_part_1 import FormField_partial_part_1

from typing import TYPE_CHECKING

from aspose.words_foss.model.text import controlchar
from aspose.words_foss.model.text.specialchar import SpecialChar
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes import node
    from aspose.words_foss.model.nodes import nodetype
    from aspose.foundation.base import convertutilcore
else:
    node = _lazy_import(globals(), 'node', 'aspose.words_foss.model.nodes', 'node')
    nodetype = _lazy_import(globals(), 'nodetype', 'aspose.words_foss.model.nodes', 'nodetype')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.fields.formfields.dropdownitemcollection import DropDownItemCollection
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.formfields.formfieldpr import FormFieldPr
    from aspose.words_foss.model.nodes.nodetype import NodeType
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.fields.formfields.textformfieldtype import TextFormFieldType


class FormField(FormField_partial_part_1, SpecialChar):
    DefaultTextInputValue: str = controlchar.DefaultTextInputChar * 5
    __unknown_form_field_type: str = "Unknown form field type."

    def __init__(self, doc: DocumentBase, formFieldPr: FormFieldPr, runPr: RunPr) -> None:
        super().__init__(doc, controlchar.PictureChar, runPr)
        self.__field_cache: 'Field' = None
        self.form_field_pr = formFieldPr

    def accept(self, visitor: DocumentVisitor) -> bool:
        return node.Node.visitor_action_to_bool(visitor.visit_form_field(self))

    @property
    def calculate_on_exit(self) -> bool:
        return self.form_field_pr.calc_on_exit

    @calculate_on_exit.setter
    def calculate_on_exit(self, value: bool) -> None:
        self.form_field_pr.calc_on_exit = value

    @property
    def check_box_size(self) -> float:
        return convertutilcore.half_point_to_point(self.form_field_pr.check_box_size_half_points)

    @check_box_size.setter
    def check_box_size(self, value: float) -> None:
        self.form_field_pr.check_box_size_half_points = convertutilcore.point_to_half_point(value)

    @property
    def checked(self) -> bool:
        # RK This resolves to default value if needed.
        if self.form_field_pr.has_check_box_checked:
            return self.form_field_pr.check_box_checked
        else:
            return self.form_field_pr.check_box_default

    @checked.setter
    def checked(self, value: bool) -> None:
        self.form_field_pr.check_box_checked = value

    @property
    def default(self) -> bool:
        return self.form_field_pr.check_box_default

    @default.setter
    def default(self, value: bool) -> None:
        self.form_field_pr.check_box_default = value

    @property
    def drop_down_items(self) -> DropDownItemCollection:
        return self.form_field_pr.drop_down_items

    @property
    def enabled(self) -> bool:
        return self.form_field_pr.enabled

    @enabled.setter
    def enabled(self, value: bool) -> None:
        self.form_field_pr.enabled = value

    @property
    def entry_macro(self) -> str:
        return self.form_field_pr.entry_macro

    @entry_macro.setter
    def entry_macro(self, value: str) -> None:
        self.form_field_pr.entry_macro = value

    @property
    def exit_macro(self) -> str:
        return self.form_field_pr.exit_macro

    @exit_macro.setter
    def exit_macro(self, value: str) -> None:
        self.form_field_pr.exit_macro = value

    @property
    def form_field_pr(self) -> FormFieldPr:
        return self.__form_field_pr

    @form_field_pr.setter
    def form_field_pr(self, value: FormFieldPr) -> None:
        self.__form_field_pr = value

    @property
    def help_text(self) -> str:
        return self.form_field_pr.help_text

    @help_text.setter
    def help_text(self, value: str) -> None:
        self.form_field_pr.help_text = value

    @property
    def is_check_box_exact_size(self) -> bool:
        return not self.form_field_pr.check_box_size_auto

    @is_check_box_exact_size.setter
    def is_check_box_exact_size(self, value: bool) -> None:
        self.form_field_pr.check_box_size_auto = not value

    @property
    def max_length(self) -> int:
        return self.form_field_pr.text_input_max_length

    @max_length.setter
    def max_length(self, value: int) -> None:
        self.form_field_pr.text_input_max_length = value

    @property
    def node_type(self) -> NodeType:
        return nodetype.NodeType.FormField

    @property
    def own_help(self) -> bool:
        return self.form_field_pr.own_help_text

    @own_help.setter
    def own_help(self, value: bool) -> None:
        self.form_field_pr.own_help_text = value

    @property
    def own_status(self) -> bool:
        return self.form_field_pr.own_status_text

    @own_status.setter
    def own_status(self, value: bool) -> None:
        self.form_field_pr.own_status_text = value

    @property
    def status_text(self) -> str:
        return self.form_field_pr.status_text

    @status_text.setter
    def status_text(self, value: str) -> None:
        self.form_field_pr.status_text = value

    @property
    def text_input_format(self) -> str:
        return self.form_field_pr.text_input_format

    @text_input_format.setter
    def text_input_format(self, value: str) -> None:
        self.form_field_pr.text_input_format = value

    @property
    def text_input_type(self) -> TextFormFieldType:
        return self.form_field_pr.text_input_type

    @text_input_type.setter
    def text_input_type(self, value: TextFormFieldType) -> None:
        self.form_field_pr.text_input_type = value


from inspect import getattr_static as _static

FormField.__init__ = _api.keywords(_static(FormField, '__init__'), False, [['doc', 'formFieldPr', 'runPr']])
FormField.type = _static(FormField, 'type_')

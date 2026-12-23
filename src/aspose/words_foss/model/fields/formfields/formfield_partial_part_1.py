from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation.base import debug
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.document import wordutil
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base.charcase import CharCase
    from aspose.foundation.base.numberformattingoptions import NumberFormattingOptions
    from aspose.foundation.common import formatterpal
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import NumberParsing
    from dotnet.globalization import NumberStyles
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.formfields.formfieldtype import FormFieldType
    from aspose.words_foss.model.fields.formfields.textformfieldtype import TextFormFieldType
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    wordutil = _lazy_import(globals(), 'wordutil', 'aspose.words_foss.model.document', 'wordutil')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CharCase = _lazy_import(globals(), 'CharCase', 'aspose.foundation.base.charcase', 'CharCase')
    NumberFormattingOptions = _lazy_import(globals(), 'NumberFormattingOptions', 'aspose.foundation.base.numberformattingoptions', 'NumberFormattingOptions')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    NumberParsing = _lazy_import(globals(), 'NumberParsing', 'dotnet.globalization', 'NumberParsing')
    NumberStyles = _lazy_import(globals(), 'NumberStyles', 'dotnet.globalization', 'NumberStyles')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    FormFieldType = _lazy_import(globals(), 'FormFieldType', 'aspose.words_foss.model.fields.formfields.formfieldtype', 'FormFieldType')
    TextFormFieldType = _lazy_import(globals(), 'TextFormFieldType', 'aspose.words_foss.model.fields.formfields.textformfieldtype', 'TextFormFieldType')

if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.node import Node


class FormField_partial_part_1:
    @property
    def bookmark_start(self) -> BookmarkStart:
        from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart

        if self.field is None:
            return None

        # Normally bookmark start is immediately after field start.
        bookmark_start = self.field.start.next_sibling
        if isinstance(bookmark_start, BookmarkStart):
            return bookmark_start

        # But sometimes it can be immediately before ...
        bookmark_start = self.field.start.previous_sibling
        if isinstance(bookmark_start, BookmarkStart):
            return bookmark_start

        # ... or immediately before and above.
        return self.resolve_bookmark_start_before_parent(self.field.start)

    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener = ..., /) -> Node:
        from aspose.words_foss.model.text.inline import Inline
        if cloningListener is ...:
            return Inline.clone(self, isCloneChildren)

        lhs = Inline.clone(self, isCloneChildren, cloningListener)
        lhs.form_field_pr = attrcollectionextension.clone(self.form_field_pr)
        lhs._FormField__field_cache = None
        return lhs

    def copy_properties_to_form_field(self, oldFieldValueInline: Inline) -> None:
        from aspose.words_foss.model.text.inline import Inline

        if oldFieldValueInline is None:
            return

        self.run_pr = attrcollectionextension.clone(oldFieldValueInline.run_pr)

        if self.field is None:
            return

        for node in self.field.get_field_result_range():

            if node is self:
                continue

            inline = node if isinstance(node, Inline) else None
            if inline is None:
                continue

            inline.run_pr = attrcollectionextension.clone(oldFieldValueInline.run_pr)

    @property
    def drop_down_selected_index(self) -> int:
        # RK This resolves to default value if needed.
        if self.form_field_pr.has_drop_down_result:
            return self.form_field_pr.drop_down_result
        else:
            return self.form_field_pr.drop_down_default

    @drop_down_selected_index.setter
    def drop_down_selected_index(self, value: int) -> None:
        self.form_field_pr.drop_down_result = value

    @property
    def drop_down_value(self) -> str:
        index = self.drop_down_selected_index
        if index < 0 or index >= self.drop_down_items.count:
            return ""

        return self.drop_down_items[index]

    @drop_down_value.setter
    def drop_down_value(self, value: str) -> None:
        for i in range(self.drop_down_items.count):
            if stringutil.equals_ignore_case(self.drop_down_items[i], value):
                self.drop_down_selected_index = i
                return

    @property
    def field(self) -> 'Field':
        if self._FormField__field_cache is None:
            field_start = self.get_field_start()
            if field_start is not None:
                self._FormField__field_cache = field_start.get_field()

        return self._FormField__field_cache

    @property
    def field_value_first_inline(self) -> Inline:
        from aspose.words_foss.model.text.inline import Inline

        if self.field is None:
            return None

        for node in self.field.get_field_result_range():

            inline = node if isinstance(node, Inline) else None
            if inline is not None:
                return inline

        return None

    @property
    def form_field_type(self) -> FormFieldType:
        from aspose.words_foss.model.fields.formfields.formfield import FormField

        if self.type_ == FieldType.FieldFormTextInput:
            return FormFieldType.TextInput
        elif self.type_ == FieldType.FieldFormCheckBox:
            return FormFieldType.CheckBox
        elif self.type_ == FieldType.FieldFormDropDown:
            return FormFieldType.DropDown
        else:
            raise InvalidOperationException(FormField._FormField__unknown_form_field_type)

    def get_field_start(self) -> 'FieldStart':
        from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition

        # The implementation of this method should be in sync with FieldStart.FormField implementation.
        level = 0
        position = DocumentPosition.create_position_before(self)

        while True:
            node = position.node
            node_type = node.node_type

            if node_type == NodeType.FieldStart:
                if level == 0:
                    return node

                level -= 1
            elif node_type == NodeType.FieldEnd:
                level += 1

            if not position.move(None, False, True, True, False, False):
                return None

    @property
    def name(self) -> str:
        return self.form_field_pr.name

    @name.setter
    def name(self, value: str) -> None:
        from aspose.words_foss.model.bookmarks.bookmarkfinder import BookmarkFinder

        argumentutil.check_not_null(value, "value")

        self.form_field_pr.name = value

        bmk_start = self.bookmark_start
        if bmk_start is not None:
            bmk_end = BookmarkFinder.find_bookmark_end(
                bmk_start.get_topmost_ancestor(), bmk_start.name, bmk_start)
            if bmk_end is not None:
                bmk_start.bookmark.name = self.form_field_pr.name

    def remove_field(self) -> None:
        from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart

        # If bookmark start is after the field start, then move the bookmark start to be before
        # the field start. This is to avoid deleting the bookmark start when deleting the field.
        if self.field is None:
            return

        bookmark_start = self.field.start.next_sibling
        if isinstance(bookmark_start, BookmarkStart):
            bookmark_start.remove()
            # because per OOXML spec one type of field (fldSimple) can be child of Sdt.
            self.field.start.first_non_markup_parent_node.insert_before(bookmark_start, self.field.start)

        self.field.remove()

    @staticmethod
    def resolve_bookmark_start_before_parent(fieldStart: 'FieldStart') -> BookmarkStart:
        from aspose.words_foss.model.bookmarks.bookmarkstart import BookmarkStart

        if fieldStart.parent_node is None:
            return None

        if not fieldStart.is_first_child:
            return None

        candidate = fieldStart.parent_node.previous_sibling
        return candidate if isinstance(candidate, BookmarkStart) else None

    @property
    def result(self) -> str:
        from aspose.words_foss.model.fields.formfields.formfield import FormField

        # Must do different things depending on the form field type.
        if self.type_ == FieldType.FieldFormTextInput:
            if self.field is None:
                return ""

            result = self.field.get_result(True)
            return "" if result == FormField.DefaultTextInputValue else result
        elif self.type_ == FieldType.FieldFormCheckBox:
            return "1" if self.checked else "0"
        elif self.type_ == FieldType.FieldFormDropDown:
            return self.drop_down_value
        else:
            raise InvalidOperationException(FormField._FormField__unknown_form_field_type)

    @result.setter
    def result(self, value: str) -> None:
        from aspose.words_foss.model.fields.formfields.formfield import FormField

        if self.type_ == FieldType.FieldFormTextInput:
            # WORDSNET-522 We need to remember the old field value first Inline, because it will be excluded
            # from the node tree and the new field value Inlines will be inserted.
            old_field_value_first_inline = self.field_value_first_inline

            self.field.result = value if value is not None else self.text_input_default

            # WORDSNET-522 We need to copy the properties from the old field value first Inline
            # to the FormField and to the new field value Inlines.
            if old_field_value_first_inline is not None:
                self.copy_properties_to_form_field(old_field_value_first_inline)
        elif self.type_ == FieldType.FieldFormCheckBox:
            argumentutil.check_not_null(value, "value")

            # RK It is okay to parse like this because we want to throw an exception to the user if he gives us some rubbish.
            self.checked = formatterpal.parse_int(value) != 0
        elif self.type_ == FieldType.FieldFormDropDown:
            argumentutil.check_not_null(value, "value")

            self.drop_down_value = value
        else:
            raise InvalidOperationException(FormField._FormField__unknown_form_field_type)

    def set_null_text_form_field_result(self, newValue: object) -> bool:
        if newValue is not None:
            return False

        text_input_type = self.text_input_type
        if text_input_type in (TextFormFieldType.Regular, TextFormFieldType.Number, TextFormFieldType.Date):
            self.result = None
            return True
        elif text_input_type in (
            TextFormFieldType.CurrentDate,
            TextFormFieldType.CurrentTime,
            TextFormFieldType.Calculated,
        ):
            return False
        else:
            raise ArgumentOutOfRangeException()

    def set_run_attr(self, key: int, value: object) -> None:
        from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource

        self.run_pr.set_attr(key, value)

        if self.field is None:
            return

        for node in self.field.get_field_result_range():

            if node is self:
                continue

            run_attr_source = node if isinstance(node, IRunAttrSource) else None
            if run_attr_source is None:
                continue

            run_attr_source.set_run_attr(key, value)

    def set_text_input_value(self, newValue: object) -> None:
        from aspose.words_foss.model.fields.formfields.formfield import FormField

        if self.type_ != FieldType.FieldFormTextInput:
            raise InvalidOperationException("The form field is not a text form field.")

        if self.set_null_text_form_field_result(newValue):
            return

        text_input_type = self.text_input_type
        if text_input_type == TextFormFieldType.Regular:
            char_case = self.string_to_char_case(self.text_input_format)
            self.result = stringutil.format_char_case(newValue, char_case)
        elif text_input_type == TextFormFieldType.Number:
            field_options = self.fetch_document().field_options
            formatting_options = (
                field_options.get_number_formatting_options()
                | NumberFormattingOptions.IgnoreUnmatchedDigitPlaceholder
                | NumberFormattingOptions.IsMultiplyPercent
            )

            # Convert.ToDouble(object)
            if newValue is None:
                double_value = 0.0
            elif isinstance(newValue, str):
                double_value = NumberParsing.parse_double(
                    newValue,
                    NumberStyles.Float | NumberStyles.AllowThousands,
                    CultureInfo.current_culture,
                )
            else:
                double_value = float(newValue)

            self.result = formatterpal.number_to_str_ms_word(
                double_value, self.text_input_format, formatting_options)
        elif text_input_type == TextFormFieldType.Date:
            self.result = wordutil.format_date_time(newValue, self.text_input_format)
        elif text_input_type in (
            TextFormFieldType.CurrentDate,
            TextFormFieldType.CurrentTime,
            TextFormFieldType.Calculated,
        ):
            raise InvalidOperationException("Cannot set the form field value because it is calculated.")
        else:
            raise InvalidOperationException(FormField._FormField__unknown_form_field_type)

    @staticmethod
    def string_to_char_case(charCase: str) -> CharCase:
        charCase = charCase.lower()
        if charCase == "uppercase":
            return CharCase.Upper
        elif charCase == "lowercase":
            return CharCase.Lower
        elif charCase == "first capital":
            return CharCase.FirstCap
        elif charCase == "title case":
            return CharCase.Caps
        else:
            return CharCase.Default

    @property
    def text_input_default(self) -> str:
        return self.form_field_pr.text_input_default

    @text_input_default.setter
    def text_input_default(self, value: str) -> None:
        from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
        from aspose.words_foss.model.nodes.manipulation.noderemover import NodeRemover

        self.form_field_pr.text_input_default = value

        if self.text_input_type == TextFormFieldType.Calculated:
            # We are dealing with a calculated form field: remove the inner formula field
            # and insert a completely new one.

            # Jump to the form field code so we can have the range of the formula field and delete it.
            start_node = self.field.start.next_sibling_of_type(NodeType.Run)
            NodeRemover.remove(start_node, False, self, False)

            # Insert the new inner formula field, no need to update just yet.
            builder = DocumentBuilder(self.fetch_document())
            builder.move_to(self)
            builder.insert_field(value, "")

            # Update this field, it will update the inner formula first.
            self.field.update()

    @property
    def type_(self) -> FieldType:
        return self.field.type_ if self.field is not None else FieldType.FieldNone


from inspect import getattr_static as _static

FormField_partial_part_1.clone = _api.keywords(_static(FormField_partial_part_1, 'clone'), False, [['isCloneChildren', 'cloningListener'], ['isCloneChildren']])
FormField_partial_part_1.set_text_input_value = _api.keywords(_static(FormField_partial_part_1, 'set_text_input_value'), False, [['newValue']])

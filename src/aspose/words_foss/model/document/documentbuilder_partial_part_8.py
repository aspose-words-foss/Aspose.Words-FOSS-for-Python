from __future__ import annotations

from typing import overload

from aspose.words_foss.model.text.run import Run
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from aspose.words_foss.model.bookmarks.bookmarkfinder import BookmarkFinder
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.fields.formfields.dropdownitemcollection import DropDownItemCollection
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.formfields.formfield import FormField
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.nodes.nodeutil import find_next_paragraph
    from aspose.words_foss.model.fields.formfields.textformfieldtype import TextFormFieldType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    BookmarkFinder = _lazy_import(globals(), 'BookmarkFinder', 'aspose.words_foss.model.bookmarks.bookmarkfinder', 'BookmarkFinder')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    DropDownItemCollection = _lazy_import(globals(), 'DropDownItemCollection', 'aspose.words_foss.model.fields.formfields.dropdownitemcollection', 'DropDownItemCollection')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    FormField = _lazy_import(globals(), 'FormField', 'aspose.words_foss.model.fields.formfields.formfield', 'FormField')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')
    find_next_paragraph = _lazy_import(globals(), 'find_next_paragraph', 'aspose.words_foss.model.nodes.nodeutil', 'find_next_paragraph')


class DocumentBuilder_partial_part_8:
    def end_hyperlink(self) -> FieldEnd:
        return self.insert_field_end(FieldType.FieldHyperlink, True)

    @overload
    def insert_check_box(self, name: str, checkedValue: bool, size: int, /) -> FormField: ...
    @overload
    def insert_check_box(self, name: str, defaultValue: bool, checkedValue: bool, size: int, /) -> FormField: ...
    def insert_check_box(self, name: str, checkedValue: bool, size: int | bool, size_4: int = ..., /) -> FormField:
        if size_4 is ...:
            default_value = checkedValue
            checked_value = checkedValue
            size_value = size
        else:
            default_value = checkedValue
            checked_value = size
            size_value = size_4
        if name is None:
            raise ArgumentNullException("name")
        if size_value < 0:
            raise ArgumentOutOfRangeException("size")

        self.insert_field_start(FieldType.FieldFormCheckBox)
        if stringutil.has_chars(name):
            self.start_bookmark(name)
        self.insert_field_code(" FORMCHECKBOX ")
        field_end = self.insert_field_end(FieldType.FieldFormCheckBox, False)
        if stringutil.has_chars(name):
            self.end_bookmark(name)

        form_field = self.insert_form_field_node(field_end)
        form_field.name = name
        form_field.default = default_value
        form_field.checked = checked_value
        if size_value != 0:
            form_field.is_check_box_exact_size = True
            form_field.check_box_size = size_value
        else:
            form_field.is_check_box_exact_size = False
            form_field.check_box_size = 10
        return form_field

    def insert_combo_box(self, name: str, items: list[str], selectedIndex: int) -> FormField:
        if name is None:
            raise ArgumentNullException("name")
        if items is None:
            raise ArgumentNullException("items")
        if len(items) > DropDownItemCollection.MaxItemsCount:
            raise ArgumentException("items")
        if (selectedIndex < 0) or (selectedIndex >= len(items)):
            raise ArgumentOutOfRangeException("selectedIndex")

        self.insert_field_start(FieldType.FieldFormDropDown)
        if stringutil.has_chars(name):
            self.start_bookmark(name)
        self.insert_field_code(" FORMDROPDOWN ")
        field_end = self.insert_field_end(FieldType.FieldFormDropDown, False)
        if stringutil.has_chars(name):
            self.end_bookmark(name)

        form_field = self.insert_form_field_node(field_end)
        form_field.name = name
        form_field.drop_down_selected_index = selectedIndex
        for item in items:
            form_field.drop_down_items.add(item)
        return form_field

    def insert_text_input(self, name: str, type: TextFormFieldType, format: str, fieldValue: str, maxLength: int) -> FormField:
        if name is None:
            raise ArgumentNullException("name")
        if format is None:
            raise ArgumentNullException("format")
        if fieldValue is None:
            raise ArgumentNullException("fieldValue")
        if maxLength < 0:
            raise ArgumentOutOfRangeException("maxLength")

        self.insert_field_start(FieldType.FieldFormTextInput)
        if stringutil.has_chars(name):
            self.start_bookmark(name)
        self.insert_field_code(" FORMTEXT ")
        field_separator_node = self.insert_field_separator(FieldType.FieldFormTextInput)

        field_result = fieldValue if stringutil.has_chars(fieldValue) else FormField.DefaultTextInputValue
        field_result_node = Run(self._DocumentBuilder__doc, field_result, self.get_run_pr_copy())
        self.insert_node(field_result_node)

        last_inserted_node = self.insert_field_end(FieldType.FieldFormTextInput, True)
        if stringutil.has_chars(name):
            last_inserted_node = self.end_bookmark(name)

        form_field = self.insert_form_field_node(field_separator_node)
        form_field.name = name
        form_field.text_input_type = type
        form_field.text_input_format = format
        form_field.result = fieldValue
        form_field.max_length = maxLength

        self.move_to(last_inserted_node.first_non_markup_parent_node, last_inserted_node.next_sibling)
        return form_field

    @overload
    def move_to_bookmark(self, bookmarkName: str, /) -> bool: ...
    @overload
    def move_to_bookmark(self, bookmarkName: str, isStart: bool, isAfter: bool, /) -> bool: ...
    def move_to_bookmark(self, bookmarkName: str, isStart: bool = ..., isAfter: bool = ..., /) -> bool:
        if isStart is ...:
            isStart = True
            isAfter = True
        if bookmarkName is None:
            raise ArgumentNullException("bookmarkName")

        doc = self._DocumentBuilder__doc
        if isStart:
            bookmark_node = BookmarkFinder.find_bookmark_start(doc, bookmarkName)
        else:
            bookmark_node = BookmarkFinder.find_bookmark_end(doc, bookmarkName)

        if bookmark_node is None:
            return False

        if isStart:
            bookmark_start = bookmark_node
        else:
            bookmark_start = BookmarkFinder.find_bookmark_start(self.document, bookmarkName, bookmark_node)

        if bookmark_start is not None and bookmark_start.is_column:
            if isStart:
                bookmark_end = BookmarkFinder.find_bookmark_end(self.document, bookmarkName, bookmark_start)
            else:
                bookmark_end = bookmark_node
            if self.move_to_column_bookmark(bookmark_start, bookmark_end, isStart):
                return True

        if bookmark_node.node_level == NodeLevel.Inline:
            target_node = bookmark_node.next_sibling if isAfter else bookmark_node
            self.move_to(bookmark_node.first_non_markup_parent_node, target_node)
        else:
            paragraph = find_next_paragraph(bookmark_node)
            if paragraph is None:
                return False
            self.move_to(paragraph, paragraph.first_child)

        return True

    @overload
    def start_hyperlink(self, href: str, target: str, screenTip: str, /) -> 'FieldBundle': ...
    @overload
    def start_hyperlink(self, fieldCode: 'FieldCodeHyperlink', /) -> 'FieldBundle': ...
    @overload
    def start_hyperlink(self, urlOrBookmark: str, isBookmark: bool, target: str, screenTip: str, /) -> 'FieldBundle': ...
    def start_hyperlink(self, href: 'str | FieldCodeHyperlink', target: str | bool = ..., screenTip: str = ..., screenTip_4: str = ..., /) -> 'FieldBundle':
        from aspose.words_foss.model.fields.nodes.fieldbundle import FieldBundle

        if target is ...:
            start = self.insert_field_start(FieldType.FieldHyperlink)
            self.insert_field_code(href.to_field_code_string())
            separator = self.insert_field_separator(FieldType.FieldHyperlink)
            return FieldBundle(start, separator, None)

        if screenTip_4 is ...:
            is_bookmark = uriutil.is_sub_address_only(href)
            url_or_bookmark = uriutil.get_sub_address(href) if is_bookmark else href
            target_value = target
            screen_tip_value = screenTip
        else:
            url_or_bookmark = href
            is_bookmark = target
            target_value = screenTip
            screen_tip_value = screenTip_4

        from aspose.words_foss.model.fields.fieldcode.fieldcodehyperlink import FieldCodeHyperlink

        start = self.insert_field_start(FieldType.FieldHyperlink)
        field_code = FieldCodeHyperlink()
        field_code.target = target_value
        field_code.screen_tip = screen_tip_value
        if is_bookmark:
            field_code.sub_address = url_or_bookmark
        else:
            field_code.address = uriutil.get_address(url_or_bookmark)
            field_code.sub_address = uriutil.get_sub_address(url_or_bookmark)
        self.insert_field_code(field_code.to_field_code_string())
        separator = self.insert_field_separator(FieldType.FieldHyperlink)
        return FieldBundle(start, separator, None)


from inspect import getattr_static as _static

DocumentBuilder_partial_part_8.insert_check_box = _api.keywords(_static(DocumentBuilder_partial_part_8, 'insert_check_box'), False, [['name', 'checkedValue', 'size'], ['name', 'defaultValue', 'checkedValue', 'size']])
DocumentBuilder_partial_part_8.insert_combo_box = _api.keywords(_static(DocumentBuilder_partial_part_8, 'insert_combo_box'), False, [['name', 'items', 'selectedIndex']])
DocumentBuilder_partial_part_8.insert_text_input = _api.keywords(_static(DocumentBuilder_partial_part_8, 'insert_text_input'), False, [['name', 'type', 'format', 'fieldValue', 'maxLength']])
DocumentBuilder_partial_part_8.move_to_bookmark = _api.keywords(_static(DocumentBuilder_partial_part_8, 'move_to_bookmark'), False, [['bookmarkName'], ['bookmarkName', 'isStart', 'isAfter']])

from __future__ import annotations

from aspose.words_foss.rw.html.reader.htmlcontrolreader import HtmlControlReader
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.rw.html.css.documentstyleresolver.documentformatter import DocumentFormatter
    from aspose.words_foss.rw.html.reader.htmloptionelementinfo import HtmlOptionElementInfo
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.markup.sdt.sdtlistitem import SdtListItem
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    SdtListItem = _lazy_import(globals(), 'SdtListItem', 'aspose.words_foss.model.markup.sdt.sdtlistitem', 'SdtListItem')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')


class HtmlControlAsSdtReader(HtmlControlReader):

    def __init__(self, builder: DocumentBuilder, documentFormatter: DocumentFormatter) -> None:
        super().__init__(builder, documentFormatter)

    @staticmethod
    def add_item_to_sdt_drop_down(dropDown: StructuredDocumentTag, displayText: str, value: str, isSelected: bool) -> None:
        if not stringutil.has_chars(value) and not stringutil.has_chars(displayText):
            return

        if not stringutil.has_chars(value):
            value = displayText

        list_item = SdtListItem(displayText, value) if stringutil.has_chars(displayText) else SdtListItem(value)

        dropDown.list_items.add(list_item)
        if isSelected or dropDown.list_items.count == 1:
            dropDown.list_items.selected_value = list_item

    def create_sdt(self, name: str, sdtType: SdtType, enabled: bool) -> StructuredDocumentTag:
        sdt = StructuredDocumentTag(self.builder.document, sdtType, MarkupLevel.Inline)
        sdt.lock_contents = not enabled
        if stringutil.has_chars(name):
            sdt.title = name
            sdt.tag = name

        self.formatter.to_font(sdt.contents_font, self.builder.current_paragraph.paragraph_style)
        self.builder.insert_node(sdt)
        return sdt

    def create_sdt_control_node(self, name: str, sdtType: SdtType, enabled: bool) -> StructuredDocumentTag:
        sdt = self.create_sdt(name, sdtType, enabled)
        if sdt.is_showing_placeholder_text:
            sdt.placeholder_name = self.get_default_placeholder_name(sdtType)
        return sdt

    def get_default_placeholder_name(self, sdtType: SdtType) -> str:
        return self.builder.document.sdt_placeholder_manager.fetch_placeholder_by_type(sdtType).name

    def insert_checkbox_control(self, name: str, disabled: bool, editable: bool, value: bool) -> None:
        sdt = self.create_sdt_control_node(name, SdtType.Checkbox, editable)
        sdt.checked = value

    def insert_date_control(self, name: str, enabled: bool, value: str, maxLength: int) -> None:
        sdt = self.create_sdt_control_node(name, SdtType.Date, enabled)
        sdt.date_display_format = formatterpal.get_short_date_pattern_current()
        sdt.full_date = formatterpal.try_parse_date_time_current(value)

    def insert_drop_down_control(self, name: str, enabled: bool, items: list[HtmlOptionElementInfo]) -> None:
        drop_down = self.create_sdt_control_node(name, SdtType.DropDownList, enabled)
        for html_option_info in items:
            HtmlControlAsSdtReader.add_item_to_sdt_drop_down(
                drop_down,
                html_option_info.text,
                html_option_info.value,
                html_option_info.is_selected,
            )

    def insert_text_control(self, name: str, value: str, enabled: bool, maxLength: int, placeholder: str) -> None:
        value_exists = stringutil.has_chars(value)
        placeholder_exists = stringutil.has_chars(placeholder)

        sdt = self.create_sdt(name, SdtType.PlainText, enabled)
        sdt.placeholder_name = (
            self.builder.document.sdt_placeholder_manager.create_custom_placeholder(placeholder)
            if placeholder_exists
            else self.get_default_placeholder_name(SdtType.PlainText)
        )

        placeholder_style = sdt.first_child.run_pr.istd
        sdt.get_child_nodes(NodeType.Any, False).clear()

        run = Run(self.builder.document, value if value_exists else placeholder)
        self.formatter.to_font(run.font, self.builder.current_paragraph.paragraph_style)

        if not value_exists and placeholder_exists:
            run.run_pr.istd = placeholder_style

        sdt.append_child(run)
        sdt.is_showing_placeholder_text = not value_exists
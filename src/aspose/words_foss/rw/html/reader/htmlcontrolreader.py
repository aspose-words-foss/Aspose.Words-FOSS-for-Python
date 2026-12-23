from __future__ import annotations
from abc import ABC, abstractmethod

from aspose.words_foss.model.document.document import Document
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import MemoryStream
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.rw.html.css.documentstyleresolver.documentformatter import DocumentFormatter
    from aspose.words_foss.rw.html.parser.htmlattribute import HtmlAttribute
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.rw.html.reader.htmloptionelementinfo import HtmlOptionElementInfo
    from aspose.words_foss.model.drawing.ole.core.htmlolecontrol import HtmlOleControl
    from aspose.words_foss.model.drawing.ole.core.htmlolecontroltype import HtmlOleControlType
    from aspose.words_foss.rw.htmlcommon import htmlimageutil
else:
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    HtmlAttribute = _lazy_import(globals(), 'HtmlAttribute', 'aspose.words_foss.rw.html.parser.htmlattribute', 'HtmlAttribute')
    HtmlElementNode = _lazy_import(globals(), 'HtmlElementNode', 'aspose.words_foss.rw.html.parser.nodes.htmlelementnode', 'HtmlElementNode')
    HtmlOleControl = _lazy_import(globals(), 'HtmlOleControl', 'aspose.words_foss.model.drawing.ole.core.htmlolecontrol', 'HtmlOleControl')
    HtmlOleControlType = _lazy_import(globals(), 'HtmlOleControlType', 'aspose.words_foss.model.drawing.ole.core.htmlolecontroltype', 'HtmlOleControlType')
    htmlimageutil = _lazy_import(globals(), 'htmlimageutil', 'aspose.words_foss.rw.htmlcommon', 'htmlimageutil')


class HtmlControlReader(ABC):
    def __init__(self, builder: DocumentBuilder, documentFormatter: DocumentFormatter) -> None:

        self.__checked_radio_button_image: list[int] | None = None
        self.__unchecked_radio_button_image: list[int] | None = None
        self.__builder: DocumentBuilder = builder
        self.__document_formatter: DocumentFormatter = documentFormatter
        self.__html_ole_control_counter: int = 0

    @property
    def builder(self) -> DocumentBuilder:
        return self.__builder

    @property
    def formatter(self) -> DocumentFormatter:
        return self.__document_formatter

    def get_radio_button_image(self, doc: Document, isChecked: bool) -> list[int]:
        if isChecked:
            if self.__checked_radio_button_image is None:
                self.__checked_radio_button_image = htmlimageutil.create_radio_button_image(doc, True)
            return self.__checked_radio_button_image
        else:
            if self.__unchecked_radio_button_image is None:
                self.__unchecked_radio_button_image = htmlimageutil.create_radio_button_image(doc, False)
            return self.__unchecked_radio_button_image

    def handle_input(self, node: HtmlElementNode, type: str) -> None:
        name = node.attributes.get_attribute_value("name", "")
        value = node.attributes.get_attribute_value("value", "")
        max_length = node.attributes.get_attribute_value("maxlength", 0)
        disabled = node.attributes["disabled"] is not None
        read_only = node.attributes["readonly"] is not None
        editable = not disabled and not read_only

        if type == "checkbox":
            is_checked = node.attributes["checked"] is not None
            self.insert_checkbox_control(name, disabled, editable, is_checked)
        elif type == "date":
            self.insert_date_control(name, editable, value, max_length)
        elif type == "radio":
            self.insert_radio_button(node)
        elif type == "reset":
            self.__document_formatter.to_font(
                self.builder.font,
                self.builder.current_paragraph.paragraph_style,
            )
            self.builder.insert_field("MACROBUTTON ResetFormField [" + value + "]")
        elif type == "submit" or type == "button":
            self.__document_formatter.to_font(
                self.builder.font,
                self.builder.current_paragraph.paragraph_style,
            )
            self.builder.insert_field("MACROBUTTON DoFieldClick  [" + value + "]")
        elif type == "hidden":
            # unusable
            pass
        else:
            # WORDSNET-21408 Take into account a placeholder attribute of an input HTML element.
            placeholder = node.attributes.get_attribute_value("placeholder", "")
            self.insert_text_control(name, value, editable, max_length, placeholder)

    def handle_select(self, node: HtmlElementNode, items: list[HtmlOptionElementInfo]) -> None:
        name = node.attributes.get_attribute_value("name", "dropdown")
        disabled = node.attributes["disabled"] is not None
        read_only = node.attributes["readonly"] is not None

        self.insert_drop_down_control(name, not disabled and not read_only, items)

    @abstractmethod
    def insert_checkbox_control(self, name: str, disabled: bool, editable: bool, isChecked: bool) -> None:
        raise NotImplementedError

    @abstractmethod
    def insert_date_control(self, name: str, editable: bool, value: str, maxLength: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def insert_drop_down_control(self, name: str, enabled: bool, items: list[HtmlOptionElementInfo]) -> None:
        raise NotImplementedError

    def insert_radio_button(self, node: HtmlElementNode) -> None:
        # WORDSNET-14401 Radio buttons were not shown as 'selected' or 'checked' when converting to fixed html.
        is_checked = node.attributes["checked"] is not None
        image_bytes = self.get_radio_button_image(self.builder.document, is_checked)

        input_node = HtmlElementNode("input")
        input_node.attributes.add(HtmlAttribute("type", "radio"))
        supported_attributes = ["name", "disabled", "checked", "value", "required", "form", "alt"]
        for attr_name in supported_attributes:
            attribute = node.attributes[attr_name]
            if attribute is not None:
                # MS Word "understands" only empty 'checked' or 'checked=true' attributes. We can't generate
                # empty attributes because use SerializeToXml() method (XML doesn't support empty attributes),
                # so we use 'checked=true' to check on the radio button control.
                if attr_name == "checked":
                    attribute = HtmlAttribute("checked", "true")

                input_node.attributes.add(attribute)

        self.__html_ole_control_counter += 1
        ole_control = HtmlOleControl(
            f"DefOcxName{self.__html_ole_control_counter}",
            HtmlOleControlType.Option,
            input_node.serialize_to_xml(),
        )
        memory_stream = MemoryStream(image_bytes)
        self.builder.insert_html_ole_control(ole_control, memory_stream)

    @abstractmethod
    def insert_text_control(self, name: str, value: str, enabled: bool, maxLength: int, placeholder: str) -> None:
        raise NotImplementedError
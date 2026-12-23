from __future__ import annotations

from typing import TYPE_CHECKING

from dotnet.drawing import Color
from aspose.words_foss.model.styles.styletype import StyleType

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.drawing.drcolor import DrColor
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.document.suspendmappedcustomxmlupdatedocument import SuspendMappedCustomXmlUpdateDocument
    from aspose.words_foss.model.styles import styleindex
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    Font = _lazy_import(globals(), 'Font', 'aspose.words_foss.model.text.font', 'Font')
    SuspendMappedCustomXmlUpdateDocument = _lazy_import(globals(), 'SuspendMappedCustomXmlUpdateDocument', 'aspose.words_foss.model.document.suspendmappedcustomxmlupdatedocument', 'SuspendMappedCustomXmlUpdateDocument')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')

if TYPE_CHECKING:
    from aspose.words_foss.model.markup.sdt.sdtappearance import SdtAppearance
    from aspose.words_foss.model.styles.style import Style


class StructuredDocumentTag_partial_part_2:

    @property
    def appearance(self) -> SdtAppearance:
        return self._StructuredDocumentTag__appearance

    @appearance.setter
    def appearance(self, value: SdtAppearance) -> None:
        self._StructuredDocumentTag__appearance = value

        from aspose.words_foss.model.markup.sdt import sdtcontentupdater
        sdtcontentupdater.update_non_bound_data_content(self)

    @property
    def base_color(self) -> DrColor:
        return self._StructuredDocumentTag__base_color

    @base_color.setter
    def base_color(self, value: DrColor) -> None:
        self._StructuredDocumentTag__base_color = value

    def clear(self) -> None:
        from aspose.words_foss.model.markup.sdt import sdtcontenthelper
        with SuspendMappedCustomXmlUpdateDocument(self.document):
            sdtcontenthelper.clear(self)

    @property
    def color(self) -> Color:
        if self.base_color is not None:
            return self.base_color.to_native_color()
        return DrColor.Empty.to_native_color()

    @color.setter
    def color(self, value: Color) -> None:
        self.base_color = DrColor.from_native_color(value)

    @property
    def end_character_font(self) -> Font:
        if self._StructuredDocumentTag__end_character_font is None:
            self._StructuredDocumentTag__end_character_font = Font(self.end_character_run_pr, self.document)

        return self._StructuredDocumentTag__end_character_font

    @staticmethod
    def get_character_style(style: Style) -> Style:
        if style.type_ == StyleType.Character:
            return style

        linked_style = style.styles.get_by_istd(style.linked_istd, False)

        if linked_style is not None and linked_style.type_ == StyleType.Character:
            return linked_style

        return None

    @property
    def is_label_defined(self) -> bool:
        return self._StructuredDocumentTag__is_label_defined

    @property
    def is_showing_placeholder_text(self) -> bool:
        return self._StructuredDocumentTag__is_showing_plc_hdr

    @is_showing_placeholder_text.setter
    def is_showing_placeholder_text(self, value: bool) -> None:
        self._StructuredDocumentTag__is_showing_plc_hdr = value

    @property
    def is_temporary(self) -> bool:
        return self._StructuredDocumentTag__is_temporary

    @is_temporary.setter
    def is_temporary(self, value: bool) -> None:
        self._StructuredDocumentTag__is_temporary = value

    @property
    def label(self) -> int:
        return self._StructuredDocumentTag__label

    @label.setter
    def label(self, value: int) -> None:
        self._StructuredDocumentTag__label = value
        self._StructuredDocumentTag__is_label_defined = True

    @property
    def lock_content_control(self) -> bool:
        return self._StructuredDocumentTag__lock_content_control

    @lock_content_control.setter
    def lock_content_control(self, value: bool) -> None:
        self._StructuredDocumentTag__lock_content_control = value

    @property
    def lock_contents(self) -> bool:
        return self._StructuredDocumentTag__lock_contents

    @lock_contents.setter
    def lock_contents(self, value: bool) -> None:
        self._StructuredDocumentTag__lock_contents = value

    @property
    def placeholder_name(self) -> str:
        return self._StructuredDocumentTag__placeholder_name

    @placeholder_name.setter
    def placeholder_name(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.set_placeholder_name_core(value)
        attached_block = self.document.sdt_placeholder_manager.find_placeholder(self, False)
        if attached_block is not None:  # found placeholder in the glossary
            self._StructuredDocumentTag__placeholder = attached_block

            # populate content from custom placeholder to default text inside Sdt.
            if self.is_showing_placeholder_text or self.xml_mapping.is_empty or not self.xml_mapping.is_valid:
                # clean the contents and populate with new content from placeholder.
                from aspose.words_foss.model.markup.sdt import sdtcontenthelper
                self.remove_all_children()
                sdtcontenthelper.insert_default_content(self, False)
        else:
            raise InvalidOperationException(
                "BuildingBlock with such Name does not exist in the document glossary.")

    def set_appearance_internal(self, appearance: SdtAppearance) -> None:
        self._StructuredDocumentTag__appearance = appearance

    def set_placeholder_name_core(self, value: str) -> None:
        if stringutil.has_chars(value):
            self._StructuredDocumentTag__placeholder_name = value

    @property
    def style(self) -> Style:
        style = self.document.styles.fetch_by_istd(
            self._StructuredDocumentTag__contents_run_pr.istd,
            styleindex.DefaultParagraphFont)
        if style.istd == styleindex.DefaultParagraphFont:
            return style

        linked_style = style.styles.get_by_istd(style.linked_istd, False)

        if linked_style is not None and linked_style.type_ == StyleType.Paragraph:
            return linked_style

        if linked_style is None and style.type_ == StyleType.Character:
            return style

        return None

    @style.setter
    def style(self, value: Style) -> None:
        if value is None:
            raise ArgumentNullException("value")

        if value.document is not self.document:
            raise ArgumentException("This style belongs to a different document.")

        character_style = self.get_character_style(value)
        if character_style is None:
            raise InvalidOperationException(
                "Cannot apply this style to the SDT: Style should be a character or a linked one.")

        style_istd = character_style.istd

        # Setting DefaultParagraphFont in Word removes the info about the Style.
        if character_style.istd == styleindex.DefaultParagraphFont:
            style_istd = styleindex.Nil

        self._StructuredDocumentTag__contents_run_pr.istd = style_istd

    @property
    def style_name(self) -> str:
        return self.style.name

    @style_name.setter
    def style_name(self, value: str) -> None:
        self.style = self.document.styles.fetch_by_name(value)

    @property
    def tab_index(self) -> int:
        return self._StructuredDocumentTag__tab_index

    @tab_index.setter
    def tab_index(self, value: int) -> None:
        self._StructuredDocumentTag__tab_index = value

    @property
    def theme_shade(self) -> str:
        return self._StructuredDocumentTag__theme_shade

    @theme_shade.setter
    def theme_shade(self, value: str) -> None:
        self._StructuredDocumentTag__theme_shade = value

    @property
    def theme_tint(self) -> str:
        return self._StructuredDocumentTag__theme_tint

    @theme_tint.setter
    def theme_tint(self, value: str) -> None:
        self._StructuredDocumentTag__theme_tint = value

    @property
    def title(self) -> str:
        return self._StructuredDocumentTag__title

    @title.setter
    def title(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self._StructuredDocumentTag__title = value

    def update_checkbox_content(self, isChecked: bool) -> None:
        from aspose.words_foss.model.markup.sdt import sdtcontenthelper
        sdtcontenthelper.update_checkbox_content(self)

        if self.xml_mapping is None or self.xml_mapping.is_empty:
            return

        string_value = self.xml_mapping.get_value()

        # WORDSNET-20775 XmlMapping can be not null and not empty, but without related custom xml.
        # In this case we should skip it - impossible to update the non existing xml.
        if string_value is None:
            return

        # Update data bound XML if value changed.
        bound_value = (string_value == "1") or (string_value == "true")

        if bound_value != isChecked:
            self.xml_mapping.set_value("true" if isChecked else "false")

    def update_placeholder_reference(self, forcePlaceholderLookup: bool) -> None:
        # Find building block corresponding to this placeholder, if not found create a new one.
        if ((forcePlaceholderLookup or self._StructuredDocumentTag__placeholder is None)
                and stringutil.has_chars(self.placeholder_name)):
            self._StructuredDocumentTag__placeholder = self.document.sdt_placeholder_manager.find_placeholder(
                self, True)

        self.document.sdt_placeholder_manager.increment_reference(self)

    @property
    def word_open_xml(self) -> str:
        from aspose.words_foss.rw.docx.writer.opcdocumentfragmentwriter import OpcDocumentFragmentWriter
        writer = OpcDocumentFragmentWriter()
        return writer.save_to_string(self)

    @property
    def word_open_xml_minimal(self) -> str:
        from aspose.words_foss.rw.docx.writer.opcdocumentfragmentwriter import OpcDocumentFragmentWriter
        writer = OpcDocumentFragmentWriter(True)
        return writer.save_to_string(self)

    @property
    def xml_mapping(self) -> 'XmlMapping':
        return self._StructuredDocumentTag__xml_mapping
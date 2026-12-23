from __future__ import annotations
from aspose.words_foss.model.saving.htmlsaveoptions_partial_part_1 import HtmlSaveOptions_partial_part_1
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.words_foss.model.saving.saveoptions import SaveOptions
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.saving.cssstylesheettype import CssStyleSheetType
    from aspose.words_foss.model.saving.documentsplitcriteria import DocumentSplitCriteria
    from dotnet.encoding import Encoding
    from dotnet.encoding import UTF8Encoding
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.model.saving.exportheadersfootersmode import ExportHeadersFootersMode
    from aspose.words_foss.model.saving.exportlistlabels import ExportListLabels
    from aspose.words_foss.model.saving.htmlelementsizeoutputmode import HtmlElementSizeOutputMode
    from aspose.words_foss.model.saving.htmlofficemathoutputmode import HtmlOfficeMathOutputMode
    from aspose.words_foss.model.saving.htmlversion import HtmlVersion
    from aspose.words_foss.rw.saveimageoptions import SaveImageOptions
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    CssStyleSheetType = _lazy_import(globals(), 'CssStyleSheetType', 'aspose.words_foss.model.saving.cssstylesheettype', 'CssStyleSheetType')
    DocumentSplitCriteria = _lazy_import(globals(), 'DocumentSplitCriteria', 'aspose.words_foss.model.saving.documentsplitcriteria', 'DocumentSplitCriteria')
    UTF8Encoding = _lazy_import(globals(), 'UTF8Encoding', 'dotnet.encoding', 'UTF8Encoding')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ExportHeadersFootersMode = _lazy_import(globals(), 'ExportHeadersFootersMode', 'aspose.words_foss.model.saving.exportheadersfootersmode', 'ExportHeadersFootersMode')
    ExportListLabels = _lazy_import(globals(), 'ExportListLabels', 'aspose.words_foss.model.saving.exportlistlabels', 'ExportListLabels')
    HtmlElementSizeOutputMode = _lazy_import(globals(), 'HtmlElementSizeOutputMode', 'aspose.words_foss.model.saving.htmlelementsizeoutputmode', 'HtmlElementSizeOutputMode')
    HtmlOfficeMathOutputMode = _lazy_import(globals(), 'HtmlOfficeMathOutputMode', 'aspose.words_foss.model.saving.htmlofficemathoutputmode', 'HtmlOfficeMathOutputMode')
    HtmlVersion = _lazy_import(globals(), 'HtmlVersion', 'aspose.words_foss.model.saving.htmlversion', 'HtmlVersion')
    SaveImageOptions = _lazy_import(globals(), 'SaveImageOptions', 'aspose.words_foss.rw.saveimageoptions', 'SaveImageOptions')

if TYPE_CHECKING:
    from aspose.words_foss.model.saving.icsssavingcallback import ICssSavingCallback
    from aspose.words_foss.model.saving.idocumentpartsavingcallback import IDocumentPartSavingCallback


class HtmlSaveOptions(HtmlSaveOptions_partial_part_1, SaveOptions):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, saveFormat: SaveFormat, /) -> None: ...
    def __init__(self, saveFormat: SaveFormat = ..., /) -> None:
        super().__init__()
        if saveFormat is ...:
            saveFormat = SaveFormat.Html
        self.__save_image_options: SaveImageOptions = SaveImageOptions()
        self.__save_format: SaveFormat = SaveFormat.Unknown
        self.__export_time_stamps: bool = True
        self.__export_language_information: bool = False
        self.__resource_folder: str = ""
        self.__resource_folder_alias: str = ""
        self.__images_folder: str = ""
        self.__images_folder_alias: str = ""
        self.__css_style_sheet_file_name: str = ""
        self.__css_saving_callback: "ICssSavingCallback" = None
        self.__export_text_input_form_field_as_text: bool = False
        self.__export_drop_down_form_field_as_text: bool = False
        self.__export_headers_footers_mode: ExportHeadersFootersMode = ExportHeadersFootersMode.PerSection
        self.__allow_negative_indent: bool = False
        self.__export_document_properties: bool = False
        self.__export_roundtrip_information: bool = False
        self.__export_original_url_for_linked_images: bool = False
        self.__export_cid_urls_for_mhtml_resources: bool = False
        self.__css_style_sheet_type: CssStyleSheetType = CssStyleSheetType.Inline
        self.__table_width_output_mode: HtmlElementSizeOutputMode = HtmlElementSizeOutputMode.All
        self.__office_math_output_mode: HtmlOfficeMathOutputMode = HtmlOfficeMathOutputMode.Image
        self.__export_page_setup: bool = False
        self.__encoding: Encoding = UTF8Encoding(False)
        self.__export_xhtml_transitional: bool = False
        self.__html_version: HtmlVersion = HtmlVersion.Xhtml
        self.__export_relative_font_size: bool = False
        self.__export_font_resources: bool = False
        self.__font_resources_subsetting_size_threshold: int = 0
        self.__fonts_folder: str = ""
        self.__fonts_folder_alias: str = ""
        self.__document_split_criteria: DocumentSplitCriteria = DocumentSplitCriteria.None_
        self.__document_split_heading_level: int = 2
        self.__export_list_labels: ExportListLabels = ExportListLabels.Auto
        self.__document_part_saving_callback: "IDocumentPartSavingCallback" = None
        self.__export_toc_page_numbers: bool = False
        self.__mhtml_email_compatible: bool = True
        self.__navigation_map_level: int = 3
        self.__media_type: str = "text/html"
        self.__export_generic_font_families: bool = False
        self.__enforce_epub_compliance: bool = False
        self.__export_page_margins: bool = False
        self.__export_fonts_as_base_64: bool = False
        self.__css_class_names_prefix: str = ""
        self.__remove_java_script_from_links: bool = False
        self.__replace_backslash_with_yen_sign: bool = False
        self.__resolve_font_names: bool = False

        self.__save_image_options.ScaleImageToShapeSize = True
        self.__export_roundtrip_information = True
        self.update_ambiguous_text_font = True

        self.set_save_format_core(saveFormat)

        if saveFormat in (SaveFormat.Epub, SaveFormat.Azw3):
            self.export_headers_footers_mode = ExportHeadersFootersMode.None_
            self.css_style_sheet_type = CssStyleSheetType.External
            self.document_split_criteria = DocumentSplitCriteria.HeadingParagraph
            self.__export_roundtrip_information = False
        elif saveFormat == SaveFormat.Mhtml:
            self.__export_roundtrip_information = False

    @property
    def allow_negative_indent(self) -> bool:
        return self.__allow_negative_indent

    @allow_negative_indent.setter
    def allow_negative_indent(self, value: bool) -> None:
        self.__allow_negative_indent = value

    @property
    def css_saving_callback(self) -> "ICssSavingCallback":
        return self.__css_saving_callback

    @css_saving_callback.setter
    def css_saving_callback(self, value: "ICssSavingCallback") -> None:
        self.__css_saving_callback = value

    @property
    def css_style_sheet_file_name(self) -> str:
        return self.__css_style_sheet_file_name

    @css_style_sheet_file_name.setter
    def css_style_sheet_file_name(self, value: str) -> None:
        argumentutil.check_not_null(value, "CssStyleSheetFileName")
        self.__css_style_sheet_file_name = value

    @property
    def css_style_sheet_type(self) -> CssStyleSheetType:
        return self.__css_style_sheet_type

    @css_style_sheet_type.setter
    def css_style_sheet_type(self, value: CssStyleSheetType) -> None:
        self.__css_style_sheet_type = value

    @property
    def document_split_criteria(self) -> DocumentSplitCriteria:
        return self.__document_split_criteria

    @document_split_criteria.setter
    def document_split_criteria(self, value: DocumentSplitCriteria) -> None:
        self.__document_split_criteria = value

    @property
    def encoding(self) -> Encoding:
        return self.__encoding

    @_api.convert('web_name', 'dotnet.encoding:Encoding.get_encoding')  # integrate_port public_api
    @encoding.setter
    def encoding(self, value: Encoding) -> None:
        if value is None:
            raise ArgumentNullException("value")
        self.__encoding = value

    @property
    def enforce_epub_compliance(self) -> bool:
        return self.__enforce_epub_compliance

    @enforce_epub_compliance.setter
    def enforce_epub_compliance(self, value: bool) -> None:
        self.__enforce_epub_compliance = value

    @property
    def export_fonts_as_base_64(self) -> bool:
        return self.__export_fonts_as_base_64

    @export_fonts_as_base_64.setter
    def export_fonts_as_base_64(self, value: bool) -> None:
        self.__export_fonts_as_base_64 = value

    @property
    def export_headers_footers_mode(self) -> ExportHeadersFootersMode:
        return self.__export_headers_footers_mode

    @export_headers_footers_mode.setter
    def export_headers_footers_mode(self, value: ExportHeadersFootersMode) -> None:
        self.__export_headers_footers_mode = value

    @property
    def export_language_information(self) -> bool:
        return self.__export_language_information

    @export_language_information.setter
    def export_language_information(self, value: bool) -> None:
        self.__export_language_information = value

    @property
    def export_list_labels(self) -> ExportListLabels:
        return self.__export_list_labels

    @export_list_labels.setter
    def export_list_labels(self, value: ExportListLabels) -> None:
        self.__export_list_labels = value

    @property
    def export_page_margins(self) -> bool:
        return self.__export_page_margins

    @export_page_margins.setter
    def export_page_margins(self, value: bool) -> None:
        self.__export_page_margins = value

    @property
    def export_page_setup(self) -> bool:
        return self.__export_page_setup

    @export_page_setup.setter
    def export_page_setup(self, value: bool) -> None:
        self.__export_page_setup = value

    @property
    def export_relative_font_size(self) -> bool:
        return self.__export_relative_font_size

    @export_relative_font_size.setter
    def export_relative_font_size(self, value: bool) -> None:
        self.__export_relative_font_size = value

    @property
    def export_roundtrip_information(self) -> bool:
        return self.__export_roundtrip_information

    @export_roundtrip_information.setter
    def export_roundtrip_information(self, value: bool) -> None:
        self.__export_roundtrip_information = value

    @property
    def export_shapes_as_svg(self) -> bool:
        return self.__save_image_options.ShapesAsSvg

    @export_shapes_as_svg.setter
    def export_shapes_as_svg(self, value: bool) -> None:
        self.__save_image_options.ShapesAsSvg = value

    @property
    def export_toc_page_numbers(self) -> bool:
        return self.__export_toc_page_numbers

    @export_toc_page_numbers.setter
    def export_toc_page_numbers(self, value: bool) -> None:
        self.__export_toc_page_numbers = value

    @property
    def is_convert_office_math_to_shape(self) -> bool:
        return self.__office_math_output_mode == HtmlOfficeMathOutputMode.Image

    @property
    def media_type(self) -> str:
        return self.__media_type

    @media_type.setter
    def media_type(self, value: str) -> None:
        self.__media_type = value

    @property
    def mhtml_email_compatible(self) -> bool:
        return self.__mhtml_email_compatible

    @mhtml_email_compatible.setter
    def mhtml_email_compatible(self, value: bool) -> None:
        self.__mhtml_email_compatible = value

    @property
    def remove_java_script_from_links(self) -> bool:
        return self.__remove_java_script_from_links

    @remove_java_script_from_links.setter
    def remove_java_script_from_links(self, value: bool) -> None:
        self.__remove_java_script_from_links = value

    @property
    def replace_backslash_with_yen_sign(self) -> bool:
        return self.__replace_backslash_with_yen_sign

    @replace_backslash_with_yen_sign.setter
    def replace_backslash_with_yen_sign(self, value: bool) -> None:
        self.__replace_backslash_with_yen_sign = value

    @property
    def resolve_font_names(self) -> bool:
        return self.__resolve_font_names

    @resolve_font_names.setter
    def resolve_font_names(self, value: bool) -> None:
        self.__resolve_font_names = value

    @property
    def save_image_options(self) -> SaveImageOptions:
        self.__save_image_options.UseAntiAliasing = self.use_anti_aliasing
        return self.__save_image_options

    def set_save_format_core(self, saveFormat: SaveFormat) -> None:
        if saveFormat in (
            SaveFormat.Html,
            SaveFormat.Mhtml,
            SaveFormat.Epub,
            SaveFormat.Azw3,
            SaveFormat.Mobi,
        ):
            self.__save_format = saveFormat
        else:
            raise ArgumentException("An invalid SaveFormat for this options type was chosen.")

    export_fonts_as_base64 = export_fonts_as_base_64


from inspect import getattr_static as _static

HtmlSaveOptions.__init__ = _api.keywords(_static(HtmlSaveOptions, '__init__'), False, [[], ['saveFormat']])
HtmlSaveOptions.export_images_as_base64 = _static(HtmlSaveOptions, 'export_images_as_base_64')

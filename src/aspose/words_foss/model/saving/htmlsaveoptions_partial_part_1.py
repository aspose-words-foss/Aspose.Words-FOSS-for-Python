from __future__ import annotations
import copy
from typing import TYPE_CHECKING

from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import cssescape
    from aspose.words_foss.model.saving.cssstylesheettype import CssStyleSheetType
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.saving.documentsplitcriteria import DocumentSplitCriteria
    from aspose.words_foss.model.saving.htmlelementsizeoutputmode import HtmlElementSizeOutputMode
    from aspose.words_foss.model.saving.htmlmetafileformat import HtmlMetafileFormat
    from aspose.words_foss.model.saving.htmlofficemathoutputmode import HtmlOfficeMathOutputMode
    from aspose.words_foss.model.saving.htmlversion import HtmlVersion
    from aspose.words_foss.model.saving.iimagesavingcallback import IImageSavingCallback
    from aspose.words_foss.model.saving.saveoptions import SaveOptions
    from aspose.words_foss.model.saving.webstandard import WebStandard
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    cssescape = _lazy_import(globals(), 'cssescape', 'aspose.foundation.common', 'cssescape')
    CssStyleSheetType = _lazy_import(globals(), 'CssStyleSheetType', 'aspose.words_foss.model.saving.cssstylesheettype', 'CssStyleSheetType')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    DocumentSplitCriteria = _lazy_import(globals(), 'DocumentSplitCriteria', 'aspose.words_foss.model.saving.documentsplitcriteria', 'DocumentSplitCriteria')
    HtmlVersion = _lazy_import(globals(), 'HtmlVersion', 'aspose.words_foss.model.saving.htmlversion', 'HtmlVersion')
    SaveOptions = _lazy_import(globals(), 'SaveOptions', 'aspose.words_foss.model.saving.saveoptions', 'SaveOptions')
    WebStandard = _lazy_import(globals(), 'WebStandard', 'aspose.words_foss.model.saving.webstandard', 'WebStandard')

if TYPE_CHECKING:
    from aspose.words_foss.model.saving.htmlsaveoptions import HtmlSaveOptions
    from aspose.words_foss.model.saving.idocumentpartsavingcallback import IDocumentPartSavingCallback


class HtmlSaveOptions_partial_part_1:
    def clone(self) -> "HtmlSaveOptions":
        return copy.copy(self)

    @staticmethod
    def create_save_fragment_options() -> "HtmlSaveOptions":
        from aspose.words_foss.model.saving.htmlsaveoptions import HtmlSaveOptions

        html_options = HtmlSaveOptions()
        # External resources are disabled by default.
        html_options.export_images_as_base_64 = True
        html_options.css_style_sheet_type = CssStyleSheetType.Inline
        html_options.export_font_resources = False
        html_options.export_roundtrip_information = False
        return html_options

    @property
    def css_class_name_prefix(self) -> str:
        return self._HtmlSaveOptions__css_class_names_prefix

    @css_class_name_prefix.setter
    def css_class_name_prefix(self, value: str) -> None:
        if stringutil.has_chars(value) and not cssescape.is_valid_identifier(value):
            raise ArgumentException("The class name prefix must be a valid CSS identifier.")
        self._HtmlSaveOptions__css_class_names_prefix = value

    @property
    def document_part_saving_callback(self) -> "IDocumentPartSavingCallback":
        return self._HtmlSaveOptions__document_part_saving_callback

    @document_part_saving_callback.setter
    def document_part_saving_callback(self, value: "IDocumentPartSavingCallback") -> None:
        self._HtmlSaveOptions__document_part_saving_callback = value

    @property
    def document_split_heading_level(self) -> int:
        return self._HtmlSaveOptions__document_split_heading_level

    @document_split_heading_level.setter
    def document_split_heading_level(self, value: int) -> None:
        argumentutil.check_range_inclusive(value, 0, 9, "DocumentSplitHeadingLevel")
        self._HtmlSaveOptions__document_split_heading_level = value

    @property
    def export_bookmark_id_instead_of_name(self) -> bool:
        # WORDSNET-26108: MOBI and AZW3 writers expect "name" attributes for bookmarks.
        save_format = self.save_format
        if save_format == SaveFormat.Mobi or save_format == SaveFormat.Azw3:
            return False
        # EPUB is saved with "id" attributes for compatibility with EPUB readers.
        if save_format == SaveFormat.Epub:
            return True
        # In HTML 5, the "name" attribute is deprecated and "id" must be used instead.
        return self.is_html_5

    @property
    def export_cid_urls_for_mhtml_resources(self) -> bool:
        return self._HtmlSaveOptions__export_cid_urls_for_mhtml_resources

    @export_cid_urls_for_mhtml_resources.setter
    def export_cid_urls_for_mhtml_resources(self, value: bool) -> None:
        self._HtmlSaveOptions__export_cid_urls_for_mhtml_resources = value

    @property
    def export_document_properties(self) -> bool:
        return self._HtmlSaveOptions__export_document_properties

    @export_document_properties.setter
    def export_document_properties(self, value: bool) -> None:
        self._HtmlSaveOptions__export_document_properties = value

    @property
    def export_drop_down_form_field_as_text(self) -> bool:
        return self._HtmlSaveOptions__export_drop_down_form_field_as_text

    @export_drop_down_form_field_as_text.setter
    def export_drop_down_form_field_as_text(self, value: bool) -> None:
        self._HtmlSaveOptions__export_drop_down_form_field_as_text = value

    @property
    def export_font_resources(self) -> bool:
        return self._HtmlSaveOptions__export_font_resources

    @export_font_resources.setter
    def export_font_resources(self, value: bool) -> None:
        self._HtmlSaveOptions__export_font_resources = value

    @property
    def export_generic_font_families(self) -> bool:
        return self._HtmlSaveOptions__export_generic_font_families

    @export_generic_font_families.setter
    def export_generic_font_families(self, value: bool) -> None:
        self._HtmlSaveOptions__export_generic_font_families = value

    @property
    def export_images_as_base_64(self) -> bool:
        return self._HtmlSaveOptions__save_image_options.ToBase64

    @export_images_as_base_64.setter
    def export_images_as_base_64(self, value: bool) -> None:
        self._HtmlSaveOptions__save_image_options.ToBase64 = value

    @property
    def export_original_url_for_linked_images(self) -> bool:
        return self._HtmlSaveOptions__export_original_url_for_linked_images

    @export_original_url_for_linked_images.setter
    def export_original_url_for_linked_images(self, value: bool) -> None:
        self._HtmlSaveOptions__export_original_url_for_linked_images = value

    @property
    def export_text_input_form_field_as_text(self) -> bool:
        return self._HtmlSaveOptions__export_text_input_form_field_as_text

    @export_text_input_form_field_as_text.setter
    def export_text_input_form_field_as_text(self, value: bool) -> None:
        self._HtmlSaveOptions__export_text_input_form_field_as_text = value

    @property
    def export_time_stamps(self) -> bool:
        return self._HtmlSaveOptions__export_time_stamps

    @export_time_stamps.setter
    def export_time_stamps(self, value: bool) -> None:
        self._HtmlSaveOptions__export_time_stamps = value

    @property
    def export_xhtml_transitional(self) -> bool:
        return self._HtmlSaveOptions__export_xhtml_transitional

    @export_xhtml_transitional.setter
    def export_xhtml_transitional(self, value: bool) -> None:
        self._HtmlSaveOptions__export_xhtml_transitional = value

    @property
    def font_resources_subsetting_size_threshold(self) -> int:
        return self._HtmlSaveOptions__font_resources_subsetting_size_threshold

    @font_resources_subsetting_size_threshold.setter
    def font_resources_subsetting_size_threshold(self, value: int) -> None:
        if value < 0:
            raise ArgumentOutOfRangeException("value")
        self._HtmlSaveOptions__font_resources_subsetting_size_threshold = value

    @property
    def fonts_folder(self) -> str:
        return self._HtmlSaveOptions__fonts_folder

    @fonts_folder.setter
    def fonts_folder(self, value: str) -> None:
        argumentutil.check_not_null(value, "FontsFolder")
        self._HtmlSaveOptions__fonts_folder = value

    @property
    def fonts_folder_alias(self) -> str:
        return self._HtmlSaveOptions__fonts_folder_alias

    @fonts_folder_alias.setter
    def fonts_folder_alias(self, value: str) -> None:
        argumentutil.check_not_null(value, "FontsFolderAlias")
        self._HtmlSaveOptions__fonts_folder_alias = value

    @property
    def html_version(self) -> HtmlVersion:
        return self._HtmlSaveOptions__html_version

    @html_version.setter
    def html_version(self, value: HtmlVersion) -> None:
        self._HtmlSaveOptions__html_version = value

    @property
    def image_resolution(self) -> int:
        return self._HtmlSaveOptions__save_image_options.Resolution

    @image_resolution.setter
    def image_resolution(self, value: int) -> None:
        argumentutil.check_positive(value, "ImageResolution")
        self._HtmlSaveOptions__save_image_options.Resolution = value

    @property
    def image_saving_callback(self) -> IImageSavingCallback:
        return self._HtmlSaveOptions__save_image_options.ImageSavingCallback

    @image_saving_callback.setter
    def image_saving_callback(self, value: IImageSavingCallback) -> None:
        self._HtmlSaveOptions__save_image_options.ImageSavingCallback = value

    @property
    def images_folder(self) -> str:
        return self._HtmlSaveOptions__images_folder

    @images_folder.setter
    def images_folder(self, value: str) -> None:
        argumentutil.check_not_null(value, "ImagesFolder")
        self._HtmlSaveOptions__images_folder = value

    @property
    def images_folder_alias(self) -> str:
        return self._HtmlSaveOptions__images_folder_alias

    @images_folder_alias.setter
    def images_folder_alias(self, value: str) -> None:
        argumentutil.check_not_null(value, "ImagesFolderAlias")
        self._HtmlSaveOptions__images_folder_alias = value

    @property
    def is_html_5(self) -> bool:
        return self.web_standard == WebStandard.Html5

    @property
    def is_multiple_main_parts_allowed(self) -> bool:
        return (self.save_format == SaveFormat.Html) and (
            self.document_split_criteria != DocumentSplitCriteria.None_
        )

    @property
    def metafile_format(self) -> HtmlMetafileFormat:
        return self._HtmlSaveOptions__save_image_options.MetafileFormat

    @metafile_format.setter
    def metafile_format(self, value: HtmlMetafileFormat) -> None:
        self._HtmlSaveOptions__save_image_options.MetafileFormat = value

    @property
    def navigation_map_level(self) -> int:
        return self._HtmlSaveOptions__navigation_map_level

    @navigation_map_level.setter
    def navigation_map_level(self, value: int) -> None:
        argumentutil.check_range_inclusive(value, 0, 9, "NavigationMapLevel")
        self._HtmlSaveOptions__navigation_map_level = value

    @property
    def office_math_output_mode(self) -> HtmlOfficeMathOutputMode:
        return self._HtmlSaveOptions__office_math_output_mode

    @office_math_output_mode.setter
    def office_math_output_mode(self, value: HtmlOfficeMathOutputMode) -> None:
        self._HtmlSaveOptions__office_math_output_mode = value

    @property
    def resource_folder(self) -> str:
        return self._HtmlSaveOptions__resource_folder

    @resource_folder.setter
    def resource_folder(self, value: str) -> None:
        argumentutil.check_not_null(value, "ResourceFolder")
        self._HtmlSaveOptions__resource_folder = value

    @property
    def resource_folder_alias(self) -> str:
        return self._HtmlSaveOptions__resource_folder_alias

    @resource_folder_alias.setter
    def resource_folder_alias(self, value: str) -> None:
        argumentutil.check_not_null(value, "ResourceFolderAlias")
        self._HtmlSaveOptions__resource_folder_alias = value

    @property
    def save_format(self) -> SaveFormat:
        return self._HtmlSaveOptions__save_format

    @save_format.setter
    def save_format(self, value: SaveFormat) -> None:
        self.set_save_format_core(value)

    @property
    def scale_image_to_shape_size(self) -> bool:
        return self._HtmlSaveOptions__save_image_options.ScaleImageToShapeSize

    @scale_image_to_shape_size.setter
    def scale_image_to_shape_size(self, value: bool) -> None:
        self._HtmlSaveOptions__save_image_options.ScaleImageToShapeSize = value

    def set_test_mode(self) -> None:
        SaveOptions.set_test_mode(self)
        # Don't output any volatile data when testing.
        self.export_time_stamps = False
        # HTML documents with this are validated on load.
        self._HtmlSaveOptions__html_version = HtmlVersion.Xhtml
        self._HtmlSaveOptions__export_xhtml_transitional = True

    @property
    def table_width_output_mode(self) -> HtmlElementSizeOutputMode:
        return self._HtmlSaveOptions__table_width_output_mode

    @table_width_output_mode.setter
    def table_width_output_mode(self, value: HtmlElementSizeOutputMode) -> None:
        self._HtmlSaveOptions__table_width_output_mode = value

    @property
    def web_standard(self) -> WebStandard:
        web_standard = WebStandard.XhtmlTransitionalQuirks
        save_format = self.save_format
        if save_format in (SaveFormat.Html, SaveFormat.Mhtml, SaveFormat.Azw3, SaveFormat.Mobi):
            html_version = self._HtmlSaveOptions__html_version
            if html_version == HtmlVersion.Xhtml:
                web_standard = (
                    WebStandard.XhtmlTransitional
                    if self._HtmlSaveOptions__export_xhtml_transitional
                    else WebStandard.XhtmlTransitionalQuirks
                )
            elif html_version == HtmlVersion.Html5:
                web_standard = WebStandard.Html5
            else:
                pass
        elif save_format == SaveFormat.Epub:
            web_standard = WebStandard.Epub
        else:
            pass
        return web_standard
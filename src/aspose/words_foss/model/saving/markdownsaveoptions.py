from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.saving.markdownexportashtml import MarkdownExportAsHtml
from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.words_foss.model.saving.txtsaveoptionsbase import TxtSaveOptionsBase
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.saving.iimagesavingcallback import IImageSavingCallback
    from aspose.words_foss.model.saving.markdownemptyparagraphexportmode import MarkdownEmptyParagraphExportMode
    from aspose.words_foss.model.saving.markdownlinebreakexportmode import MarkdownLineBreakExportMode
    from aspose.words_foss.model.saving.markdownlinkexportmode import MarkdownLinkExportMode
    from aspose.words_foss.model.saving.markdownlistexportmode import MarkdownListExportMode
    from aspose.words_foss.model.saving.markdownofficemathexportmode import MarkdownOfficeMathExportMode
    from aspose.words_foss.rw.saveimageoptions import SaveImageOptions
    from aspose.words_foss.model.saving.tablecontentalignment import TableContentAlignment
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    MarkdownEmptyParagraphExportMode = _lazy_import(globals(), 'MarkdownEmptyParagraphExportMode', 'aspose.words_foss.model.saving.markdownemptyparagraphexportmode', 'MarkdownEmptyParagraphExportMode')
    MarkdownLineBreakExportMode = _lazy_import(globals(), 'MarkdownLineBreakExportMode', 'aspose.words_foss.model.saving.markdownlinebreakexportmode', 'MarkdownLineBreakExportMode')
    MarkdownLinkExportMode = _lazy_import(globals(), 'MarkdownLinkExportMode', 'aspose.words_foss.model.saving.markdownlinkexportmode', 'MarkdownLinkExportMode')
    MarkdownListExportMode = _lazy_import(globals(), 'MarkdownListExportMode', 'aspose.words_foss.model.saving.markdownlistexportmode', 'MarkdownListExportMode')
    MarkdownOfficeMathExportMode = _lazy_import(globals(), 'MarkdownOfficeMathExportMode', 'aspose.words_foss.model.saving.markdownofficemathexportmode', 'MarkdownOfficeMathExportMode')
    SaveImageOptions = _lazy_import(globals(), 'SaveImageOptions', 'aspose.words_foss.rw.saveimageoptions', 'SaveImageOptions')
    TableContentAlignment = _lazy_import(globals(), 'TableContentAlignment', 'aspose.words_foss.model.saving.tablecontentalignment', 'TableContentAlignment')

if TYPE_CHECKING:
    from aspose.words_foss.model.saving.iresourcesavingcallback import IResourceSavingCallback


class MarkdownSaveOptions(TxtSaveOptionsBase):
    def __init__(self) -> None:
        super().__init__()
        self.__save_image_options = SaveImageOptions()
        self.__images_folder = ""
        self.__images_folder_alias = ""
        self.__table_content_alignment = TableContentAlignment(0)
        self.__resource_saving_callback = None
        self.__list_export_mode = MarkdownListExportMode(0)
        self.__export_underline_formatting = False
        self.__link_export_mode = MarkdownLinkExportMode(0)
        self.__office_math_export_mode = MarkdownOfficeMathExportMode(0)
        self.__export_as_html = MarkdownExportAsHtml(0)
        self.__empty_paragraph_export_mode = MarkdownEmptyParagraphExportMode(0)
        self.__line_break_export_mode = MarkdownLineBreakExportMode(0)
        self.__save_image_options.ScaleImageToShapeSize = True

    @property
    def empty_paragraph_export_mode(self) -> MarkdownEmptyParagraphExportMode:
        return self.__empty_paragraph_export_mode

    @empty_paragraph_export_mode.setter
    def empty_paragraph_export_mode(self, value: MarkdownEmptyParagraphExportMode) -> None:
        self.__empty_paragraph_export_mode = value

    @property
    def export_as_html(self) -> MarkdownExportAsHtml:
        return self.__export_as_html

    @export_as_html.setter
    def export_as_html(self, value: MarkdownExportAsHtml) -> None:
        self.__export_as_html = value

    @property
    def export_images_as_base_64(self) -> bool:
        return self.__save_image_options.ToBase64

    @export_images_as_base_64.setter
    def export_images_as_base_64(self, value: bool) -> None:
        self.__save_image_options.ToBase64 = value

    @property
    def export_underline_formatting(self) -> bool:
        return self.__export_underline_formatting

    @export_underline_formatting.setter
    def export_underline_formatting(self, value: bool) -> None:
        self.__export_underline_formatting = value

    @property
    def image_resolution(self) -> int:
        return self.__save_image_options.Resolution

    @image_resolution.setter
    def image_resolution(self, value: int) -> None:
        argumentutil.check_positive(value, "ImageResolution")
        self.__save_image_options.Resolution = value

    @property
    def image_saving_callback(self) -> IImageSavingCallback:
        return self.__save_image_options.ImageSavingCallback

    @image_saving_callback.setter
    def image_saving_callback(self, value: IImageSavingCallback) -> None:
        self.__save_image_options.ImageSavingCallback = value

    @property
    def images_folder(self) -> str:
        return self.__images_folder

    @images_folder.setter
    def images_folder(self, value: str) -> None:
        argumentutil.check_not_null(value, "ImagesFolder")
        self.__images_folder = value

    @property
    def images_folder_alias(self) -> str:
        return self.__images_folder_alias

    @images_folder_alias.setter
    def images_folder_alias(self, value: str) -> None:
        argumentutil.check_not_null(value, "ImagesFolderAlias")
        self.__images_folder_alias = value

    @property
    def line_break_export_mode(self) -> MarkdownLineBreakExportMode:
        return self.__line_break_export_mode

    @line_break_export_mode.setter
    def line_break_export_mode(self, value: MarkdownLineBreakExportMode) -> None:
        self.__line_break_export_mode = value

    @property
    def link_export_mode(self) -> MarkdownLinkExportMode:
        return self.__link_export_mode

    @link_export_mode.setter
    def link_export_mode(self, value: MarkdownLinkExportMode) -> None:
        self.__link_export_mode = value

    @property
    def list_export_mode(self) -> MarkdownListExportMode:
        return self.__list_export_mode

    @list_export_mode.setter
    def list_export_mode(self, value: MarkdownListExportMode) -> None:
        self.__list_export_mode = value

    @property
    def office_math_export_mode(self) -> MarkdownOfficeMathExportMode:
        return self.__office_math_export_mode

    @office_math_export_mode.setter
    def office_math_export_mode(self, value: MarkdownOfficeMathExportMode) -> None:
        self.__office_math_export_mode = value

    @property
    def resource_saving_callback(self) -> "IResourceSavingCallback":
        return self.__resource_saving_callback

    @resource_saving_callback.setter
    def resource_saving_callback(self, value: "IResourceSavingCallback") -> None:
        self.__resource_saving_callback = value

    @property
    def save_format(self) -> SaveFormat:
        return SaveFormat.Markdown

    @save_format.setter
    def save_format(self, value: SaveFormat) -> None:
        if value != SaveFormat.Markdown:
            raise ArgumentException("An invalid SaveFormat for this options type was chosen.")

    @property
    def save_image_options(self) -> SaveImageOptions:
        self.__save_image_options.UseAntiAliasing = self.use_anti_aliasing
        return self.__save_image_options

    @property
    def table_content_alignment(self) -> TableContentAlignment:
        return self.__table_content_alignment

    @table_content_alignment.setter
    def table_content_alignment(self, value: TableContentAlignment) -> None:
        self.__table_content_alignment = value

    export_images_as_base64 = export_images_as_base_64

from __future__ import annotations

import datetime
from abc import ABC, abstractmethod
from typing import overload

from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import fileformatcore
    from aspose.words_foss.model.saving.dml3deffectsrenderingmode import Dml3DEffectsRenderingMode
    from aspose.words_foss.model.saving.dmleffectsrenderingmode import DmlEffectsRenderingMode
    from aspose.words_foss.model.saving.dmlrenderingmode import DmlRenderingMode
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import NotSupportedException
    from aspose.words_foss.model.progress.idocumentsavingcallback import IDocumentSavingCallback
    from aspose.words_foss.model.saving.imlrenderingmode import ImlRenderingMode
    from aspose.words_foss.model.document import fileformatutil
else:
    fileformatcore = _lazy_import(globals(), 'fileformatcore', 'aspose.foundation.common', 'fileformatcore')
    Dml3DEffectsRenderingMode = _lazy_import(globals(), 'Dml3DEffectsRenderingMode', 'aspose.words_foss.model.saving.dml3deffectsrenderingmode', 'Dml3DEffectsRenderingMode')
    DmlEffectsRenderingMode = _lazy_import(globals(), 'DmlEffectsRenderingMode', 'aspose.words_foss.model.saving.dmleffectsrenderingmode', 'DmlEffectsRenderingMode')
    DmlRenderingMode = _lazy_import(globals(), 'DmlRenderingMode', 'aspose.words_foss.model.saving.dmlrenderingmode', 'DmlRenderingMode')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    ImlRenderingMode = _lazy_import(globals(), 'ImlRenderingMode', 'aspose.words_foss.model.saving.imlrenderingmode', 'ImlRenderingMode')
    fileformatutil = _lazy_import(globals(), 'fileformatutil', 'aspose.words_foss.model.document', 'fileformatutil')


class SaveOptions(ABC):
    def __init__(self) -> None:
        self.__dml_rendering_mode: DmlRenderingMode = DmlRenderingMode.DrawingML
        self.__dml_effects_rendering_mode: DmlEffectsRenderingMode = DmlEffectsRenderingMode.Simplified
        self.__iml_rendering_mode: ImlRenderingMode = ImlRenderingMode.InkML
        self.__default_template: str = ""
        self.__dml_3_d_effects_rendering_mode: Dml3DEffectsRenderingMode = Dml3DEffectsRenderingMode.Basic
        self.__custom_time_zone_info: datetime.tzinfo = datetime.datetime.now().astimezone().tzinfo
        self.__allow_embedding_post_script_fonts: bool = False
        self.__export_generator_name: bool = True
        self.__is_test_mode: bool = False
        self.__memory_optimization: bool = False
        self.__pretty_format: bool = False
        self.__progress_callback: IDocumentSavingCallback | None = None
        self.__set_built_in_theme_if_null: bool = True
        self.__temp_folder: str | None = None
        self.__update_ambiguous_text_font: bool = False
        self.__update_created_time_property: bool = False
        self.__update_fields: bool = True
        self.__update_last_printed_property: bool = False
        self.__update_last_saved_time_property: bool = False
        self.__update_ole_control_images: bool = False
        self.__update_xml_mapping: bool = True
        self.__use_anti_aliasing: bool = False
        self.__use_high_quality_rendering: bool = False
        self.__write_rsid_table: bool = True
        self.__write_w_14_doc_id: bool = True

    @property
    def allow_embedding_post_script_fonts(self) -> bool:
        return self.__allow_embedding_post_script_fonts

    @allow_embedding_post_script_fonts.setter
    def allow_embedding_post_script_fonts(self, value: bool) -> None:
        self.__allow_embedding_post_script_fonts = value

    @overload
    @staticmethod
    def create_save_options(saveFormat: SaveFormat, /) -> SaveOptions: ...
    @overload
    @staticmethod
    def create_save_options(fileName: str, /) -> SaveOptions: ...
    @staticmethod
    def create_save_options(saveFormat: SaveFormat | str, /) -> SaveOptions:
        if isinstance(saveFormat, str):
            # Internal methods are used instead of FileFormatUtil.ExtensionToSaveFormat
            # to get SaveFormat.Unknown instead of an exception.
            file_name = saveFormat
            extension = ""
            for i in range(len(file_name) - 1, -1, -1):
                ch = file_name[i]
                if ch == ".":
                    if i != len(file_name) - 1:
                        extension = file_name[i:]
                    break
                if ch == "/":
                    break
            return SaveOptions.create_save_options(
                fileformatutil.to_save_format(fileformatcore.from_ext(extension)))

        if saveFormat in (SaveFormat.Doc, SaveFormat.Dot):
            raise NotSupportedException(f"FOSS: saving to the {saveFormat.name.upper()} file format is not supported in the Aspose.Words FOSS version.")
        if saveFormat in (SaveFormat.Docx, SaveFormat.Docm, SaveFormat.Dotx, SaveFormat.Dotm,
                          SaveFormat.FlatOpc, SaveFormat.FlatOpcMacroEnabled,
                          SaveFormat.FlatOpcTemplate, SaveFormat.FlatOpcTemplateMacroEnabled):
            from aspose.words_foss.model.saving.ooxmlsaveoptions import OoxmlSaveOptions
            return OoxmlSaveOptions(saveFormat)
        if saveFormat == SaveFormat.Rtf:
            raise NotSupportedException(f"FOSS: saving to the {saveFormat.name.upper()} file format is not supported in the Aspose.Words FOSS version.")
        if saveFormat == SaveFormat.WordML:
            from aspose.words_foss.model.saving.wordml2003saveoptions import WordML2003SaveOptions
            return WordML2003SaveOptions()
        if saveFormat in (SaveFormat.Pdf, SaveFormat.Ps, SaveFormat.Pcl, SaveFormat.Xps,
                          SaveFormat.OpenXps, SaveFormat.XamlFixed, SaveFormat.Svg,
                          SaveFormat.HtmlFixed):
            raise NotSupportedException(f"FOSS: saving to the {saveFormat.name.upper()} file format is not supported in the Aspose.Words FOSS version.")
        if saveFormat in (SaveFormat.Html, SaveFormat.Mhtml, SaveFormat.Epub,
                          SaveFormat.Azw3, SaveFormat.Mobi):
            from aspose.words_foss.model.saving.htmlsaveoptions import HtmlSaveOptions
            return HtmlSaveOptions(saveFormat)
        if saveFormat in (SaveFormat.Odt, SaveFormat.Ott):
            raise NotSupportedException(f"FOSS: saving to the {saveFormat.name.upper()} file format is not supported in the Aspose.Words FOSS version.")
        if saveFormat == SaveFormat.Text:
            from aspose.words_foss.model.saving.txtsaveoptions import TxtSaveOptions
            return TxtSaveOptions()
        if saveFormat in (SaveFormat.XamlFlow, SaveFormat.XamlFlowPack):
            raise NotSupportedException(f"FOSS: saving to the {saveFormat.name.upper()} file format is not supported in the Aspose.Words FOSS version.")
        if saveFormat == SaveFormat.Markdown:
            from aspose.words_foss.model.saving.markdownsaveoptions import MarkdownSaveOptions
            return MarkdownSaveOptions()
        if saveFormat in (SaveFormat.Emf, SaveFormat.Tiff, SaveFormat.Png, SaveFormat.Bmp,
                          SaveFormat.Jpeg, SaveFormat.Gif, SaveFormat.Eps, SaveFormat.WebP,
                          SaveFormat.Xlsx, SaveFormat.Docling):
            raise NotSupportedException(f"FOSS: saving to the {saveFormat.name.upper()} file format is not supported in the Aspose.Words FOSS version.")
        raise ArgumentException("Invalid save format requested.")

    @property
    def custom_time_zone_info(self) -> datetime.tzinfo:
        return self.__custom_time_zone_info

    @custom_time_zone_info.setter
    def custom_time_zone_info(self, value: datetime.tzinfo) -> None:
        self.__custom_time_zone_info = value

    @property
    def default_template(self) -> str:
        return self.__default_template

    @default_template.setter
    def default_template(self, value: str) -> None:
        self.__default_template = value

    @property
    def dml_3_d_effects_rendering_mode(self) -> Dml3DEffectsRenderingMode:
        return self.__dml_3_d_effects_rendering_mode

    @dml_3_d_effects_rendering_mode.setter
    def dml_3_d_effects_rendering_mode(self, value: Dml3DEffectsRenderingMode) -> None:
        self.__dml_3_d_effects_rendering_mode = value

    @property
    def dml_effects_rendering_mode(self) -> DmlEffectsRenderingMode:
        return self.__dml_effects_rendering_mode

    @dml_effects_rendering_mode.setter
    def dml_effects_rendering_mode(self, value: DmlEffectsRenderingMode) -> None:
        self.__dml_effects_rendering_mode = value

    @property
    def dml_rendering_mode(self) -> DmlRenderingMode:
        return self.__dml_rendering_mode

    @dml_rendering_mode.setter
    def dml_rendering_mode(self, value: DmlRenderingMode) -> None:
        self.__dml_rendering_mode = value

    @property
    def export_generator_name(self) -> bool:
        return self.__export_generator_name

    @export_generator_name.setter
    def export_generator_name(self, value: bool) -> None:
        self.__export_generator_name = value

    @property
    def iml_rendering_mode(self) -> ImlRenderingMode:
        return self.__iml_rendering_mode

    @iml_rendering_mode.setter
    def iml_rendering_mode(self, value: ImlRenderingMode) -> None:
        self.__iml_rendering_mode = value

    @property
    def is_flow_format(self) -> bool:
        return True

    @property
    def is_multiple_main_parts_allowed(self) -> bool:
        return False

    @property
    def is_test_mode(self) -> bool:
        return self.__is_test_mode

    @is_test_mode.setter
    def is_test_mode(self, value: bool) -> None:
        self.__is_test_mode = value

    @property
    def memory_optimization(self) -> bool:
        return self.__memory_optimization

    @memory_optimization.setter
    def memory_optimization(self, value: bool) -> None:
        self.__memory_optimization = value

    @property
    def pretty_format(self) -> bool:
        return self.__pretty_format

    @pretty_format.setter
    def pretty_format(self, value: bool) -> None:
        self.__pretty_format = value

    @property
    def progress_callback(self) -> IDocumentSavingCallback:
        return self.__progress_callback

    @progress_callback.setter
    def progress_callback(self, value: IDocumentSavingCallback) -> None:
        self.__progress_callback = value

    @property
    @abstractmethod
    def save_format(self) -> SaveFormat:
        raise NotImplementedError

    @save_format.setter
    @abstractmethod
    def save_format(self, value: SaveFormat) -> None:
        raise NotImplementedError

    @property
    def set_built_in_theme_if_null(self) -> bool:
        return self.__set_built_in_theme_if_null

    @set_built_in_theme_if_null.setter
    def set_built_in_theme_if_null(self, value: bool) -> None:
        self.__set_built_in_theme_if_null = value

    def set_test_mode(self) -> None:
        self.is_test_mode = True
        # Pretty format makes it easier to visually compare differences with gold.
        self.pretty_format = True
        # Do not write generator name, otherwise all golds will have to change with every release.
        self.export_generator_name = False
        # Do not write rsid table in test mode to avoid accept too many golds.
        self.write_rsid_table = False
        # Do not update lastprinted property in test mode to avoid accept too many golds.
        self.update_last_printed_property = False
        # Do not use builtin theme in test mode to avoid accept too many golds (1K+).
        self.set_built_in_theme_if_null = False
        # Do not write w14:docId in test mode to avoid accept too many golds.
        self.write_w_14_doc_id = False

    @property
    def temp_folder(self) -> str:
        return self.__temp_folder

    @temp_folder.setter
    def temp_folder(self, value: str) -> None:
        self.__temp_folder = value

    @property
    def update_ambiguous_text_font(self) -> bool:
        return self.__update_ambiguous_text_font

    @update_ambiguous_text_font.setter
    def update_ambiguous_text_font(self, value: bool) -> None:
        self.__update_ambiguous_text_font = value

    @property
    def update_created_time_property(self) -> bool:
        return self.__update_created_time_property

    @update_created_time_property.setter
    def update_created_time_property(self, value: bool) -> None:
        self.__update_created_time_property = value

    @property
    def update_fields(self) -> bool:
        return self.__update_fields

    @update_fields.setter
    def update_fields(self, value: bool) -> None:
        self.__update_fields = value

    @property
    def update_last_printed_property(self) -> bool:
        return self.__update_last_printed_property

    @update_last_printed_property.setter
    def update_last_printed_property(self, value: bool) -> None:
        self.__update_last_printed_property = value

    @property
    def update_last_saved_time_property(self) -> bool:
        return self.__update_last_saved_time_property

    @update_last_saved_time_property.setter
    def update_last_saved_time_property(self, value: bool) -> None:
        self.__update_last_saved_time_property = value

    @property
    def update_ole_control_images(self) -> bool:
        return self.__update_ole_control_images

    @update_ole_control_images.setter
    def update_ole_control_images(self, value: bool) -> None:
        self.__update_ole_control_images = value

    @property
    def update_xml_mapping(self) -> bool:
        return self.__update_xml_mapping

    @update_xml_mapping.setter
    def update_xml_mapping(self, value: bool) -> None:
        self.__update_xml_mapping = value

    @property
    def use_anti_aliasing(self) -> bool:
        return self.__use_anti_aliasing

    @use_anti_aliasing.setter
    def use_anti_aliasing(self, value: bool) -> None:
        self.__use_anti_aliasing = value

    @property
    def use_high_quality_rendering(self) -> bool:
        return self.__use_high_quality_rendering

    @use_high_quality_rendering.setter
    def use_high_quality_rendering(self, value: bool) -> None:
        self.__use_high_quality_rendering = value

    @property
    def write_rsid_table(self) -> bool:
        return self.__write_rsid_table

    @write_rsid_table.setter
    def write_rsid_table(self, value: bool) -> None:
        self.__write_rsid_table = value

    @property
    def write_w_14_doc_id(self) -> bool:
        return self.__write_w_14_doc_id

    @write_w_14_doc_id.setter
    def write_w_14_doc_id(self, value: bool) -> None:
        self.__write_w_14_doc_id = value

    dml_3d_effects_rendering_mode = dml_3_d_effects_rendering_mode


from inspect import getattr_static as _static

SaveOptions.create_save_options = _api.keywords(_static(SaveOptions, 'create_save_options'), True, [['saveFormat'], ['fileName']])

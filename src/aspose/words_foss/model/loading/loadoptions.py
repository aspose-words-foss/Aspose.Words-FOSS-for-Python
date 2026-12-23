from __future__ import annotations

from typing import overload

from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
    from aspose.words_foss.model.loading.documentrecoverymode import DocumentRecoveryMode
    from aspose.words_foss.model.fonts.fontsettings import FontSettings
    from aspose.words_foss.model.progress.idocumentloadingcallback import IDocumentLoadingCallback
    from aspose.words_foss.model.loading.iresourceloadingcallback import IResourceLoadingCallback
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.loading.languagepreferences import LanguagePreferences
    from aspose.words_foss.model.loading.loadmode import LoadMode
    from aspose.words_foss.model.settings.mswordversion import MsWordVersion
else:
    DocumentRecoveryMode = _lazy_import(globals(), 'DocumentRecoveryMode', 'aspose.words_foss.model.loading.documentrecoverymode', 'DocumentRecoveryMode')
    LanguagePreferences = _lazy_import(globals(), 'LanguagePreferences', 'aspose.words_foss.model.loading.languagepreferences', 'LanguagePreferences')
    LoadMode = _lazy_import(globals(), 'LoadMode', 'aspose.words_foss.model.loading.loadmode', 'LoadMode')
    MsWordVersion = _lazy_import(globals(), 'MsWordVersion', 'aspose.words_foss.model.settings.mswordversion', 'MsWordVersion')


class LoadOptions:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, password: str, /) -> None: ...
    @overload
    def __init__(self, loadFormat: LoadFormat, password: str, baseUri: str, /) -> None: ...
    @overload
    def __init__(self, loadOptions: LoadOptions, /) -> None: ...
    def __init__(self, password: str | LoadFormat | LoadOptions = ..., password_2: str = ..., baseUri: str = ..., /) -> None:
        self.__progress_callback: IDocumentLoadingCallback = None
        self.__load_format: LoadFormat = LoadFormat.Auto
        self.__password: str = None
        self.__base_uri: str = None
        self.__encoding: Encoding = None
        self.__resource_loading_callback: IResourceLoadingCallback = None
        self.__warning_callback: IWarningCallback = None
        self.__preserve_include_picture_field: bool = False
        self.__allow_trailing_whitespace_for_list_items: bool = True
        self.__font_settings: FontSettings = None
        self.__load_mode: LoadMode = LoadMode.Normal
        self.__update_dirty_fields: bool = False
        self.__read_doc_theme: bool = False
        self.__temp_folder: str = None
        self.__convert_shape_to_office_math: bool = False
        self.__ms_word_version: MsWordVersion = MsWordVersion.Word2019
        self.__language_preferences: LanguagePreferences = LanguagePreferences()
        self.__recovery_mode: DocumentRecoveryMode = DocumentRecoveryMode.TryRecover
        self.__convert_metafiles_to_png: bool = False
        self.__update_xml_mapping: bool = True
        self.__ignore_ole_data: bool = False
        self.__is_loading_blank_document: bool = False
        self.__use_system_lcid: bool = False
        self.__update_character_units: bool = True
        if isinstance(password, LoadOptions):
            other = password
            self.__load_format = other.__load_format
            self.__password = other.__password
            self.__base_uri = other.__base_uri
            self.__encoding = other.__encoding
            self.__resource_loading_callback = other.__resource_loading_callback
            self.__warning_callback = other.__warning_callback
            self.__preserve_include_picture_field = other.__preserve_include_picture_field
            self.__allow_trailing_whitespace_for_list_items = other.__allow_trailing_whitespace_for_list_items
            self.__font_settings = other.__font_settings
            self.__load_mode = other.__load_mode
            self.__update_dirty_fields = other.__update_dirty_fields
            self.__convert_shape_to_office_math = other.__convert_shape_to_office_math
            self.__ms_word_version = other.__ms_word_version
            self.__convert_metafiles_to_png = other.__convert_metafiles_to_png
            self.progress_callback = other.progress_callback
            self.is_loading_blank_document = other.is_loading_blank_document
            self.__language_preferences = other.language_preferences
        elif isinstance(password, LoadFormat):
            self.__load_format = password
            self.__password = password_2
            self.__base_uri = baseUri
        elif password is not ...:
            self.__password = password

    @property
    def base_uri(self) -> str:
        return self.__base_uri

    @base_uri.setter
    def base_uri(self, value: str) -> None:
        self.__base_uri = value

    def clone(self) -> LoadOptions:
        return LoadOptions(self)

    @property
    def convert_metafiles_to_png(self) -> bool:
        return self.__convert_metafiles_to_png

    @convert_metafiles_to_png.setter
    def convert_metafiles_to_png(self, value: bool) -> None:
        self.__convert_metafiles_to_png = value

    @property
    def convert_shape_to_office_math(self) -> bool:
        return self.__convert_shape_to_office_math

    @convert_shape_to_office_math.setter
    def convert_shape_to_office_math(self, value: bool) -> None:
        self.__convert_shape_to_office_math = value

    @property
    def encoding(self) -> Encoding:
        return self.__encoding

    @_api.convert('web_name', 'dotnet.encoding:Encoding.get_encoding')  # integrate_port public_api
    @encoding.setter
    def encoding(self, value: Encoding) -> None:
        self.__encoding = value

    def equals(self, obj: object) -> bool:
        if obj is None:
            return False
        if obj is self:
            return True
        if type(obj) is LoadOptions:
            other = obj
            return (
                (self.__load_format == other.__load_format)
                and (self.__password == other.__password)
                and (self.__base_uri == other.__base_uri)
                and (self.__encoding is other.__encoding)
                and (self.__resource_loading_callback is other.__resource_loading_callback)
                and (self.__warning_callback is other.__warning_callback)
                and (self.__preserve_include_picture_field == other.__preserve_include_picture_field)
                and (self.__allow_trailing_whitespace_for_list_items == other.__allow_trailing_whitespace_for_list_items)
                and (self.__font_settings == other.__font_settings)
                and (self.__load_mode == other.__load_mode)
                and (self.__update_dirty_fields == other.__update_dirty_fields)
                and (self.__convert_shape_to_office_math == other.__convert_shape_to_office_math)
                and (self.__ms_word_version == other.__ms_word_version)
                and (self.__convert_metafiles_to_png == other.__convert_metafiles_to_png)
                and (self.progress_callback is other.progress_callback)
                and (self.is_loading_blank_document == other.is_loading_blank_document)
            )
        from aspose.words_foss.model.document.document import Document
        if type(obj) is Document:
            doc = obj
            return (
                (self.__resource_loading_callback is doc.resource_loading_callback)
                and (self.__warning_callback is doc.warning_callback)
            )
        return False

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return object.__hash__(self)

    @property
    def font_settings(self) -> FontSettings:
        return self.__font_settings

    @font_settings.setter
    def font_settings(self, value: FontSettings) -> None:
        self.__font_settings = value

    @property
    def ignore_ole_data(self) -> bool:
        return self.__ignore_ole_data

    @ignore_ole_data.setter
    def ignore_ole_data(self, value: bool) -> None:
        self.__ignore_ole_data = value

    @property
    def is_loading_blank_document(self) -> bool:
        return self.__is_loading_blank_document

    @is_loading_blank_document.setter
    def is_loading_blank_document(self, value: bool) -> None:
        self.__is_loading_blank_document = value

    @property
    def language_preferences(self) -> LanguagePreferences:
        return self.__language_preferences

    @property
    def load_format(self) -> LoadFormat:
        return self.__load_format

    @load_format.setter
    def load_format(self, value: LoadFormat) -> None:
        self.__load_format = value

    @property
    def load_mode(self) -> LoadMode:
        return self.__load_mode

    @load_mode.setter
    def load_mode(self, value: LoadMode) -> None:
        self.__load_mode = value

    @property
    def msw_version(self) -> MsWordVersion:
        return self.__ms_word_version

    @msw_version.setter
    def msw_version(self, value: MsWordVersion) -> None:
        self.__ms_word_version = value

    @property
    def password(self) -> str:
        return self.__password

    @password.setter
    def password(self, value: str) -> None:
        self.__password = value

    @property
    def preserve_include_picture_field(self) -> bool:
        return self.__preserve_include_picture_field

    @preserve_include_picture_field.setter
    def preserve_include_picture_field(self, value: bool) -> None:
        self.__preserve_include_picture_field = value

    @property
    def progress_callback(self) -> IDocumentLoadingCallback:
        return self.__progress_callback

    @progress_callback.setter
    def progress_callback(self, value: IDocumentLoadingCallback) -> None:
        self.__progress_callback = value

    @property
    def read_doc_theme(self) -> bool:
        return self.__read_doc_theme

    @read_doc_theme.setter
    def read_doc_theme(self, value: bool) -> None:
        self.__read_doc_theme = value

    @property
    def recovery_mode(self) -> DocumentRecoveryMode:
        return self.__recovery_mode

    @recovery_mode.setter
    def recovery_mode(self, value: DocumentRecoveryMode) -> None:
        self.__recovery_mode = value

    @property
    def resource_loading_callback(self) -> IResourceLoadingCallback:
        return self.__resource_loading_callback

    @resource_loading_callback.setter
    def resource_loading_callback(self, value: IResourceLoadingCallback) -> None:
        self.__resource_loading_callback = value

    @property
    def skip_formatting(self) -> bool:
        return self.__load_mode >= LoadMode.SkipFormatting

    @property
    def temp_folder(self) -> str:
        return self.__temp_folder

    @temp_folder.setter
    def temp_folder(self, value: str) -> None:
        self.__temp_folder = value

    @property
    def update_character_units(self) -> bool:
        return self.__update_character_units

    @update_character_units.setter
    def update_character_units(self, value: bool) -> None:
        self.__update_character_units = value

    @property
    def update_dirty_fields(self) -> bool:
        return self.__update_dirty_fields

    @update_dirty_fields.setter
    def update_dirty_fields(self, value: bool) -> None:
        self.__update_dirty_fields = value

    @property
    def update_xml_mapping(self) -> bool:
        return self.__update_xml_mapping

    @update_xml_mapping.setter
    def update_xml_mapping(self, value: bool) -> None:
        self.__update_xml_mapping = value

    @property
    def use_system_lcid(self) -> bool:
        return self.__use_system_lcid

    @use_system_lcid.setter
    def use_system_lcid(self, value: bool) -> None:
        self.__use_system_lcid = value

    @property
    def warning_callback(self) -> IWarningCallback:
        return self.__warning_callback

    @warning_callback.setter
    def warning_callback(self, value: IWarningCallback) -> None:
        self.__warning_callback = value


from inspect import getattr_static as _static

LoadOptions.__init__ = _api.keywords(_static(LoadOptions, '__init__'), False, [[], ['password'], ['loadFormat', 'password', 'baseUri'], ['loadOptions']])

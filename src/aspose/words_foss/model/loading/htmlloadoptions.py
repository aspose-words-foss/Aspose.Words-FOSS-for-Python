from __future__ import annotations

from aspose.words_foss.model.document.loadformat import LoadFormat
from aspose.words_foss.model.loading.loadoptions import LoadOptions
from typing import overload
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.loading import blockimportmode
    from aspose.words_foss.model.loading.blockimportmode import BlockImportMode
    from aspose.words_foss.model.loading.htmlcontroltype import HtmlControlType
    from aspose.words_foss.model.loading.htmlreadersettings import HtmlReaderSettings
else:
    blockimportmode = _lazy_import(globals(), 'blockimportmode', 'aspose.words_foss.model.loading', 'blockimportmode')
    BlockImportMode = _lazy_import(globals(), 'BlockImportMode', 'aspose.words_foss.model.loading.blockimportmode', 'BlockImportMode')
    HtmlControlType = _lazy_import(globals(), 'HtmlControlType', 'aspose.words_foss.model.loading.htmlcontroltype', 'HtmlControlType')
    HtmlReaderSettings = _lazy_import(globals(), 'HtmlReaderSettings', 'aspose.words_foss.model.loading.htmlreadersettings', 'HtmlReaderSettings')


class HtmlLoadOptions(LoadOptions):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, password: str, /) -> None: ...
    @overload
    def __init__(self, loadFormat: LoadFormat, password: str, baseUri: str, /) -> None: ...
    @overload
    def __init__(self, htmlLoadOptions: HtmlLoadOptions, /) -> None: ...
    @overload
    def __init__(self, loadOptions: LoadOptions, /) -> None: ...
    def __init__(self, password: str | LoadFormat | HtmlLoadOptions | LoadOptions = ..., password_2: str = ..., baseUri: str = ..., /) -> None:
        if password is ...:
            super().__init__()
        elif isinstance(password, LoadFormat):
            super().__init__(password, password_2, baseUri)
        else:
            super().__init__(password)
        self.__support_vml = False
        self.__web_request_timeout = 100000
        self.__apply_formatting_as_ms_word = False
        self.__preferred_control_type = HtmlControlType(0)
        self.__ignore_noscript_elements = False
        self.__convert_svg_to_emf = False
        self.__block_import_mode = BlockImportMode(0)
        self.__support_font_face_rules = False
        if isinstance(password, HtmlLoadOptions):
            self.__apply_formatting_as_ms_word = password.__apply_formatting_as_ms_word
            self.__convert_svg_to_emf = password.__convert_svg_to_emf
            self.__ignore_noscript_elements = password.__ignore_noscript_elements
            self.__preferred_control_type = password.__preferred_control_type
            self.__support_vml = password.__support_vml
            self.__web_request_timeout = password.__web_request_timeout
            self.block_import_mode = password.block_import_mode
            self.support_font_face_rules = password.support_font_face_rules

    @property
    def support_vml(self) -> bool:
        return self.__support_vml

    @support_vml.setter
    def support_vml(self, value: bool) -> None:
        self.__support_vml = value

    @property
    def web_request_timeout(self) -> int:
        return self.__web_request_timeout

    @web_request_timeout.setter
    def web_request_timeout(self, value: int) -> None:
        self.__web_request_timeout = value

    @property
    def apply_formatting_as_ms_word(self) -> bool:
        return self.__apply_formatting_as_ms_word

    @apply_formatting_as_ms_word.setter
    def apply_formatting_as_ms_word(self, value: bool) -> None:
        self.__apply_formatting_as_ms_word = value

    @property
    def block_import_mode(self) -> BlockImportMode:
        return self.__block_import_mode

    @block_import_mode.setter
    def block_import_mode(self, value: BlockImportMode) -> None:
        self.__block_import_mode = value

    def clone(self) -> LoadOptions:
        return HtmlLoadOptions(self)

    @property
    def convert_svg_to_emf(self) -> bool:
        return self.__convert_svg_to_emf

    @convert_svg_to_emf.setter
    def convert_svg_to_emf(self, value: bool) -> None:
        self.__convert_svg_to_emf = value

    def get_html_reader_settings(self) -> HtmlReaderSettings:
        settings = HtmlReaderSettings()
        settings.ApplyFormattingAsMsWord = self.apply_formatting_as_ms_word
        settings.ConvertSvgToEmf = self.convert_svg_to_emf
        settings.IgnoreNoscriptElements = self.ignore_noscript_elements
        settings.MswVersion = self.msw_version
        settings.PreferredControlType = self.preferred_control_type
        settings.SupportVml = self.support_vml
        settings.UseHtmlBlocks = (self.block_import_mode == blockimportmode.BlockImportMode.Preserve) or self.apply_formatting_as_ms_word
        settings.SupportFontFaceRules = self.support_font_face_rules
        return settings

    @property
    def ignore_noscript_elements(self) -> bool:
        return self.__ignore_noscript_elements

    @ignore_noscript_elements.setter
    def ignore_noscript_elements(self, value: bool) -> None:
        self.__ignore_noscript_elements = value

    @property
    def preferred_control_type(self) -> HtmlControlType:
        return self.__preferred_control_type

    @preferred_control_type.setter
    def preferred_control_type(self, value: HtmlControlType) -> None:
        self.__preferred_control_type = value

    @property
    def support_font_face_rules(self) -> bool:
        return self.__support_font_face_rules

    @support_font_face_rules.setter
    def support_font_face_rules(self, value: bool) -> None:
        self.__support_font_face_rules = value


from inspect import getattr_static as _static

HtmlLoadOptions.__init__ = _api.keywords(_static(HtmlLoadOptions, '__init__'), False, [[], ['password'], ['loadFormat', 'password', 'baseUri'], ['htmlLoadOptions'], ['loadOptions']])

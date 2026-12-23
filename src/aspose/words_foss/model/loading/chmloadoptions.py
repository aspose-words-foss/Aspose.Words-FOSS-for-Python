from __future__ import annotations

from typing import overload

from aspose.words_foss.model.loading.loadoptions import LoadOptions
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.loading.htmlreadersettings import HtmlReaderSettings
else:
    HtmlReaderSettings = _lazy_import(globals(), 'HtmlReaderSettings', 'aspose.words_foss.model.loading.htmlreadersettings', 'HtmlReaderSettings')


class ChmLoadOptions(LoadOptions):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, loadOptions: LoadOptions, /) -> None: ...
    @overload
    def __init__(self, chmLoadOptions: ChmLoadOptions, /) -> None: ...
    def __init__(self, loadOptions: LoadOptions | ChmLoadOptions = ..., /) -> None:
        if loadOptions is ...:
            # Empty constructor.
            super().__init__()
            self.__original_file_name = None
        elif isinstance(loadOptions, ChmLoadOptions):
            super().__init__(loadOptions)
            self.__original_file_name = loadOptions.original_file_name
        else:
            # Empty constructor.
            super().__init__(loadOptions)
            self.__original_file_name = None

    def clone(self) -> LoadOptions:
        return ChmLoadOptions(self)

    def get_html_reader_settings(self) -> HtmlReaderSettings:
        settings = HtmlReaderSettings()
        settings.OriginalChmFileName = self.original_file_name

        # We keep unreferenced bookmarks created for HTML elements with "id" attributes, because these elements
        # may be referenced from other HTML files in this CHM document that will be loaded later.
        settings.KeepUnreferencedIdBookmarks = True

        return settings

    @property
    def original_file_name(self) -> str:
        return self.__original_file_name

    @original_file_name.setter
    def original_file_name(self, value: str) -> None:
        self.__original_file_name = value


from inspect import getattr_static as _static

ChmLoadOptions.__init__ = _api.keywords(_static(ChmLoadOptions, '__init__'), False, [[], ['loadOptions'], ['chmLoadOptions']])

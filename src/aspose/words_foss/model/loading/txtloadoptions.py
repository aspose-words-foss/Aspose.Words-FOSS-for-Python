from __future__ import annotations
from typing import overload

from dotnet.drawing import Color
from aspose.words_foss.model.loading.loadoptions import LoadOptions
from aspose.words_foss.model.text.underline import Underline
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.loading.documentdirection import DocumentDirection
    from aspose.words_foss.model.loading.txtleadingspacesoptions import TxtLeadingSpacesOptions
    from aspose.words_foss.model.loading.txttrailingspacesoptions import TxtTrailingSpacesOptions
else:
    DocumentDirection = _lazy_import(globals(), 'DocumentDirection', 'aspose.words_foss.model.loading.documentdirection', 'DocumentDirection')
    TxtLeadingSpacesOptions = _lazy_import(globals(), 'TxtLeadingSpacesOptions', 'aspose.words_foss.model.loading.txtleadingspacesoptions', 'TxtLeadingSpacesOptions')
    TxtTrailingSpacesOptions = _lazy_import(globals(), 'TxtTrailingSpacesOptions', 'aspose.words_foss.model.loading.txttrailingspacesoptions', 'TxtTrailingSpacesOptions')


class TxtLoadOptions(LoadOptions):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, loadOptions: LoadOptions, /) -> None: ...
    def __init__(self, loadOptions: LoadOptions = ..., /) -> None:
        if loadOptions is ...:
            super().__init__()
        else:
            super().__init__(loadOptions)
        self.__detect_numbering_with_whitespaces: bool = True
        self.__leading_spaces_options: TxtLeadingSpacesOptions = TxtLeadingSpacesOptions.ConvertToIndent
        self.__trailing_spaces_options: TxtTrailingSpacesOptions = TxtTrailingSpacesOptions.Trim
        self.__document_direction: DocumentDirection = DocumentDirection.LeftToRight
        self.__auto_numbering_detection: bool = True
        # Color.Blue is the named colour ARGB (255, 0, 0, 255)
        self.__hyperlinks_color: Color = Color.from_argb(255, 0, 0, 255)
        self.__hyperlinks_underline: Underline = Underline.Single
        self.__detect_hyperlinks: bool = False

    @property
    def auto_numbering_detection(self) -> bool:
        return self.__auto_numbering_detection

    @auto_numbering_detection.setter
    def auto_numbering_detection(self, value: bool) -> None:
        self.__auto_numbering_detection = value

    @property
    def detect_hyperlinks(self) -> bool:
        return self.__detect_hyperlinks

    @detect_hyperlinks.setter
    def detect_hyperlinks(self, value: bool) -> None:
        self.__detect_hyperlinks = value

    @property
    def detect_numbering_with_whitespaces(self) -> bool:
        return self.__detect_numbering_with_whitespaces

    @detect_numbering_with_whitespaces.setter
    def detect_numbering_with_whitespaces(self, value: bool) -> None:
        self.__detect_numbering_with_whitespaces = value

    @property
    def document_direction(self) -> DocumentDirection:
        return self.__document_direction

    @document_direction.setter
    def document_direction(self, value: DocumentDirection) -> None:
        self.__document_direction = value

    @property
    def hyperlinks_color(self) -> Color:
        return self.__hyperlinks_color

    @hyperlinks_color.setter
    def hyperlinks_color(self, value: Color) -> None:
        self.__hyperlinks_color = value

    @property
    def hyperlinks_underline(self) -> Underline:
        return self.__hyperlinks_underline

    @hyperlinks_underline.setter
    def hyperlinks_underline(self, value: Underline) -> None:
        self.__hyperlinks_underline = value

    @property
    def leading_spaces_options(self) -> TxtLeadingSpacesOptions:
        return self.__leading_spaces_options

    @leading_spaces_options.setter
    def leading_spaces_options(self, value: TxtLeadingSpacesOptions) -> None:
        self.__leading_spaces_options = value

    @property
    def trailing_spaces_options(self) -> TxtTrailingSpacesOptions:
        return self.__trailing_spaces_options

    @trailing_spaces_options.setter
    def trailing_spaces_options(self, value: TxtTrailingSpacesOptions) -> None:
        self.__trailing_spaces_options = value


from inspect import getattr_static as _static

TxtLoadOptions.__init__ = _api.keywords(_static(TxtLoadOptions, '__init__'), False, [[], ['loadOptions']])

from __future__ import annotations
import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.transforms.dmltransform import DmlTransform
    from dotnet.drawing import RectangleF
else:
    DmlTransform = _lazy_import(globals(), 'DmlTransform', 'aspose.words_foss.model.drawing.core.dml.transforms.dmltransform', 'DmlTransform')
    RectangleF = _lazy_import(globals(), 'RectangleF', 'dotnet.drawing', 'RectangleF')


class DmlTextShape:
    def __init__(self) -> None:
        self.__bounds: RectangleF = RectangleF.empty
        self.__text_body: "DmlTextBody" = None
        self.__transform: DmlTransform = None
        self.__use_shape_text_rectangle: bool = False

    @property
    def bounds(self) -> RectangleF:
        return self.__bounds

    @bounds.setter
    def bounds(self, value: RectangleF) -> None:
        self.__bounds = value

    def clone(self) -> "DmlTextShape":
        lhs = copy.copy(self)
        if self.__transform is not None:
            lhs.__transform = self.__transform.clone()
        if self.__text_body is not None:
            lhs.__text_body = self.__text_body.clone()
        return lhs

    @property
    def text_body(self) -> "DmlTextBody":
        from aspose.words_foss.model.drawing.core.dml.text.dmltextbody import DmlTextBody
        if self.__text_body is None:
            self.__text_body = DmlTextBody()
        return self.__text_body

    @text_body.setter
    def text_body(self, value: "DmlTextBody") -> None:
        self.__text_body = value

    @property
    def transform(self) -> DmlTransform:
        if self.__transform is None:
            self.__transform = DmlTransform()
        return self.__transform

    @transform.setter
    def transform(self, value: DmlTransform) -> None:
        self.__transform = value

    @property
    def use_shape_text_rectangle(self) -> bool:
        return self.__use_shape_text_rectangle

    @use_shape_text_rectangle.setter
    def use_shape_text_rectangle(self, value: bool) -> None:
        self.__use_shape_text_rectangle = value
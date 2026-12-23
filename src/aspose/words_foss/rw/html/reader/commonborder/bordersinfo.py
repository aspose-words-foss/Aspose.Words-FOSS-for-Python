from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.borders.bordercollection import BorderCollection
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.rw.html.reader.commonborder.borderinfo import BorderInfo
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
else:
    BorderType = _lazy_import(globals(), 'BorderType', 'aspose.words_foss.model.borders.bordertype', 'BorderType')
    BorderInfo = _lazy_import(globals(), 'BorderInfo', 'aspose.words_foss.rw.html.reader.commonborder.borderinfo', 'BorderInfo')


class BordersInfo:
    def __init__(self, declarations: CssDeclarationCollection) -> None:

        self.Top = BorderInfo(declarations, BorderType.Top, "padding-top")
        self.Right = BorderInfo(declarations, BorderType.Right, "padding-right")
        self.Bottom = BorderInfo(declarations, BorderType.Bottom, "padding-bottom")
        self.Left = BorderInfo(declarations, BorderType.Left, "padding-left")

    def apply_border_properties_to(self, borders: BorderCollection) -> None:

        self.Top.apply_border_properties_to(borders.top)
        self.Right.apply_border_properties_to(borders.right)
        self.Bottom.apply_border_properties_to(borders.bottom)
        self.Left.apply_border_properties_to(borders.left)

    def apply_padding_to(self, borders: BorderCollection) -> None:

        self.Top.apply_padding_to(borders.top)
        self.Right.apply_padding_to(borders.right)
        self.Bottom.apply_padding_to(borders.bottom)
        self.Left.apply_padding_to(borders.left)

    @property
    def has_padding_or_visible_borders(self) -> bool:
        return (
            self.is_visible
            or self.Top.has_padding
            or self.Right.has_padding
            or self.Bottom.has_padding
            or self.Left.has_padding
        )

    @property
    def is_visible(self) -> bool:
        return (
            self.Top.is_visible
            or self.Right.is_visible
            or self.Bottom.is_visible
            or self.Left.is_visible
        )
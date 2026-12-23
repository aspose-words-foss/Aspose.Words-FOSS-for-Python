from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssboxborders import CssBoxBorders
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.reader.htmlcolgroup import HtmlColGroup
else:
    CssBoxBorders = _lazy_import(globals(), 'CssBoxBorders', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssboxborders', 'CssBoxBorders')


class HtmlCol:
    def __init__(self, declarations: CssDeclarationCollection, colGroup: HtmlColGroup) -> None:
        self.__declarations: CssDeclarationCollection = declarations
        self.__col_group: HtmlColGroup = colGroup
        self.__css_borders: CssBoxBorders = CssBoxBorders.create_borders(declarations, False)

    @property
    def col_group(self) -> HtmlColGroup:
        return self.__col_group

    @property
    def css_borders(self) -> CssBoxBorders:
        return self.__css_borders

    @property
    def declarations(self) -> CssDeclarationCollection:
        return self.__declarations
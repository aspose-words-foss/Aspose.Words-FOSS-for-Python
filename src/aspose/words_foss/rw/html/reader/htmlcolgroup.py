from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssboxborders import CssBoxBorders
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
else:
    CssBoxBorders = _lazy_import(globals(), 'CssBoxBorders', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssboxborders', 'CssBoxBorders')
    CssDeclarationCollection = _lazy_import(globals(), 'CssDeclarationCollection', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollection', 'CssDeclarationCollection')


class HtmlColGroup:
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, declarations: CssDeclarationCollection, /) -> None: ...

    def __init__(self, declarations: CssDeclarationCollection = ..., /) -> None:
        if declarations is ...:
            self.__css_borders: CssBoxBorders = CssBoxBorders.create_empty()
            self.__declarations: CssDeclarationCollection = CssDeclarationCollection.Empty
        else:
            self.__declarations = declarations
            self.__css_borders = CssBoxBorders.create_borders(declarations, False)

    @property
    def css_borders(self) -> CssBoxBorders:
        return self.__css_borders

    @property
    def declarations(self) -> CssDeclarationCollection:
        return self.__declarations
from __future__ import annotations
from typing import overload

from aspose.words_foss.model.borders.shading import Shading
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
    from aspose.words_foss.model.borders.textureindex import TextureIndex
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    CssDeclarationCollection = _lazy_import(globals(), 'CssDeclarationCollection', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollection', 'CssDeclarationCollection')
    TextureIndex = _lazy_import(globals(), 'TextureIndex', 'aspose.words_foss.model.borders.textureindex', 'TextureIndex')


class CssBackgroundColor:
    @overload
    def __init__(self, declarations: CssDeclarationCollection, /) -> None: ...
    @overload
    def __init__(self, declaration: CssDeclaration, /) -> None: ...
    def __init__(self, declarations: CssDeclarationCollection | CssDeclaration, /) -> None:
        self.__color: DrColor = None
        self.__is_defined: bool = False
        if isinstance(declarations, CssDeclarationCollection):
            declaration = declarations["background-color"]
        else:
            declaration = declarations
        if declaration is None:
            return
        color = declaration.value.parse_as_color()
        if color is not None:
            self.__is_defined = True
            self.__color = color

    @property
    def is_defined(self) -> bool:
        return self.__is_defined

    @overload
    def to_shading(self, runAttrSource: IRunAttrSource, /) -> None: ...
    @overload
    def to_shading(self, shading: Shading, /) -> None: ...
    def to_shading(self, runAttrSource: IRunAttrSource | Shading, /) -> None:
        if isinstance(runAttrSource, Shading):
            if self.is_defined:
                # Plain background color corresponds to BackgroundPatternColor and TextureNone in the model.
                runAttrSource.texture = TextureIndex.TextureNone
                runAttrSource.background_pattern_color_internal = self.__color
            return
        if self.is_defined:
            shading = Shading()
            self.to_shading(shading)
            runAttrSource.set_run_attr(fontattr.Shading, shading)
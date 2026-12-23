from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationflags import CssDeclarationFlags
    from aspose.words_foss.rw.html.css.cssdeclarationorigin import CssDeclarationOrigin
    from aspose.words_foss.rw.html.css.rules.selectors.cssselectorspecificity import CssSelectorSpecificity
else:
    CssDeclarationFlags = _lazy_import(globals(), 'CssDeclarationFlags', 'aspose.words_foss.rw.html.css.rules.cssdeclarationflags', 'CssDeclarationFlags')
    CssDeclarationOrigin = _lazy_import(globals(), 'CssDeclarationOrigin', 'aspose.words_foss.rw.html.css.cssdeclarationorigin', 'CssDeclarationOrigin')

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration


class DeclarationInfo:
    def __init__(self) -> None:
        self.Declaration: "CssDeclaration" = None
        self.Origin: CssDeclarationOrigin = CssDeclarationOrigin(0)
        self.Specificity: CssSelectorSpecificity = None
        self.Flags: CssDeclarationFlags = CssDeclarationFlags(0)
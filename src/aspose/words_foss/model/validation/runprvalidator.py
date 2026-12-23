from __future__ import annotations
from aspose.words_foss.model.validation.runprcollectorbase import RunPrCollectorBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.generic.isetgeneric import ISetGeneric
    from aspose.words_foss.model.text.complexfontname import ComplexFontName
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.themes import themecolorupdater
    from aspose.words_foss.model.themes.theme import Theme
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ComplexFontName = _lazy_import(globals(), 'ComplexFontName', 'aspose.words_foss.model.text.complexfontname', 'ComplexFontName')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    themecolorupdater = _lazy_import(globals(), 'themecolorupdater', 'aspose.words_foss.model.themes', 'themecolorupdater')


class RunPrValidator(RunPrCollectorBase):
    def __init__(self) -> None:
        super().__init__()
        self.__theme: Theme = None
        self.__used_font_names: ISetGeneric[str] = None

    def add_defaults_to_used_font_names(self) -> None:

        if self.__theme is not None:
            for theme_font in RunPr.ThemeFontAttrs:
                font_name = self.__theme.get_font_name(theme_font)
                if stringutil.has_chars(font_name):
                    self.__used_font_names.add(font_name)

        self.__used_font_names.add(RunPr.default_name_ascii())

        # AS It's good to add them too but currently they are the same as NameAscii
        # and they will unlikely be changed.

    def collect_font_names(self, runPr: RunPr) -> None:

        for font_attr in RunPr.FontNameAttributes:
            font_name = runPr.get_direct_attr(font_attr)
            if font_name is not None:
                self.__used_font_names.add(ComplexFontName.resolve(font_name, self.__theme))

    def do_handle_run_pr(self, runPr: RunPr) -> None:
        if runPr is None:
            return

        if self.__used_font_names is not None:
            self.collect_font_names(runPr)

            # WORDSNET-9373 Collect font names also inside format revisions.
            if runPr.has_format_revision:
                self.collect_font_names(runPr.format_revision.rev_pr)

        themecolorupdater.update(runPr, self.__theme)

    def execute(self, doc: DocumentBase, usedFontNames: ISetGeneric[str]) -> None:
        self.__theme = doc.get_theme_internal()
        self.__used_font_names = usedFontNames

        doc.accept(self)

        if self.__used_font_names is not None:
            self.add_defaults_to_used_font_names()
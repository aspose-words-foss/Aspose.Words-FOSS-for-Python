from __future__ import annotations

from abc import ABC, abstractmethod

from aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexformat import FieldIndexFormat
from aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexformatapplier_partial_part_1 import FieldIndexFormatApplier_partial_part_1
from aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexformatapplier_partial_part_2 import FieldIndexFormatApplier_partial_part_2
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.text.complexfontname import ComplexFontName
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore
else:
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    ComplexFontName = _lazy_import(globals(), 'ComplexFontName', 'aspose.words_foss.model.text.complexfontname', 'ComplexFontName')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')


class FieldIndexFormatApplier(FieldIndexFormatApplier_partial_part_1, FieldIndexFormatApplier_partial_part_2):
    __definitions: dict[FieldIndexFormat, FieldIndexFormatApplier.FieldIndexFormatDefinition]

    class FieldIndexFormatDefinition:
        def __init__(self) -> None:
            self.__styles: dict[StyleIdentifier, FieldIndexFormatApplier.FieldIndexFormatStyleDefinition] = {}
            self.__styles[StyleIdentifier.IndexHeading] = FieldIndexFormatApplier.FieldIndexFormatStyleDefinition()
            for i in range(int(StyleIdentifier.Index1), int(StyleIdentifier.Index9) + 1):
                self.__styles[StyleIdentifier(i)] = FieldIndexFormatApplier.FieldIndexFormatStyleDefinition()

        def set_entries_para_pr(self, key: int, value: object) -> None:
            for style_id, style in self.__styles.items():
                if style_id == StyleIdentifier.IndexHeading:
                    continue
                style.para_pr[key] = value

        def set_entries_run_pr(self, key: int, value: object) -> None:
            for style_id, style in self.__styles.items():
                if style_id == StyleIdentifier.IndexHeading:
                    continue
                style.run_pr[key] = value

        @property
        def styles(self) -> dict[StyleIdentifier, FieldIndexFormatApplier.FieldIndexFormatStyleDefinition]:
            return self.__styles

    class FieldIndexFormatStyleDefinition:
        def __init__(self) -> None:
            self.__run_pr = RunPr()
            self.__para_pr = ParaPr()

        def bold(self) -> FieldIndexFormatApplier.FieldIndexFormatStyleDefinition:
            self.run_pr.bold = AttrBoolEx.True_
            self.run_pr.bold_bi = AttrBoolEx.True_
            return self

        def italic(self) -> FieldIndexFormatApplier.FieldIndexFormatStyleDefinition:
            self.run_pr.italic = AttrBoolEx.True_
            self.run_pr.italic_bi = AttrBoolEx.True_
            return self

        def name(self, font: ThemeFontCore) -> FieldIndexFormatApplier.FieldIndexFormatStyleDefinition:
            self.run_pr.complex_name_ascii = ComplexFontName.from_theme(font)
            self.run_pr.complex_name_other = ComplexFontName.from_theme(font)
            self.run_pr.complex_name_bi = ComplexFontName.from_theme(font)
            return self

        @property
        def para_pr(self) -> ParaPr:
            return self.__para_pr

        @property
        def run_pr(self) -> RunPr:
            return self.__run_pr

        def size(self, size: int) -> FieldIndexFormatApplier.FieldIndexFormatStyleDefinition:
            self.run_pr.size = size
            self.run_pr.size_bi = size
            return self

    class IAttrSource(ABC):
        @abstractmethod
        def fetch_attr(self, key: int) -> object:
            raise NotImplementedError

    class StyleParaPrAttrSource(IAttrSource):
        def __init__(self, style: Style) -> None:
            self.__style: Style = style

        def fetch_attr(self, key: int) -> object:
            value = self.__style.get_para_attr(key, RevisionsView.Final)
            if value is None:
                value = self.__style.styles.default_para_pr.fetch_attr(key)
            return value

    class StyleRunPrAttrSource(IAttrSource):
        def __init__(self, style: Style) -> None:
            self.__style: Style = style

        def fetch_attr(self, key: int) -> object:
            return self.__style.get_font_attr(key, True)


FieldIndexFormatApplier._FieldIndexFormatApplier__definitions = {
    FieldIndexFormat.Classic: FieldIndexFormatApplier.define_classic_format(),
    FieldIndexFormat.Fancy: FieldIndexFormatApplier.define_fancy_format(),
    FieldIndexFormat.Modern: FieldIndexFormatApplier.define_modern_format(),
    FieldIndexFormat.Bulleted: FieldIndexFormatApplier.define_bulleted_format(),
    FieldIndexFormat.Formal: FieldIndexFormatApplier.define_formal_format(),
    FieldIndexFormat.Simple: FieldIndexFormatApplier.define_simple_format(),
    FieldIndexFormat.Template: FieldIndexFormatApplier.define_template_format(),
}
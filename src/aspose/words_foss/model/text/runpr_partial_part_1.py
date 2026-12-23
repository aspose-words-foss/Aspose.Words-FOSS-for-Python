from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')

if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.borders.border import Border
    from aspose.words_foss.model.formatting.charactercategory import CharacterCategory
    from aspose.words_foss.model.text.hyphenrule import HyphenRule
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.borders.shading import Shading


class RunPr_partial_part_1:
    @property
    def bidi(self) -> AttrBoolEx:
        return self.fetch_attr(fontattr.Bidi)

    @bidi.setter
    def bidi(self, value: AttrBoolEx) -> None:
        self.set_attr(fontattr.Bidi, value)

    @property
    def border(self) -> Border:
        return self.fetch_attr(fontattr.Border)

    @border.setter
    def border(self, value: Border) -> None:
        self.set_attr(fontattr.Border, value)

    @property
    def character_category_hint(self) -> CharacterCategory:
        return self.fetch_attr(fontattr.CharacterCategoryHint)

    @character_category_hint.setter
    def character_category_hint(self, value: CharacterCategory) -> None:
        self.set_attr(fontattr.CharacterCategoryHint, value)

    @property
    def hyphen_char(self) -> int:
        return self.fetch_attr(fontattr.HyphenChar)

    @hyphen_char.setter
    def hyphen_char(self, value: int) -> None:
        self.set_attr(fontattr.HyphenChar, value)

    @property
    def hyphen_rule(self) -> HyphenRule:
        return self.fetch_attr(fontattr.HyphenRule)

    @hyphen_rule.setter
    def hyphen_rule(self, value: HyphenRule) -> None:
        self.set_attr(fontattr.HyphenRule, value)

    @overload
    @staticmethod
    def is_same_formatting(runPrA: RunPr, runPrB: RunPr, /) -> bool: ...
    @overload
    @staticmethod
    def is_same_formatting(runPrA: RunPr, runPrB: RunPr, keysToIgnore: list[int], /) -> bool: ...
    @staticmethod
    def is_same_formatting(runPrA: RunPr, runPrB: RunPr, keysToIgnore: list[int] = ..., /) -> bool:
        if keysToIgnore is ...:
            # Imported here: run_mod reaches back to RunPr, so a top-level import would cycle.
            from aspose.words_foss.model.text import run
            # WORDSNET-14279 Ignore keys depending on BiDi formatting.
            keysToIgnore = (run.Run.KeysToIgnoreInComparisonOnJoinRtlRuns
                            if runPrB.bidi.to_bool()
                            else run.Run.KeysToIgnoreInComparisonOnJoinLtrRuns)
        return runPrB.equals(runPrA, keysToIgnore)

    @property
    def scaling(self) -> int:
        return self.fetch_attr(fontattr.Scaling)

    @scaling.setter
    def scaling(self, value: int) -> None:
        self.set_attr(fontattr.Scaling, value)

    @property
    def shading(self) -> Shading:
        return self.fetch_attr(fontattr.Shading)

    @shading.setter
    def shading(self, value: Shading) -> None:
        self.set_attr(fontattr.Shading, value)

    @property
    def size_bi(self) -> int:
        return self.fetch_attr(fontattr.SizeBi)

    @size_bi.setter
    def size_bi(self, value: int) -> None:
        self.set_attr(fontattr.SizeBi, value)

    @property
    def snap_to_grid(self) -> AttrBoolEx:
        return self.fetch_attr(fontattr.SnapToGrid)

    @snap_to_grid.setter
    def snap_to_grid(self, value: AttrBoolEx) -> None:
        self.set_attr(fontattr.SnapToGrid, value)

    @property
    def underline_color(self) -> DrColor:
        return self.fetch_attr(fontattr.UnderlineColor)

    @underline_color.setter
    def underline_color(self, value: DrColor) -> None:
        self.set_attr(fontattr.UnderlineColor, value)
from __future__ import annotations
from aspose.words_foss.model.text.runpr_partial_part_1 import RunPr_partial_part_1
from aspose.words_foss.model.text.runpr_partial_part_2 import RunPr_partial_part_2

from aspose.words_foss.model.formatting import fontattr
from typing import overload
from aspose.words_foss.model.text.imathrunpr import IMathRunPr
from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore
from aspose.words_foss.model.formatting.wordattrcollection import WordAttrCollection
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.text.complexfontname import ComplexFontName
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlnulleffect import DmlNullEffect
    from aspose.words_foss.model.math.mathlinebreak import MathLineBreak
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    ComplexFontName = _lazy_import(globals(), 'ComplexFontName', 'aspose.words_foss.model.text.complexfontname', 'ComplexFontName')
    DmlNullEffect = _lazy_import(globals(), 'DmlNullEffect', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlnulleffect', 'DmlNullEffect')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')


class RunPr(RunPr_partial_part_1, RunPr_partial_part_2, WordAttrCollection, IRunAttrSource, IMathRunPr):
    ProcessOrUserDefaultLanguageId: int = 0x400
    ThemeFontAttrs: list[ThemeFontCore] = [
        ThemeFontCore.MinorAscii,
        ThemeFontCore.MinorHAnsi,
        ThemeFontCore.MinorEastAsia,
        ThemeFontCore.MinorBidi,
        ThemeFontCore.MajorAscii,
        ThemeFontCore.MajorHAnsi,
        ThemeFontCore.MajorEastAsia,
        ThemeFontCore.MajorBidi,
    ]
    __dml_null_effect: DmlNullEffect = None
    __math_keys_to_check: list[int] = [700, 710, 740, 720, 730, 750]
    __revision_preserved_run_attributes: list[int] = [13, 15, 14, 12]
    FontNameAttributes: list[int] = [
        fontattr.NameAscii,
        fontattr.NameBi,
        fontattr.NameFarEast,
        fontattr.NameOther,
    ]
    LocaleAttributes: list[int] = [
        fontattr.LocaleId,
        fontattr.LocaleIdBi,
        fontattr.LocaleIdFarEast,
    ]
    NonCollapsibleFontKeys: list[int] = [
        fontattr.RsidRPr,
        fontattr.RsidR,
        fontattr.Sys_Symbol,
    ]
    ToggleAttributes: list[int] = [60, 250, 120, 170, 70, 260, 180, 90, 100, 110, 80, 130]
    __revision_preserved_symbol_attributes: list[int] = [13, 15, 14, 12, 230, 240]
    __defaults: RunPr
    __times_new_roman: str = "Times New Roman"

    @classmethod
    def _static_init(cls) -> None:
        cls.__defaults = cls.init_defaults()

    def accept_format_revision(self) -> None:
        self.accept_run_specific_format_revision(False)

    def accept_run_specific_format_revision(self, isSymbolicRun: bool) -> None:
        self.accept_format_revision_core(
            fontattr.Istd,
            self.__revision_preserved_symbol_attributes if isSymbolicRun else self.__revision_preserved_run_attributes,
        )

    @property
    def all_caps(self) -> AttrBoolEx:
        return self.fetch_attr(fontattr.AllCaps)

    @all_caps.setter
    def all_caps(self, value: AttrBoolEx) -> None:
        self.set_attr(fontattr.AllCaps, value)

    @property
    def bold(self) -> AttrBoolEx:
        return self.fetch_attr(fontattr.Bold)

    @bold.setter
    def bold(self, value: AttrBoolEx) -> None:
        self.set_attr(fontattr.Bold, value)

    @property
    def bold_bi(self) -> AttrBoolEx:
        return self.fetch_attr(fontattr.BoldBi)

    @bold_bi.setter
    def bold_bi(self, value: AttrBoolEx) -> None:
        self.set_attr(fontattr.BoldBi, value)

    def clear_run_attrs(self) -> None:
        self.clear()

    @property
    def count(self) -> int:
        return super().count

    @staticmethod
    def dml_null_effect() -> DmlNullEffect:
        if RunPr.__dml_null_effect is None:
            RunPr.__dml_null_effect = DmlNullEffect()
        return RunPr.__dml_null_effect

    @property
    def emboss(self) -> AttrBoolEx:
        return self.fetch_attr(fontattr.Emboss)

    @emboss.setter
    def emboss(self, value: AttrBoolEx) -> None:
        self.set_attr(fontattr.Emboss, value)

    @property
    def engrave(self) -> AttrBoolEx:
        return self.fetch_attr(fontattr.Engrave)

    @engrave.setter
    def engrave(self, value: AttrBoolEx) -> None:
        self.set_attr(fontattr.Engrave, value)

    @overload
    def fetch_attr(self, key: int, flags: RunPrExpandFlags, /) -> object: ...
    @overload
    def fetch_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    @overload
    def fetch_attr(self, key: int, /) -> object: ...
    def fetch_attr(self, key: int, flags: RunPrExpandFlags | RevisionsView = ..., /) -> object:
        if isinstance(flags, RunPrExpandFlags):
            return self.get_attr(key, RunPr.to_value_version(flags), True)
        if flags is ...:
            return WordAttrCollection.fetch_attr(self, key)
        return WordAttrCollection.fetch_attr(self, key, flags)

    def fetch_inherited_run_attr(self, key: int) -> object:
        return self.fetch_inherited_attr(key)

    @staticmethod
    def get_default_attr(key: int) -> object:
        return RunPr.__defaults.get_direct_attr(key)

    @overload
    def get_direct_attr(self, key: int, flags: RunPrExpandFlags, /) -> object: ...
    @overload
    def get_direct_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    @overload
    def get_direct_attr(self, key: int, /) -> object: ...
    def get_direct_attr(self, key: int, flags: RunPrExpandFlags | RevisionsView = ..., /) -> object:
        if isinstance(flags, RunPrExpandFlags):
            return self.get_attr(key, RunPr.to_value_version(flags), False)
        if flags is ...:
            return WordAttrCollection.get_direct_attr(self, key)
        return WordAttrCollection.get_direct_attr(self, key, flags)

    @overload
    def get_direct_run_attr(self, key: int, /) -> object: ...
    @overload
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def get_direct_run_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            return self.get_direct_attr(key)
        return self.get_direct_attr(key, revisionsView)

    def get_source_run_pr(self, flags: RunPrExpandFlags) -> RunPr:
        source_pr = self
        if self.format_revision is not None:
            if (flags & RunPrExpandFlags.Revised) != 0:
                source_pr = attrcollectionextension.clone(self)
                source_pr.accept_format_revision()
            elif (flags & RunPrExpandFlags.AfterChanges) != 0:
                source_pr = self.format_revision.rev_pr
        return source_pr

    @property
    def hidden(self) -> AttrBoolEx:
        return self.fetch_attr(fontattr.Hidden)

    @hidden.setter
    def hidden(self, value: AttrBoolEx) -> None:
        self.set_attr(fontattr.Hidden, value)

    @property
    def is_dml(self) -> bool:
        return False

    @property
    def is_math_run_pr(self) -> bool:
        for key in self.__math_keys_to_check:
            if self.get_direct_attr(key) is not None:
                return True
        return False

    @property
    def istd(self) -> int:
        return self.fetch_attr(fontattr.Istd)

    @istd.setter
    def istd(self, value: int) -> None:
        self.set_attr(fontattr.Istd, value)

    @property
    def italic(self) -> AttrBoolEx:
        return self.fetch_attr(fontattr.Italic)

    @italic.setter
    def italic(self, value: AttrBoolEx) -> None:
        self.set_attr(fontattr.Italic, value)

    @property
    def italic_bi(self) -> AttrBoolEx:
        return self.fetch_attr(fontattr.ItalicBi)

    @italic_bi.setter
    def italic_bi(self, value: AttrBoolEx) -> None:
        self.set_attr(fontattr.ItalicBi, value)

    @property
    def kerning(self) -> int:
        return self.fetch_attr(fontattr.Kerning)

    @kerning.setter
    def kerning(self, value: int) -> None:
        self.set_attr(fontattr.Kerning, value)

    @property
    def locale_id(self) -> int:
        return self.fetch_attr(fontattr.LocaleId)

    @locale_id.setter
    def locale_id(self, value: int) -> None:
        self.set_attr(fontattr.LocaleId, value)

    @property
    def locale_id_bi(self) -> int:
        return self.fetch_attr(fontattr.LocaleIdBi)

    @locale_id_bi.setter
    def locale_id_bi(self, value: int) -> None:
        self.set_attr(fontattr.LocaleIdBi, value)

    @property
    def locale_id_far_east(self) -> int:
        return self.fetch_attr(fontattr.LocaleIdFarEast)

    @locale_id_far_east.setter
    def locale_id_far_east(self, value: int) -> None:
        self.set_attr(fontattr.LocaleIdFarEast, value)

    @property
    def math_line_break(self) -> MathLineBreak:
        return self.get_direct_attr(fontattr.MathLineBreak)

    @math_line_break.setter
    def math_line_break(self, value: MathLineBreak) -> None:
        self.set_attr(fontattr.MathLineBreak, value, value is not None)

    @property
    def name(self) -> str:
        return self.name_ascii

    @name.setter
    def name(self, value: str) -> None:
        # Have to be on separate lines for autoporting.
        self.name_ascii = value
        self.name_bi = value
        self.name_far_east = value
        self.name_other = value

    @property
    def name_ascii(self) -> str:
        return self.fetch_attr(fontattr.NameAscii).name

    @name_ascii.setter
    def name_ascii(self, value: str) -> None:
        self.set_attr(fontattr.NameAscii, ComplexFontName.from_name(value))

    @property
    def name_bi(self) -> str:
        return self.fetch_attr(fontattr.NameBi).name

    @name_bi.setter
    def name_bi(self, value: str) -> None:
        self.set_attr(fontattr.NameBi, ComplexFontName.from_name(value))

    @property
    def name_far_east(self) -> str:
        return self.fetch_attr(fontattr.NameFarEast).name

    @name_far_east.setter
    def name_far_east(self, value: str) -> None:
        self.set_attr(fontattr.NameFarEast, ComplexFontName.from_name(value))

    @property
    def name_other(self) -> str:
        return self.fetch_attr(fontattr.NameOther).name

    @name_other.setter
    def name_other(self, value: str) -> None:
        self.set_attr(fontattr.NameOther, ComplexFontName.from_name(value))

    @property
    def outline(self) -> AttrBoolEx:
        return self.fetch_attr(fontattr.Outline)

    @outline.setter
    def outline(self, value: AttrBoolEx) -> None:
        self.set_attr(fontattr.Outline, value)

    @property
    def position(self) -> int:
        return self.fetch_attr(fontattr.Position)

    @position.setter
    def position(self, value: int) -> None:
        self.set_attr(fontattr.Position, value)

    @property
    def rsid_r(self) -> int:
        return self.fetch_attr(fontattr.RsidR)

    @rsid_r.setter
    def rsid_r(self, value: int) -> None:
        self.set_attr(fontattr.RsidR, value)

    @property
    def rsid_r_pr(self) -> int:
        return self.fetch_attr(fontattr.RsidRPr)

    @rsid_r_pr.setter
    def rsid_r_pr(self, value: int) -> None:
        self.set_attr(fontattr.RsidRPr, value)

    def set_run_attr(self, key: int, value: object) -> None:
        self.set_attr(key, value)

    @property
    def shadow(self) -> AttrBoolEx:
        return self.fetch_attr(fontattr.Shadow)

    @shadow.setter
    def shadow(self, value: AttrBoolEx) -> None:
        self.set_attr(fontattr.Shadow, value)

    @property
    def size(self) -> int:
        return self.fetch_attr(fontattr.Size)

    @size.setter
    def size(self, value: int) -> None:
        self.set_attr(fontattr.Size, value)

    @property
    def small_caps(self) -> AttrBoolEx:
        return self.fetch_attr(fontattr.SmallCaps)

    @small_caps.setter
    def small_caps(self, value: AttrBoolEx) -> None:
        self.set_attr(fontattr.SmallCaps, value)

    @property
    def spacing(self) -> int:
        return self.fetch_attr(fontattr.Spacing)

    @spacing.setter
    def spacing(self, value: int) -> None:
        self.set_attr(fontattr.Spacing, value)

    @property
    def strike_through(self) -> AttrBoolEx:
        return self.fetch_attr(fontattr.StrikeThrough)

    @strike_through.setter
    def strike_through(self, value: AttrBoolEx) -> None:
        self.set_attr(fontattr.StrikeThrough, value)

    @property
    def theme_ascii(self) -> ThemeFontCore:
        return self.fetch_attr(fontattr.NameAscii).theme_font_core

    @theme_ascii.setter
    def theme_ascii(self, value: ThemeFontCore) -> None:
        self.set_attr(fontattr.NameAscii, ComplexFontName.from_theme(value))

    @property
    def theme_bi(self) -> ThemeFontCore:
        return self.fetch_attr(fontattr.NameBi).theme_font_core

    @theme_bi.setter
    def theme_bi(self, value: ThemeFontCore) -> None:
        self.set_attr(fontattr.NameBi, ComplexFontName.from_theme(value))

    @property
    def theme_far_east(self) -> ThemeFontCore:
        return self.fetch_attr(fontattr.NameFarEast).theme_font_core

    @theme_far_east.setter
    def theme_far_east(self, value: ThemeFontCore) -> None:
        self.set_attr(fontattr.NameFarEast, ComplexFontName.from_theme(value))

    @property
    def theme_other(self) -> ThemeFontCore:
        return self.fetch_attr(fontattr.NameOther).theme_font_core

    @theme_other.setter
    def theme_other(self, value: ThemeFontCore) -> None:
        self.set_attr(fontattr.NameOther, ComplexFontName.from_theme(value))

    @staticmethod
    def to_value_version(flags: RunPrExpandFlags) -> WordAttrCollection.ValueVersion:
        if isinstance(flags, RevisionsView):
            return WordAttrCollection.to_value_version(flags)
        if (flags & RunPrExpandFlags.AfterChanges) != 0:
            return WordAttrCollection.ValueVersion.AfterChanges
        if (flags & RunPrExpandFlags.Revised) != 0:
            return WordAttrCollection.ValueVersion.Final
        return WordAttrCollection.ValueVersion.Original


RunPr._static_init()
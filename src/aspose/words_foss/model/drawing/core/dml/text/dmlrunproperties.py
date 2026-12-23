from __future__ import annotations
import copy
from typing import overload

from aspose.foundation.base.language import Language
from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybagparentprovider import IDmlHierarchicalPropertyBagParentProvider
from aspose.words_foss.model.text.imathrunpr import IMathRunPr
from aspose.words_foss.model.text.underline import Underline
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.foundation.skia.system.drawing.fontstyle import FontStyle
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.drawing.core.dml.text.dmlcapitalization import DmlCapitalization
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.text.dmlfont import DmlFont
    from aspose.words_foss.model.drawing.core.dml.text.dmlfonttype import DmlFontType
    from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag import DmlHierarchicalPropertyBag
    from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybagparentcontainer import DmlHierarchicalPropertyBagParentContainer
    from aspose.words_foss.model.drawing.core.dml.dmlhlink import DmlHlink
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunpropertiesdefaults import DmlRunPropertiesDefaults
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunpropertiesids import DmlRunPropertiesIds
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffectscollection import DmlShapeEffectsCollection
    from aspose.words_foss.model.drawing.core.dml.common.dmltextpoints import DmlTextPoints
    from aspose.words_foss.model.drawing.core.dml.text.dmltextstrike import DmlTextStrike
    from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybag import IDmlHierarchicalPropertyBag
else:
    FontStyle = _lazy_import(globals(), 'FontStyle', 'aspose.foundation.skia.system.drawing.fontstyle', 'FontStyle')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    DmlFontType = _lazy_import(globals(), 'DmlFontType', 'aspose.words_foss.model.drawing.core.dml.text.dmlfonttype', 'DmlFontType')
    DmlHierarchicalPropertyBag = _lazy_import(globals(), 'DmlHierarchicalPropertyBag', 'aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag', 'DmlHierarchicalPropertyBag')
    DmlHierarchicalPropertyBagParentContainer = _lazy_import(globals(), 'DmlHierarchicalPropertyBagParentContainer', 'aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybagparentcontainer', 'DmlHierarchicalPropertyBagParentContainer')
    DmlRunPropertiesDefaults = _lazy_import(globals(), 'DmlRunPropertiesDefaults', 'aspose.words_foss.model.drawing.core.dml.text.dmlrunpropertiesdefaults', 'DmlRunPropertiesDefaults')
    DmlRunPropertiesIds = _lazy_import(globals(), 'DmlRunPropertiesIds', 'aspose.words_foss.model.drawing.core.dml.text.dmlrunpropertiesids', 'DmlRunPropertiesIds')
    DmlTextStrike = _lazy_import(globals(), 'DmlTextStrike', 'aspose.words_foss.model.drawing.core.dml.text.dmltextstrike', 'DmlTextStrike')


class DmlRunProperties(DmlExtensionListSource, IMathRunPr):
    __default_provider: IDmlHierarchicalPropertyBagParentProvider = None

    def __init__(self) -> None:
        super().__init__()
        self.__property_bag: IDmlHierarchicalPropertyBag = DmlHierarchicalPropertyBag()
        self.__effects: DmlShapeEffectsCollection | None = None
        self.__property_bag.parent_bag_provider = DmlRunProperties.__default_provider

    @classmethod
    def _static_init(cls) -> None:
        cls.__default_provider = DmlHierarchicalPropertyBagParentContainer(DmlRunPropertiesDefaults.instance())

    @property
    def alternative_language(self) -> Language:
        return self.get_property(DmlRunPropertiesIds.AlternativeLanguage)

    @alternative_language.setter
    def alternative_language(self, value: Language) -> None:
        self.set_property(DmlRunPropertiesIds.AlternativeLanguage, value)

    @property
    def baseline(self) -> float:
        return self.get_property(DmlRunPropertiesIds.Baseline)

    @baseline.setter
    def baseline(self, value: float) -> None:
        self.set_property(DmlRunPropertiesIds.Baseline, value)

    @property
    def bold(self) -> bool:
        return self.get_property(DmlRunPropertiesIds.Bold)

    @bold.setter
    def bold(self, value: bool) -> None:
        self.set_property(DmlRunPropertiesIds.Bold, value)

    @property
    def bookmark_link_target(self) -> str:
        return self.get_property(DmlRunPropertiesIds.BookmarkLinkTarget)

    @bookmark_link_target.setter
    def bookmark_link_target(self, value: str) -> None:
        self.set_property(DmlRunPropertiesIds.BookmarkLinkTarget, value)

    @property
    def capitalization(self) -> DmlCapitalization:
        return self.get_property(DmlRunPropertiesIds.Capitalization)

    @capitalization.setter
    def capitalization(self, value: DmlCapitalization) -> None:
        self.set_property(DmlRunPropertiesIds.Capitalization, value)

    def clone(self) -> 'DmlRunProperties':
        lhs = copy.copy(self)
        self.copy_to(lhs)
        if self.has_extensions:
            lhs.extensions = self.clone_extensions()
        return lhs

    @property
    def complex_script_font(self) -> DmlFont:
        return self.get_property(DmlRunPropertiesIds.ComplexScriptFont)

    @complex_script_font.setter
    def complex_script_font(self, value: DmlFont) -> None:
        self.set_property(DmlRunPropertiesIds.ComplexScriptFont, value)

    def copy_to(self, properties: 'DmlRunProperties') -> None:
        properties.__property_bag = self.__property_bag.clone()

        if self.__effects is not None:
            properties.__effects = self.__effects.clone()

        kerning = self.get_direct_property(DmlRunPropertiesIds.Kerning)
        if kerning is not None:
            properties.set_property(DmlRunPropertiesIds.Kerning, kerning.clone())

        spacing = self.get_direct_property(DmlRunPropertiesIds.Spacing)
        if spacing is not None:
            properties.set_property(DmlRunPropertiesIds.Spacing, spacing.clone())

        font_size = self.get_direct_property(DmlRunPropertiesIds.FontSize)
        if font_size is not None:
            properties.set_property(DmlRunPropertiesIds.FontSize, font_size.clone())

        fill = self.get_direct_property(DmlRunPropertiesIds.Fill)
        if fill is not None:
            properties.set_property(DmlRunPropertiesIds.Fill, fill.clone())

        outline = self.get_direct_property(DmlRunPropertiesIds.Outline)
        if outline is not None:
            properties.set_property(DmlRunPropertiesIds.Outline, outline.clone())

        color = self.get_direct_property(DmlRunPropertiesIds.HighlightColor)
        if color is not None:
            properties.set_property(DmlRunPropertiesIds.HighlightColor, color.clone())

        font = self.get_direct_property(DmlRunPropertiesIds.LatinFont)
        if font is not None:
            properties.set_property(DmlRunPropertiesIds.LatinFont, font.clone())

        font = self.get_direct_property(DmlRunPropertiesIds.EastAsianFont)
        if font is not None:
            properties.set_property(DmlRunPropertiesIds.EastAsianFont, font.clone())

        font = self.get_direct_property(DmlRunPropertiesIds.SymbolFont)
        if font is not None:
            properties.set_property(DmlRunPropertiesIds.SymbolFont, font.clone())

        font = self.get_direct_property(DmlRunPropertiesIds.ComplexScriptFont)
        if font is not None:
            properties.set_property(DmlRunPropertiesIds.ComplexScriptFont, font.clone())

        hyperlink = self.get_direct_property(DmlRunPropertiesIds.HlinkClick)
        if hyperlink is not None:
            properties.set_property(DmlRunPropertiesIds.HlinkClick, hyperlink.clone())

        hyperlink = self.get_direct_property(DmlRunPropertiesIds.HlinkHover)
        if hyperlink is not None:
            properties.set_property(DmlRunPropertiesIds.HlinkHover, hyperlink.clone())

        fill = self.get_direct_property(DmlRunPropertiesIds.UnderlineFill)
        if fill is not None:
            properties.set_property(DmlRunPropertiesIds.UnderlineFill, fill.clone())

        outline = self.get_direct_property(DmlRunPropertiesIds.UnderlineStroke)
        if outline is not None:
            properties.set_property(DmlRunPropertiesIds.UnderlineStroke, outline.clone())

    @property
    def count(self) -> int:
        return self.__property_bag.count

    @property
    def east_asian_font(self) -> DmlFont:
        return self.get_property(DmlRunPropertiesIds.EastAsianFont)

    @east_asian_font.setter
    def east_asian_font(self, value: DmlFont) -> None:
        self.set_property(DmlRunPropertiesIds.EastAsianFont, value)

    @property
    def effects(self) -> DmlShapeEffectsCollection:
        return self.__effects

    @effects.setter
    def effects(self, value: DmlShapeEffectsCollection) -> None:
        self.__effects = value

    @property
    def extensions(self) -> StringToObjDictionary[DmlExtension]:
        return self.get_property(DmlRunPropertiesIds.Extensions)

    @extensions.setter
    def extensions(self, value: StringToObjDictionary[DmlExtension]) -> None:
        self.set_property(DmlRunPropertiesIds.Extensions, value)

    @property
    def fill(self) -> DmlFill:
        return self.get_property(DmlRunPropertiesIds.Fill)

    @fill.setter
    def fill(self, value: DmlFill) -> None:
        self.set_property(DmlRunPropertiesIds.Fill, value)

    @property
    def font_size(self) -> DmlTextPoints:
        return self.get_property(DmlRunPropertiesIds.FontSize)

    @font_size.setter
    def font_size(self, value: DmlTextPoints) -> None:
        self.set_property(DmlRunPropertiesIds.FontSize, value)

    def get_direct_property(self, propertyId: DmlRunPropertiesIds) -> object:
        return self.__property_bag.get_direct_property(int(propertyId))

    @overload
    def get_font(self, fontType: DmlFontType, /) -> DmlFont: ...

    @overload
    def get_font(self) -> DmlFont: ...

    def get_font(self, fontType: DmlFontType = ..., /) -> DmlFont:
        if fontType is ...:
            # If one of four fonts is set directly in run properties, return it.
            # Otherwise return Latin font inherited from parent.
            latin = self.get_direct_property(DmlRunPropertiesIds.LatinFont)
            if latin is not None:
                return latin

            ea = self.get_direct_property(DmlRunPropertiesIds.EastAsianFont)
            if ea is not None:
                return ea

            cs = self.get_direct_property(DmlRunPropertiesIds.ComplexScriptFont)
            if cs is not None:
                return cs

            sym = self.get_direct_property(DmlRunPropertiesIds.SymbolFont)
            if sym is not None:
                return sym

            return self.latin_font

        if fontType == DmlFontType.Latin:
            return self.latin_font
        if fontType == DmlFontType.EastAsian:
            return self.east_asian_font
        if fontType == DmlFontType.Symbol:
            return self.symbol_font
        if fontType == DmlFontType.ComplexScript:
            return self.complex_script_font
        raise ArgumentOutOfRangeException("fontType")

    def get_font_style(self) -> FontStyle:
        style = FontStyle.Regular
        if self.bold:
            style |= FontStyle.Bold
        if self.underline != Underline.None_:
            style |= FontStyle.Underline
        if self.italics:
            style |= FontStyle.Italic
        if self.strikethrough != DmlTextStrike.No:
            style |= FontStyle.Strikeout
        return style

    def get_property(self, propertyId: DmlRunPropertiesIds) -> object:
        return self.__property_bag.get_property(int(propertyId))

    def has_non_default_formatting(self, attributesToIgnore: list[int]) -> bool:
        return self.__property_bag.has_non_default_formatting(attributesToIgnore, None)

    @property
    def has_spelling_error(self) -> bool:
        return self.get_property(DmlRunPropertiesIds.HasSpellingError)

    @has_spelling_error.setter
    def has_spelling_error(self, value: bool) -> None:
        self.set_property(DmlRunPropertiesIds.HasSpellingError, value)

    @property
    def highlight_color(self) -> DmlColor:
        return self.get_property(DmlRunPropertiesIds.HighlightColor)

    @highlight_color.setter
    def highlight_color(self, value: DmlColor) -> None:
        self.set_property(DmlRunPropertiesIds.HighlightColor, value)

    @property
    def hlink_click(self) -> DmlHlink:
        return self.get_property(DmlRunPropertiesIds.HlinkClick)

    @hlink_click.setter
    def hlink_click(self, value: DmlHlink) -> None:
        self.set_property(DmlRunPropertiesIds.HlinkClick, value)

    @property
    def hlink_hover(self) -> DmlHlink:
        return self.get_property(DmlRunPropertiesIds.HlinkHover)

    @hlink_hover.setter
    def hlink_hover(self, value: DmlHlink) -> None:
        self.set_property(DmlRunPropertiesIds.HlinkHover, value)

    @property
    def is_dirty(self) -> bool:
        return self.get_property(DmlRunPropertiesIds.IsDirty)

    @is_dirty.setter
    def is_dirty(self, value: bool) -> None:
        self.set_property(DmlRunPropertiesIds.IsDirty, value)

    @property
    def is_dml(self) -> bool:
        return True

    @property
    def is_empty(self) -> bool:
        return self.__property_bag.count == 0

    def is_property_specified(self, propertyId: DmlRunPropertiesIds) -> bool:
        return self.__property_bag.is_property_specified(int(propertyId))

    @property
    def italics(self) -> bool:
        return self.get_property(DmlRunPropertiesIds.Italics)

    @italics.setter
    def italics(self, value: bool) -> None:
        self.set_property(DmlRunPropertiesIds.Italics, value)

    @property
    def kerning(self) -> DmlTextPoints:
        return self.get_property(DmlRunPropertiesIds.Kerning)

    @kerning.setter
    def kerning(self, value: DmlTextPoints) -> None:
        self.set_property(DmlRunPropertiesIds.Kerning, value)

    @property
    def kumimoji(self) -> bool:
        return self.get_property(DmlRunPropertiesIds.Kumimoji)

    @kumimoji.setter
    def kumimoji(self, value: bool) -> None:
        self.set_property(DmlRunPropertiesIds.Kumimoji, value)

    @property
    def language(self) -> Language:
        return self.get_property(DmlRunPropertiesIds.Language)

    @language.setter
    def language(self, value: Language) -> None:
        self.set_property(DmlRunPropertiesIds.Language, value)

    @property
    def latin_font(self) -> DmlFont:
        return self.get_property(DmlRunPropertiesIds.LatinFont)

    @latin_font.setter
    def latin_font(self, value: DmlFont) -> None:
        self.set_property(DmlRunPropertiesIds.LatinFont, value)

    @property
    def no_proofing(self) -> bool:
        return self.get_property(DmlRunPropertiesIds.NoProofing)

    @no_proofing.setter
    def no_proofing(self, value: bool) -> None:
        self.set_property(DmlRunPropertiesIds.NoProofing, value)

    @property
    def normalize_heights(self) -> bool:
        return self.get_property(DmlRunPropertiesIds.NormalizeHeights)

    @normalize_heights.setter
    def normalize_heights(self, value: bool) -> None:
        self.set_property(DmlRunPropertiesIds.NormalizeHeights, value)

    @property
    def outline(self) -> DmlOutline:
        return self.get_property(DmlRunPropertiesIds.Outline)

    @outline.setter
    def outline(self, value: DmlOutline) -> None:
        self.set_property(DmlRunPropertiesIds.Outline, value)

    def remove(self, propertyId: DmlRunPropertiesIds) -> None:
        self.__property_bag.remove(int(propertyId))

    def remove_all(self) -> None:
        self.__property_bag.remove_all()

    @property
    def right_to_left_flow_direction(self) -> bool:
        return self.get_property(DmlRunPropertiesIds.RightToLeftFlowDirection)

    @right_to_left_flow_direction.setter
    def right_to_left_flow_direction(self, value: bool) -> None:
        self.set_property(DmlRunPropertiesIds.RightToLeftFlowDirection, value)

    @overload
    def set_parent_properties(self, properties: 'DmlRunProperties', /) -> None: ...

    @overload
    def set_parent_properties(self, paragraph: 'DmlParagraph', textListStyles: 'DmlTextListStyles', /) -> None: ...

    def set_parent_properties(self, properties: 'DmlRunProperties | DmlParagraph', textListStyles: 'DmlTextListStyles' = ..., /) -> None:
        if textListStyles is ...:
            self.__property_bag.parent_bag_provider = DmlHierarchicalPropertyBagParentContainer(properties.__property_bag)
        else:
            self.__property_bag.parent_bag_provider = DmlRunProperties.DmlTextRunParentBagProvider(properties, textListStyles)

    def set_property(self, propertyId: DmlRunPropertiesIds, value: object) -> None:
        self.__property_bag.set_property(int(propertyId), value)

    @property
    def smart_tag_id(self) -> int:
        return self.get_property(DmlRunPropertiesIds.SmartTagID)

    @smart_tag_id.setter
    def smart_tag_id(self, value: int) -> None:
        self.set_property(DmlRunPropertiesIds.SmartTagID, value)

    @property
    def smart_tags_clean(self) -> bool:
        return self.get_property(DmlRunPropertiesIds.SmartTagsClean)

    @smart_tags_clean.setter
    def smart_tags_clean(self, value: bool) -> None:
        self.set_property(DmlRunPropertiesIds.SmartTagsClean, value)

    @property
    def spacing(self) -> DmlTextPoints:
        return self.get_property(DmlRunPropertiesIds.Spacing)

    @spacing.setter
    def spacing(self, value: DmlTextPoints) -> None:
        self.set_property(DmlRunPropertiesIds.Spacing, value)

    @property
    def strikethrough(self) -> DmlTextStrike:
        return self.get_property(DmlRunPropertiesIds.Strikethrough)

    @strikethrough.setter
    def strikethrough(self, value: DmlTextStrike) -> None:
        self.set_property(DmlRunPropertiesIds.Strikethrough, value)

    @property
    def symbol_font(self) -> DmlFont:
        return self.get_property(DmlRunPropertiesIds.SymbolFont)

    @symbol_font.setter
    def symbol_font(self, value: DmlFont) -> None:
        self.set_property(DmlRunPropertiesIds.SymbolFont, value)

    @property
    def underline(self) -> Underline:
        return self.get_property(DmlRunPropertiesIds.Underline)

    @underline.setter
    def underline(self, value: Underline) -> None:
        self.set_property(DmlRunPropertiesIds.Underline, value)

    @property
    def underline_fill(self) -> DmlFill:
        return self.get_property(DmlRunPropertiesIds.UnderlineFill)

    @underline_fill.setter
    def underline_fill(self, value: DmlFill) -> None:
        self.set_property(DmlRunPropertiesIds.UnderlineFill, value)

    @property
    def underline_fill_tx(self) -> bool:
        return self.get_property(DmlRunPropertiesIds.UnderlineFillTx)

    @underline_fill_tx.setter
    def underline_fill_tx(self, value: bool) -> None:
        self.set_property(DmlRunPropertiesIds.UnderlineFillTx, value)

    @property
    def underline_stroke(self) -> DmlOutline:
        return self.get_property(DmlRunPropertiesIds.UnderlineStroke)

    @underline_stroke.setter
    def underline_stroke(self, value: DmlOutline) -> None:
        self.set_property(DmlRunPropertiesIds.UnderlineStroke, value)

    @property
    def underline_stroke_tx(self) -> bool:
        return self.get_property(DmlRunPropertiesIds.UnderlineStrokeTx)

    @underline_stroke_tx.setter
    def underline_stroke_tx(self, value: bool) -> None:
        self.set_property(DmlRunPropertiesIds.UnderlineStrokeTx, value)

    class DmlTextRunParentBagProvider(IDmlHierarchicalPropertyBagParentProvider):
        def __init__(self, paragraph: 'DmlParagraph', textListStyles: 'DmlTextListStyles') -> None:
            self.__parent_bag: IDmlHierarchicalPropertyBag = textListStyles.get_text_list_style(paragraph.properties.level).default_run_properties._DmlRunProperties__property_bag

        def clone(self) -> IDmlHierarchicalPropertyBagParentProvider:
            lhs = copy.copy(self)
            if self.__parent_bag is not None:
                lhs.__parent_bag = self.__parent_bag.clone()
            return lhs

        @property
        def parent_bag(self) -> IDmlHierarchicalPropertyBag:
            return self.__parent_bag


DmlRunProperties._static_init()
from __future__ import annotations

import copy
from typing import overload

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybagparentprovider import IDmlHierarchicalPropertyBagParentProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.core.dml.text.dmlfontalignment import DmlFontAlignment
    from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag import DmlHierarchicalPropertyBag
    from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybagparentcontainer import DmlHierarchicalPropertyBagParentContainer
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraphpropertiesdefaults import DmlParagraphPropertiesDefaults
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraphpropertiesids import DmlParagraphPropertiesIds
    from aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbullet import DmlTextBullet
    from aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbulletcolor import DmlTextBulletColor
    from aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbulletfont import DmlTextBulletFont
    from aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbulletsize import DmlTextBulletSize
    from aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbullettype import DmlTextBulletType
    from aspose.words_foss.model.drawing.core.dml.text.dmltextspacing import DmlTextSpacing
    from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybag import IDmlHierarchicalPropertyBag
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
    from aspose.words_foss.model.text.tabstopcollection import TabStopCollection
else:
    DmlHierarchicalPropertyBag = _lazy_import(globals(), 'DmlHierarchicalPropertyBag', 'aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag', 'DmlHierarchicalPropertyBag')
    DmlHierarchicalPropertyBagParentContainer = _lazy_import(globals(), 'DmlHierarchicalPropertyBagParentContainer', 'aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybagparentcontainer', 'DmlHierarchicalPropertyBagParentContainer')
    DmlParagraphPropertiesDefaults = _lazy_import(globals(), 'DmlParagraphPropertiesDefaults', 'aspose.words_foss.model.drawing.core.dml.text.dmlparagraphpropertiesdefaults', 'DmlParagraphPropertiesDefaults')
    DmlParagraphPropertiesIds = _lazy_import(globals(), 'DmlParagraphPropertiesIds', 'aspose.words_foss.model.drawing.core.dml.text.dmlparagraphpropertiesids', 'DmlParagraphPropertiesIds')
    DmlTextBulletType = _lazy_import(globals(), 'DmlTextBulletType', 'aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbullettype', 'DmlTextBulletType')


class DmlParagraphProperties(DmlExtensionListSource):
    __default_parent_bag_provider: IDmlHierarchicalPropertyBagParentProvider

    class DmlParagraphParentBagProvider(IDmlHierarchicalPropertyBagParentProvider):
        def __init__(self, paragraphProperties: DmlParagraphProperties, textListStyles: 'DmlTextListStyles') -> None:
            self.__parent_bag: IDmlHierarchicalPropertyBag = textListStyles.get_text_list_style(paragraphProperties.level)._DmlParagraphProperties__property_bag

        def clone(self) -> IDmlHierarchicalPropertyBagParentProvider:
            lhs = copy.copy(self)
            if self.__parent_bag is not None:
                lhs.__parent_bag = self.__parent_bag.clone()
            return lhs

        @property
        def parent_bag(self) -> IDmlHierarchicalPropertyBag:
            return self.__parent_bag

    def __init__(self) -> None:
        super().__init__()
        self.__default_run_properties: 'DmlRunProperties | None' = None
        self.__has_default_run_properties: bool = False
        self.__property_bag: IDmlHierarchicalPropertyBag = DmlHierarchicalPropertyBag()
        self.__property_bag.parent_bag_provider = DmlParagraphProperties.__default_parent_bag_provider

    @property
    def alignment(self) -> ParagraphAlignment:
        return self.get_property(DmlParagraphPropertiesIds.Alignment)

    @alignment.setter
    def alignment(self, value: ParagraphAlignment) -> None:
        self.set_property(DmlParagraphPropertiesIds.Alignment, value)

    @property
    def bullet(self) -> DmlTextBullet:
        return self.get_property(DmlParagraphPropertiesIds.Bullet)

    @bullet.setter
    def bullet(self, value: DmlTextBullet) -> None:
        self.set_property(DmlParagraphPropertiesIds.Bullet, value)

    @property
    def bullet_color(self) -> DmlTextBulletColor:
        return self.get_property(DmlParagraphPropertiesIds.BulletColor)

    @bullet_color.setter
    def bullet_color(self, value: DmlTextBulletColor) -> None:
        self.set_property(DmlParagraphPropertiesIds.BulletColor, value)

    @property
    def bullet_font(self) -> DmlTextBulletFont:
        return self.get_property(DmlParagraphPropertiesIds.BulletFont)

    @bullet_font.setter
    def bullet_font(self, value: DmlTextBulletFont) -> None:
        self.set_property(DmlParagraphPropertiesIds.BulletFont, value)

    @property
    def bullet_size(self) -> DmlTextBulletSize:
        return self.get_property(DmlParagraphPropertiesIds.BulletSize)

    @bullet_size.setter
    def bullet_size(self, value: DmlTextBulletSize) -> None:
        self.set_property(DmlParagraphPropertiesIds.BulletSize, value)

    def clear(self) -> None:
        self.__property_bag.remove_all()
        self.__has_default_run_properties = False
        self.default_run_properties = None

    def clone(self) -> DmlParagraphProperties:
        lhs = copy.copy(self)
        if self.__property_bag is not None:
            lhs.__property_bag = self.__property_bag.clone()
        if self.__default_run_properties is not None:
            lhs.__default_run_properties = self.__default_run_properties.clone()
        bullet = self.get_direct_property(DmlParagraphPropertiesIds.Bullet)
        if bullet is not None:
            lhs.set_property(DmlParagraphPropertiesIds.Bullet, bullet.clone())
        bullet_color = self.get_direct_property(DmlParagraphPropertiesIds.BulletColor)
        if bullet_color is not None:
            lhs.set_property(DmlParagraphPropertiesIds.BulletColor, bullet_color.clone())
        bullet_size = self.get_direct_property(DmlParagraphPropertiesIds.BulletSize)
        if bullet_size is not None:
            lhs.set_property(DmlParagraphPropertiesIds.BulletSize, bullet_size.clone())
        bullet_font = self.get_direct_property(DmlParagraphPropertiesIds.BulletFont)
        if bullet_font is not None:
            lhs.set_property(DmlParagraphPropertiesIds.BulletFont, bullet_font.clone())
        spacing = self.get_direct_property(DmlParagraphPropertiesIds.LineSpacing)
        if spacing is not None:
            lhs.set_property(DmlParagraphPropertiesIds.LineSpacing, spacing.clone())
        spacing = self.get_direct_property(DmlParagraphPropertiesIds.SpaceAfter)
        if spacing is not None:
            lhs.set_property(DmlParagraphPropertiesIds.SpaceAfter, spacing.clone())
        spacing = self.get_direct_property(DmlParagraphPropertiesIds.SpaceBefore)
        if spacing is not None:
            lhs.set_property(DmlParagraphPropertiesIds.SpaceBefore, spacing.clone())
        tab_stops = self.get_direct_property(DmlParagraphPropertiesIds.TabList)
        if tab_stops is not None:
            lhs.set_property(DmlParagraphPropertiesIds.TabList, tab_stops.clone())
        if self.has_extensions:
            lhs.extensions = self.clone_extensions()
        return lhs

    @property
    def count(self) -> int:
        return self.__property_bag.count

    @property
    def default_run_properties(self) -> 'DmlRunProperties':
        from aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties import DmlRunProperties
        if self.__default_run_properties is None:
            self.__default_run_properties = DmlRunProperties()
        return self.__default_run_properties

    @default_run_properties.setter
    def default_run_properties(self, value: 'DmlRunProperties') -> None:
        self.__default_run_properties = value

    @property
    def default_tab_size(self) -> int:
        return self.get_property(DmlParagraphPropertiesIds.DefaultTabSize)

    @default_tab_size.setter
    def default_tab_size(self, value: int) -> None:
        self.set_property(DmlParagraphPropertiesIds.DefaultTabSize, value)

    @property
    def extensions(self) -> StringToObjDictionary[DmlExtension]:
        return self.get_property(DmlParagraphPropertiesIds.Extensions)

    @extensions.setter
    def extensions(self, value: StringToObjDictionary[DmlExtension]) -> None:
        self.set_property(DmlParagraphPropertiesIds.Extensions, value)

    @property
    def font_alignment(self) -> DmlFontAlignment:
        return self.get_property(DmlParagraphPropertiesIds.FontAlignment)

    @font_alignment.setter
    def font_alignment(self, value: DmlFontAlignment) -> None:
        self.set_property(DmlParagraphPropertiesIds.FontAlignment, value)

    def get_direct_property(self, propertyId: DmlParagraphPropertiesIds) -> object:
        return self.__property_bag.get_direct_property(int(propertyId))

    def get_property(self, propertyId: DmlParagraphPropertiesIds) -> object:
        return self.__property_bag.get_property(int(propertyId))

    @property
    def has_bullet(self) -> bool:
        return (self.bullet is not None) and (self.bullet.bullet_type != DmlTextBulletType.None_)

    @property
    def has_default_run_properties(self) -> bool:
        return self.__has_default_run_properties

    @has_default_run_properties.setter
    def has_default_run_properties(self, value: bool) -> None:
        self.__has_default_run_properties = value

    @property
    def is_east_asian_line_break_allowed(self) -> bool:
        return self.get_property(DmlParagraphPropertiesIds.IsEastAsianLineBreakAllowed)

    @is_east_asian_line_break_allowed.setter
    def is_east_asian_line_break_allowed(self, value: bool) -> None:
        self.set_property(DmlParagraphPropertiesIds.IsEastAsianLineBreakAllowed, value)

    @property
    def is_empty(self) -> bool:
        return (self.count == 0) and (not self.has_default_run_properties) and (self.default_run_properties.count == 0)

    @property
    def is_hanging_punctuation_allowed(self) -> bool:
        return self.get_property(DmlParagraphPropertiesIds.IsHangingPunctuationAllowed)

    @is_hanging_punctuation_allowed.setter
    def is_hanging_punctuation_allowed(self, value: bool) -> None:
        self.set_property(DmlParagraphPropertiesIds.IsHangingPunctuationAllowed, value)

    @property
    def is_latin_line_break_allowed(self) -> bool:
        return self.get_property(DmlParagraphPropertiesIds.IsLatinLineBreakAllowed)

    @is_latin_line_break_allowed.setter
    def is_latin_line_break_allowed(self, value: bool) -> None:
        self.set_property(DmlParagraphPropertiesIds.IsLatinLineBreakAllowed, value)

    def is_property_specified(self, attr: DmlParagraphPropertiesIds) -> bool:
        return self.__property_bag.is_property_specified(int(attr))

    @property
    def left_margin(self) -> int:
        return self.get_property(DmlParagraphPropertiesIds.LeftMargin)

    @left_margin.setter
    def left_margin(self, value: int) -> None:
        self.set_property(DmlParagraphPropertiesIds.LeftMargin, value)

    @property
    def level(self) -> int:
        return self.get_property(DmlParagraphPropertiesIds.Level)

    @level.setter
    def level(self, value: int) -> None:
        self.set_property(DmlParagraphPropertiesIds.Level, value)

    @property
    def line_spacing(self) -> DmlTextSpacing:
        return self.get_property(DmlParagraphPropertiesIds.LineSpacing)

    @line_spacing.setter
    def line_spacing(self, value: DmlTextSpacing) -> None:
        self.set_property(DmlParagraphPropertiesIds.LineSpacing, value)

    @property
    def right_margin(self) -> int:
        return self.get_property(DmlParagraphPropertiesIds.RightMargin)

    @right_margin.setter
    def right_margin(self, value: int) -> None:
        self.set_property(DmlParagraphPropertiesIds.RightMargin, value)

    @property
    def right_to_left_flow_direction(self) -> bool:
        return self.get_property(DmlParagraphPropertiesIds.RightToLeftFlowDirection)

    @right_to_left_flow_direction.setter
    def right_to_left_flow_direction(self, value: bool) -> None:
        self.set_property(DmlParagraphPropertiesIds.RightToLeftFlowDirection, value)

    @overload
    def set_parent_properties(self, textListStyles: 'DmlTextListStyles', /) -> None: ...
    @overload
    def set_parent_properties(self, parentProperties: DmlParagraphProperties, /) -> None: ...
    @overload
    def set_parent_properties(self, parentProperties: DmlParagraphPropertiesDefaults, /) -> None: ...
    @overload
    def set_parent_properties(self, parentProvider: IDmlHierarchicalPropertyBagParentProvider, /) -> None: ...
    def set_parent_properties(self, textListStyles: 'DmlTextListStyles | DmlParagraphProperties | DmlParagraphPropertiesDefaults | IDmlHierarchicalPropertyBagParentProvider', /) -> None:
        from aspose.words_foss.model.drawing.core.dml.text.dmltextliststyles import DmlTextListStyles
        if isinstance(textListStyles, DmlTextListStyles):
            self.set_parent_properties(DmlParagraphProperties.DmlParagraphParentBagProvider(self, textListStyles))
        elif isinstance(textListStyles, DmlParagraphProperties):
            self.set_parent_properties(DmlHierarchicalPropertyBagParentContainer(textListStyles.__property_bag))
        elif isinstance(textListStyles, DmlParagraphPropertiesDefaults):
            self.set_parent_properties(DmlHierarchicalPropertyBagParentContainer(textListStyles))
        else:
            self.__property_bag.parent_bag_provider = textListStyles

    def set_property(self, propertyId: DmlParagraphPropertiesIds, value: object) -> None:
        self.__property_bag.set_property(int(propertyId), value)

    @property
    def space_after(self) -> DmlTextSpacing:
        return self.get_property(DmlParagraphPropertiesIds.SpaceAfter)

    @space_after.setter
    def space_after(self, value: DmlTextSpacing) -> None:
        self.set_property(DmlParagraphPropertiesIds.SpaceAfter, value)

    @property
    def space_before(self) -> DmlTextSpacing:
        return self.get_property(DmlParagraphPropertiesIds.SpaceBefore)

    @space_before.setter
    def space_before(self, value: DmlTextSpacing) -> None:
        self.set_property(DmlParagraphPropertiesIds.SpaceBefore, value)

    @property
    def tab_list(self) -> TabStopCollection:
        return self.get_property(DmlParagraphPropertiesIds.TabList)

    @tab_list.setter
    def tab_list(self, value: TabStopCollection) -> None:
        self.set_property(DmlParagraphPropertiesIds.TabList, value)

    @property
    def text_identation(self) -> int:
        return self.get_property(DmlParagraphPropertiesIds.TextIdentation)

    @text_identation.setter
    def text_identation(self, value: int) -> None:
        self.set_property(DmlParagraphPropertiesIds.TextIdentation, value)

    @classmethod
    def _static_init(cls) -> None:
        cls.__default_parent_bag_provider = DmlHierarchicalPropertyBagParentContainer(DmlParagraphPropertiesDefaults.instance())


DmlParagraphProperties._static_init()
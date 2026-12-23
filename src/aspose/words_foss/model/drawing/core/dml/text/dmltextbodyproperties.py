from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.text.dmlautofitmode import DmlAutoFitMode
    from aspose.words_foss.model.drawing.core.dml.text.dmlflattext import DmlFlatText
    from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag import DmlHierarchicalPropertyBag
    from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybagparentcontainer import DmlHierarchicalPropertyBagParentContainer
    from aspose.words_foss.model.drawing.core.dml.text.dmlnoautofitmode import DmlNoAutoFitMode
    from aspose.words_foss.model.drawing.core.dml.text.dmlpresettextwarp import DmlPresetTextWarp
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlscene3dproperties import DmlScene3DProperties
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlshape3dproperties import DmlShape3DProperties
    from aspose.words_foss.model.drawing.core.dml.text.dmltextanchoringtype import DmlTextAnchoringType
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbodypropertiesdefaults import DmlTextBodyPropertiesDefaults
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbodypropertiesdefaultsids import DmlTextBodyPropertiesDefaultsIds
    from aspose.words_foss.model.drawing.core.dml.text.dmltextcolumnorder import DmlTextColumnOrder
    from aspose.words_foss.model.drawing.core.dml.text.dmltexthorizontaloverflowtype import DmlTextHorizontalOverflowType
    from aspose.words_foss.model.drawing.core.dml.text.dmltextverticaloverflowtype import DmlTextVerticalOverflowType
    from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybag import IDmlHierarchicalPropertyBag
    from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybagparentprovider import IDmlHierarchicalPropertyBagParentProvider
    from aspose.words_foss.model.drawing.shapetextorientation import ShapeTextOrientation
    from aspose.words_foss.model.drawing.textboxwrapmode import TextBoxWrapMode
else:
    DmlHierarchicalPropertyBag = _lazy_import(globals(), 'DmlHierarchicalPropertyBag', 'aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag', 'DmlHierarchicalPropertyBag')
    DmlHierarchicalPropertyBagParentContainer = _lazy_import(globals(), 'DmlHierarchicalPropertyBagParentContainer', 'aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybagparentcontainer', 'DmlHierarchicalPropertyBagParentContainer')
    DmlNoAutoFitMode = _lazy_import(globals(), 'DmlNoAutoFitMode', 'aspose.words_foss.model.drawing.core.dml.text.dmlnoautofitmode', 'DmlNoAutoFitMode')
    DmlPresetTextWarp = _lazy_import(globals(), 'DmlPresetTextWarp', 'aspose.words_foss.model.drawing.core.dml.text.dmlpresettextwarp', 'DmlPresetTextWarp')
    DmlTextAnchoringType = _lazy_import(globals(), 'DmlTextAnchoringType', 'aspose.words_foss.model.drawing.core.dml.text.dmltextanchoringtype', 'DmlTextAnchoringType')
    DmlTextBodyPropertiesDefaults = _lazy_import(globals(), 'DmlTextBodyPropertiesDefaults', 'aspose.words_foss.model.drawing.core.dml.text.dmltextbodypropertiesdefaults', 'DmlTextBodyPropertiesDefaults')
    DmlTextBodyPropertiesDefaultsIds = _lazy_import(globals(), 'DmlTextBodyPropertiesDefaultsIds', 'aspose.words_foss.model.drawing.core.dml.text.dmltextbodypropertiesdefaultsids', 'DmlTextBodyPropertiesDefaultsIds')
    DmlTextColumnOrder = _lazy_import(globals(), 'DmlTextColumnOrder', 'aspose.words_foss.model.drawing.core.dml.text.dmltextcolumnorder', 'DmlTextColumnOrder')
    DmlTextHorizontalOverflowType = _lazy_import(globals(), 'DmlTextHorizontalOverflowType', 'aspose.words_foss.model.drawing.core.dml.text.dmltexthorizontaloverflowtype', 'DmlTextHorizontalOverflowType')
    DmlTextVerticalOverflowType = _lazy_import(globals(), 'DmlTextVerticalOverflowType', 'aspose.words_foss.model.drawing.core.dml.text.dmltextverticaloverflowtype', 'DmlTextVerticalOverflowType')
    ShapeTextOrientation = _lazy_import(globals(), 'ShapeTextOrientation', 'aspose.words_foss.model.drawing.shapetextorientation', 'ShapeTextOrientation')
    TextBoxWrapMode = _lazy_import(globals(), 'TextBoxWrapMode', 'aspose.words_foss.model.drawing.textboxwrapmode', 'TextBoxWrapMode')


class DmlTextBodyProperties(DmlExtensionListSource):
    __default_parent_bag_provider: IDmlHierarchicalPropertyBagParentProvider

    def __init__(self) -> None:
        super().__init__()
        self.__auto_fit_mode: DmlAutoFitMode = None
        self.__flat_text: DmlFlatText = None
        self.__preset_text_wrap: DmlPresetTextWarp = None
        self.__scene_3_d_properties: DmlScene3DProperties = None
        self.__shape_3_d_properties: DmlShape3DProperties = None
        self.__property_bag: IDmlHierarchicalPropertyBag = DmlHierarchicalPropertyBag()
        self.__property_bag.parent_bag_provider = DmlTextBodyProperties.__default_parent_bag_provider

    @classmethod
    def _static_init(cls) -> None:
        cls.__default_parent_bag_provider = DmlHierarchicalPropertyBagParentContainer(
            DmlTextBodyPropertiesDefaults.instance())

    @property
    def anchor(self) -> DmlTextAnchoringType:
        return DmlTextAnchoringType(self.get_property(DmlTextBodyPropertiesDefaultsIds.Anchor))

    @anchor.setter
    def anchor(self, value: DmlTextAnchoringType) -> None:
        self.set_property(DmlTextBodyPropertiesDefaultsIds.Anchor, value)

    @property
    def anchor_center(self) -> bool:
        return bool(self.get_property(DmlTextBodyPropertiesDefaultsIds.AnchorCenter))

    @anchor_center.setter
    def anchor_center(self, value: bool) -> None:
        self.set_property(DmlTextBodyPropertiesDefaultsIds.AnchorCenter, value)

    @property
    def are_first_and_last_paragraphs_use_spacing(self) -> bool:
        return bool(self.get_property(DmlTextBodyPropertiesDefaultsIds.AreFirstAndLastParagraphsUseSpacing))

    @are_first_and_last_paragraphs_use_spacing.setter
    def are_first_and_last_paragraphs_use_spacing(self, value: bool) -> None:
        self.set_property(DmlTextBodyPropertiesDefaultsIds.AreFirstAndLastParagraphsUseSpacing, value)

    @property
    def auto_fit_mode(self) -> DmlAutoFitMode:
        if self.__auto_fit_mode is None:
            self.__auto_fit_mode = DmlNoAutoFitMode()
        return self.__auto_fit_mode

    @auto_fit_mode.setter
    def auto_fit_mode(self, value: DmlAutoFitMode) -> None:
        self.__auto_fit_mode = value

    @property
    def bottom_inset(self) -> int:
        return int(self.get_property(DmlTextBodyPropertiesDefaultsIds.BottomInset))

    @bottom_inset.setter
    def bottom_inset(self, value: int) -> None:
        self.set_property(DmlTextBodyPropertiesDefaultsIds.BottomInset, value)

    def clone(self) -> DmlTextBodyProperties:
        lhs: DmlTextBodyProperties = copy.copy(self)

        if self.__property_bag is not None:
            lhs.__property_bag = self.__property_bag.clone()

        if self.__flat_text is not None:
            lhs.__flat_text = self.__flat_text.clone()

        if self.__preset_text_wrap is not None:
            lhs.__preset_text_wrap = self.__preset_text_wrap.clone()

        if self.__auto_fit_mode is not None:
            lhs.__auto_fit_mode = self.__auto_fit_mode.clone()

        if self.__scene_3_d_properties is not None:
            lhs.__scene_3_d_properties = self.__scene_3_d_properties.clone()

        if self.__shape_3_d_properties is not None:
            lhs.__shape_3_d_properties = self.__shape_3_d_properties.clone()

        if self.has_extensions:
            lhs.extensions = self.clone_extensions()

        return lhs

    @property
    def column_number(self) -> int:
        return int(self.get_property(DmlTextBodyPropertiesDefaultsIds.ColumnNumber))

    @column_number.setter
    def column_number(self, value: int) -> None:
        # In error cases we will render in one column
        self.set_property(DmlTextBodyPropertiesDefaultsIds.ColumnNumber, 1 if value < 1 else value)

    @property
    def column_order(self) -> DmlTextColumnOrder:
        return DmlTextColumnOrder(self.get_property(DmlTextBodyPropertiesDefaultsIds.ColumnOrder))

    @column_order.setter
    def column_order(self, value: DmlTextColumnOrder) -> None:
        self.set_property(DmlTextBodyPropertiesDefaultsIds.ColumnOrder, value)

    @property
    def flat_text(self) -> DmlFlatText:
        return self.__flat_text

    @flat_text.setter
    def flat_text(self, value: DmlFlatText) -> None:
        self.__flat_text = value

    @property
    def force_anti_alias(self) -> bool:
        return bool(self.get_property(DmlTextBodyPropertiesDefaultsIds.ForceAntiAlias))

    @force_anti_alias.setter
    def force_anti_alias(self, value: bool) -> None:
        self.set_property(DmlTextBodyPropertiesDefaultsIds.ForceAntiAlias, value)

    @property
    def from_word_art(self) -> bool:
        return bool(self.get_property(DmlTextBodyPropertiesDefaultsIds.FromWordArt))

    @from_word_art.setter
    def from_word_art(self, value: bool) -> None:
        self.set_property(DmlTextBodyPropertiesDefaultsIds.FromWordArt, value)

    def get_direct_property(self, propertyId: DmlTextBodyPropertiesDefaultsIds) -> object:
        return self.__property_bag.get_direct_property(int(propertyId))

    def get_property(self, propertyId: DmlTextBodyPropertiesDefaultsIds) -> object:
        return self.__property_bag.get_property(int(propertyId))

    @property
    def has_default_rotation(self) -> bool:
        return bool(self.get_property(DmlTextBodyPropertiesDefaultsIds.HasDefaultRotation))

    @has_default_rotation.setter
    def has_default_rotation(self, value: bool) -> None:
        self.set_property(DmlTextBodyPropertiesDefaultsIds.HasDefaultRotation, value)

    @property
    def has_insets(self) -> bool:
        return (self.is_property_specified(DmlTextBodyPropertiesDefaultsIds.LeftInset)
                or self.is_property_specified(DmlTextBodyPropertiesDefaultsIds.TopInset)
                or self.is_property_specified(DmlTextBodyPropertiesDefaultsIds.RightInset)
                or self.is_property_specified(DmlTextBodyPropertiesDefaultsIds.BottomInset))

    @property
    def is_empty(self) -> bool:
        return (self.__property_bag.count == 0
                and self.__property_bag.extension_properties is None
                and self.__auto_fit_mode is None
                and self.__flat_text is None
                and not self.has_insets
                and self.__preset_text_wrap is None
                and self.__scene_3_d_properties is None
                and self.__shape_3_d_properties is None)

    def is_property_specified(self, propertyId: DmlTextBodyPropertiesDefaultsIds) -> bool:
        return self.__property_bag.is_property_specified(int(propertyId))

    @property
    def is_text_upright(self) -> bool:
        return bool(self.get_property(DmlTextBodyPropertiesDefaultsIds.IsTextUpright))

    @is_text_upright.setter
    def is_text_upright(self, value: bool) -> None:
        self.set_property(DmlTextBodyPropertiesDefaultsIds.IsTextUpright, value)

    @property
    def left_inset(self) -> int:
        return int(self.get_property(DmlTextBodyPropertiesDefaultsIds.LeftInset))

    @left_inset.setter
    def left_inset(self, value: int) -> None:
        self.set_property(DmlTextBodyPropertiesDefaultsIds.LeftInset, value)

    @property
    def preset_text_wrap(self) -> DmlPresetTextWarp:
        if self.__preset_text_wrap is None:
            self.__preset_text_wrap = DmlPresetTextWarp()
        return self.__preset_text_wrap

    @preset_text_wrap.setter
    def preset_text_wrap(self, value: DmlPresetTextWarp) -> None:
        self.__preset_text_wrap = value

    def remove(self, propertyId: DmlTextBodyPropertiesDefaultsIds) -> None:
        self.__property_bag.remove(int(propertyId))

    @property
    def right_inset(self) -> int:
        return int(self.get_property(DmlTextBodyPropertiesDefaultsIds.RightInset))

    @right_inset.setter
    def right_inset(self, value: int) -> None:
        self.set_property(DmlTextBodyPropertiesDefaultsIds.RightInset, value)

    @property
    def rotation(self) -> DmlAngle:
        return self.get_property(DmlTextBodyPropertiesDefaultsIds.Rotation)

    @rotation.setter
    def rotation(self, value: DmlAngle) -> None:
        self.set_property(DmlTextBodyPropertiesDefaultsIds.Rotation, value)

    @property
    def scene_3_d_properties(self) -> DmlScene3DProperties:
        return self.__scene_3_d_properties

    @scene_3_d_properties.setter
    def scene_3_d_properties(self, value: DmlScene3DProperties) -> None:
        self.__scene_3_d_properties = value

    def set_parent_properties(self, parentProperties: DmlTextBodyProperties) -> None:
        self.__property_bag.parent_bag_provider = DmlHierarchicalPropertyBagParentContainer(
            parentProperties.__property_bag)

    def set_property(self, propertyId: DmlTextBodyPropertiesDefaultsIds, value: object) -> None:
        self.__property_bag.set_property(int(propertyId), value)

    @property
    def shape_3_d_properties(self) -> DmlShape3DProperties:
        return self.__shape_3_d_properties

    @shape_3_d_properties.setter
    def shape_3_d_properties(self, value: DmlShape3DProperties) -> None:
        self.__shape_3_d_properties = value

    @property
    def space_between_columns(self) -> int:
        return int(self.get_property(DmlTextBodyPropertiesDefaultsIds.SpaceBetweenColumns))

    @space_between_columns.setter
    def space_between_columns(self, value: int) -> None:
        self.set_property(DmlTextBodyPropertiesDefaultsIds.SpaceBetweenColumns, value)

    @property
    def text_horizontal_overflow(self) -> DmlTextHorizontalOverflowType:
        return DmlTextHorizontalOverflowType(self.get_property(DmlTextBodyPropertiesDefaultsIds.TextHorizontalOverflow))

    @text_horizontal_overflow.setter
    def text_horizontal_overflow(self, value: DmlTextHorizontalOverflowType) -> None:
        self.set_property(DmlTextBodyPropertiesDefaultsIds.TextHorizontalOverflow, value)

    @property
    def text_orientation(self) -> ShapeTextOrientation:
        return ShapeTextOrientation(self.get_property(DmlTextBodyPropertiesDefaultsIds.TextOrientation))

    @text_orientation.setter
    def text_orientation(self, value: ShapeTextOrientation) -> None:
        self.set_property(DmlTextBodyPropertiesDefaultsIds.TextOrientation, value)

    @property
    def text_vertical_overflow(self) -> DmlTextVerticalOverflowType:
        return DmlTextVerticalOverflowType(self.get_property(DmlTextBodyPropertiesDefaultsIds.TextVerticalOverflow))

    @text_vertical_overflow.setter
    def text_vertical_overflow(self, value: DmlTextVerticalOverflowType) -> None:
        self.set_property(DmlTextBodyPropertiesDefaultsIds.TextVerticalOverflow, value)

    @property
    def text_wrapping_type(self) -> TextBoxWrapMode:
        return TextBoxWrapMode(self.get_property(DmlTextBodyPropertiesDefaultsIds.TextWrappingType))

    @text_wrapping_type.setter
    def text_wrapping_type(self, value: TextBoxWrapMode) -> None:
        self.set_property(DmlTextBodyPropertiesDefaultsIds.TextWrappingType, value)

    @property
    def top_inset(self) -> int:
        return int(self.get_property(DmlTextBodyPropertiesDefaultsIds.TopInset))

    @top_inset.setter
    def top_inset(self, value: int) -> None:
        self.set_property(DmlTextBodyPropertiesDefaultsIds.TopInset, value)

    @property
    def use_compatible_line_spacing(self) -> bool:
        return bool(self.get_property(DmlTextBodyPropertiesDefaultsIds.UseCompatibleLineSpacing))

    @use_compatible_line_spacing.setter
    def use_compatible_line_spacing(self, value: bool) -> None:
        self.set_property(DmlTextBodyPropertiesDefaultsIds.UseCompatibleLineSpacing, value)


DmlTextBodyProperties._static_init()
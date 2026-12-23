from __future__ import annotations
from aspose.foundation.base import debug
from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from aspose.words_foss.model.drawing.core.dml.fills.dmlnofill import DmlNoFill
from aspose.words_foss.model.drawing.core.dml.fills.dmlsolidfill import DmlSolidFill
from aspose.words_foss.model.drawing.core.dml.colors.dmlschemecolor import DmlSchemeColor
from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybagparentcontainer import DmlHierarchicalPropertyBagParentContainer
from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline_partial_part_1 import DmlOutline_partial_part_1
from aspose.words_foss.model.drawing.core.dml.outlines.dmloutlinepropertiesdefaults import DmlOutlinePropertiesDefaults
from aspose.words_foss.model.drawing.core.dml.outlines.dmloutlinepropertiesids import DmlOutlinePropertiesIds
from aspose.words_foss.model.drawing.core.dml.fills.idmlcolorable import IDmlColorable
from aspose.words_foss.model.drawing.core.istroke import IStroke
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.drawing.drcolor import DrColor
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill import DmlBlipFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfillstretch import DmlBlipFillStretch
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfilltile import DmlBlipFillTile
    from aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill import DmlGradientFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpatternfill import DmlPatternFill
    from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag import DmlHierarchicalPropertyBag
    from aspose.words_foss.model.drawing.core.dml.effectextent.dmloutlineeffectextentcalculator import DmlOutlineEffectExtentCalculator
    from aspose.words_foss.model.drawing.core.dml.styles.dmlshapestyle import DmlShapeStyle
    from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybag import IDmlHierarchicalPropertyBag
    from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybagparentprovider import IDmlHierarchicalPropertyBagParentProvider
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
    from aspose.words_foss.model.drawing.core.linefilltype import LineFillType
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    DmlFill = _lazy_import(globals(), 'DmlFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfill', 'DmlFill')
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')
    DmlBlipFill = _lazy_import(globals(), 'DmlBlipFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill', 'DmlBlipFill')
    DmlBlipFillStretch = _lazy_import(globals(), 'DmlBlipFillStretch', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfillstretch', 'DmlBlipFillStretch')
    DmlBlipFillTile = _lazy_import(globals(), 'DmlBlipFillTile', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfilltile', 'DmlBlipFillTile')
    DmlGradientFill = _lazy_import(globals(), 'DmlGradientFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill', 'DmlGradientFill')
    DmlPatternFill = _lazy_import(globals(), 'DmlPatternFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlpatternfill', 'DmlPatternFill')
    DmlHierarchicalPropertyBag = _lazy_import(globals(), 'DmlHierarchicalPropertyBag', 'aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag', 'DmlHierarchicalPropertyBag')
    DmlOutlineEffectExtentCalculator = _lazy_import(globals(), 'DmlOutlineEffectExtentCalculator', 'aspose.words_foss.model.drawing.core.dml.effectextent.dmloutlineeffectextentcalculator', 'DmlOutlineEffectExtentCalculator')
    LineFillType = _lazy_import(globals(), 'LineFillType', 'aspose.words_foss.model.drawing.core.linefilltype', 'LineFillType')


class DmlOutline(DmlOutline_partial_part_1, DmlExtensionListSource, IDmlColorable, IStroke):
    __default_parent_bag_provider: IDmlHierarchicalPropertyBagParentProvider = DmlHierarchicalPropertyBagParentContainer(DmlOutlinePropertiesDefaults.instance())

    def __init__(self) -> None:
        super().__init__()
        self.__property_bag: IDmlHierarchicalPropertyBag = DmlHierarchicalPropertyBag()
        self.__property_bag.parent_bag_provider = DmlOutline.__default_parent_bag_provider

    def apply_style_color(self, styleColor: DmlColor) -> None:
        if self.fill is not None:
            self.fill.apply_style_color(styleColor)

    @property
    def color_2_internal(self) -> DrColor:
        return self.fill.color_2_internal

    @color_2_internal.setter
    def color_2_internal(self, value: DrColor) -> None:
        self.create_direct_fill()

        # Color2 works only for PatternFill and GradientFill types.
        if (self.fill.dml_fill_type == DmlFillType.PatternFill) or (self.fill.dml_fill_type == DmlFillType.GradientFill):
            self.fill.color_2_internal = value

    @property
    def color_internal(self) -> DrColor:
        return self.fill.color_internal

    @color_internal.setter
    def color_internal(self, value: DrColor) -> None:
        self.create_direct_fill()
        self.fill.color_internal = value

    @property
    def color_internal_unmodified(self) -> DrColor:
        return self.fill.color_internal_unmodified

    def create_direct_fill(self) -> None:
        fill_obj = self.get_direct_property(DmlOutlinePropertiesIds.Fill)

        if fill_obj is None:
            # If direct fill is not specified we have to create new DmlFill using style fill type.
            fill_type = self.fill.dml_fill_type
            if fill_type == DmlFillType.SolidFill:
                new_fill = DmlSolidFill()
            elif fill_type == DmlFillType.PatternFill:
                new_fill = DmlPatternFill()
            elif fill_type == DmlFillType.BlipFill:
                new_fill = DmlBlipFill()
            elif fill_type == DmlFillType.GradientFill:
                new_fill = DmlGradientFill()
            else:
                new_fill = DmlSolidFill()

            self.update_effect_extent(0.0, convertutilcore.emu_to_point(self.width_in_emus))

            # Set Shape for this new fill, we need this to get color from
            # Document Themes and to reset fill for current shape.
            new_fill.parent = self.fill.parent
            self.fill = new_fill

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        other = obj

        result = True

        for property_id in DmlOutlinePropertiesIds:
            val1 = self.get_direct_property(property_id)
            val2 = other.get_direct_property(property_id)
            same = (val1 is val2) or ((val1 is not None) and bool(val1 == val2))
            result = result and same
            if not result:
                break

        return result

    @property
    def fill(self) -> DmlFill:
        return self.get_property(DmlOutlinePropertiesIds.Fill)

    @fill.setter
    def fill(self, value: DmlFill) -> None:
        self.set_property(DmlOutlinePropertiesIds.Fill, value)

    def get_direct_property(self, propertyId: DmlOutlinePropertiesIds) -> object:
        return self.__property_bag.get_direct_property(int(propertyId))

    def get_hash_code(self) -> int:
        hash_ = 0

        for property_id in DmlOutlinePropertiesIds:
            value = self.get_direct_property(property_id)
            if value is None:
                continue

            hash_ ^= hash(value)

        return hash_

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def get_property(self, propertyId: DmlOutlinePropertiesIds) -> object:
        return self.__property_bag.get_property(int(propertyId))

    @property
    def image_bytes(self) -> list[int]:
        return self.fill.image_bytes

    def is_property_specified(self, propertyId: DmlOutlinePropertiesIds) -> bool:
        return self.__property_bag.is_property_specified(int(propertyId))

    @property
    def is_weight_specified(self) -> bool:
        return self.is_property_specified(DmlOutlinePropertiesIds.WidthInEmus)

    @property
    def line_fill_type(self) -> LineFillType:
        fill_type = self.fill.dml_fill_type
        if fill_type == DmlFillType.SolidFill:
            return LineFillType.Solid
        if fill_type == DmlFillType.PatternFill:
            return LineFillType.Pattern
        if fill_type == DmlFillType.BlipFill:
            if isinstance(self.fill.blip_fill_mode, DmlBlipFillTile):
                return LineFillType.Texture

            return LineFillType.Picture

        return LineFillType.Solid

    @line_fill_type.setter
    def line_fill_type(self, value: LineFillType) -> None:
        if value == LineFillType.Pattern:
            new_fill = DmlPatternFill()
        elif value == LineFillType.Picture:
            new_fill = DmlBlipFill()
            new_fill.blip_fill_mode = DmlBlipFillStretch()
        elif value == LineFillType.Solid:
            new_fill = DmlSolidFill()
        elif value == LineFillType.Texture:
            new_fill = DmlBlipFill()
            new_fill.blip_fill_mode = DmlBlipFillTile()
        else:
            new_fill = DmlSolidFill()

        self.fill = new_fill

    @property
    def line_miter_limit(self) -> float:
        return float(self.get_property(DmlOutlinePropertiesIds.LineMiterLimit))

    @line_miter_limit.setter
    def line_miter_limit(self, value: float) -> None:
        self.set_property(DmlOutlinePropertiesIds.LineMiterLimit, float(value))

    @property
    def on(self) -> bool:
        # Return false only when the FillType equals DmlFillType.NoFill, in all other cases return true even
        # if the fill is not specified (in this case the style fill will be used).
        if (self.fill is not None) and (self.fill.dml_fill_type == DmlFillType.NoFill):
            return False

        return True

    @on.setter
    def on(self, value: bool) -> None:
        parent = self.fill.parent if self.fill is not None else None

        if value:
            if (self.fill is not None) and (self.fill.dml_fill_type == DmlFillType.NoFill):
                self.__property_bag.remove(int(DmlOutlinePropertiesIds.Fill))
                if self.fill is not None:
                    self.fill.parent = parent
        else:
            # Reduce effect extent according to outline weight.
            if (self.fill is not None) and (self.fill.dml_fill_type != DmlFillType.NoFill):
                self.update_effect_extent(convertutilcore.emu_to_point(self.width_in_emus), 0.0)

            self.fill = DmlNoFill()
            self.fill.parent = parent

    @property
    def opacity(self) -> float:
        return self.fill.opacity

    @opacity.setter
    def opacity(self, value: float) -> None:
        if (value < 0.0) or (value > 1.0):
            raise ArgumentOutOfRangeException("value")

        self.create_direct_fill()

        # If color is empty we have to get and set color from style, and then apply opacity to this color.
        if self.fill.color_internal == DrColor.Empty:
            from aspose.words_foss.model.drawing.shape import Shape

            shape = self.fill.parent
            if isinstance(shape, Shape):
                shape_base = shape.dml_node
                if shape_base.style is not None:
                    self.fill.dml_color_internal = shape_base.style.line_reference.color

        self.fill.opacity = value

    def remove(self, propertyId: DmlOutlinePropertiesIds) -> None:
        self.__property_bag.remove(int(propertyId))

    def resolve_theme_colors(self, themeProvider: IThemeProvider, dmlShapeStyle: DmlShapeStyle) -> None:
        # So far, we only resolve theme color when Outline fill is missing.
        if self.is_property_specified(DmlOutlinePropertiesIds.Fill):
            return

        # In this case, Word takes color from a corresponding DmlShapeStyle.
        if dmlShapeStyle is None:
            return

        scheme_color = dmlShapeStyle.line_reference.color
        if not isinstance(scheme_color, DmlSchemeColor):
            return

        self.fill = DmlSolidFill(scheme_color.resolve(themeProvider))

    def set_parent_properties(self, dmlParentOutline: 'DmlOutline') -> None:
        # WORDSNET-25330 Release parent in the Fill before it is replaced with a new Fill
        # in this parent properties bag to prevent possible memory leak.
        parent_bag = self.__property_bag.parent_bag_provider.parent_bag
        if parent_bag is not None:
            fill = parent_bag.get_property(int(DmlOutlinePropertiesIds.Fill))
            if isinstance(fill, DmlFill):
                fill.parent = None

        self.__property_bag.parent_bag_provider = DmlHierarchicalPropertyBagParentContainer(dmlParentOutline.__property_bag)

    def set_property(self, propertyId: DmlOutlinePropertiesIds, value: object) -> None:
        self.__property_bag.set_property(int(propertyId), value)

    @property
    def stroke_fill(self) -> DmlFill:
        return self.fill

    @stroke_fill.setter
    def stroke_fill(self, value: DmlFill) -> None:
        self.fill = value

    def update_effect_extent(self, curWeight: float, newWeight: float) -> None:
        if self.fill is None:
            return

        from aspose.words_foss.model.drawing.shape import Shape

        parent_shape = self.fill.parent
        if not isinstance(parent_shape, Shape):
            return

        default_outline_fill = DmlOutlinePropertiesDefaults.instance().get_direct_property(int(DmlOutlinePropertiesIds.Fill))

        is_outline_fill_from_shape_style = (self.get_direct_property(DmlOutlinePropertiesIds.Fill) is None) and (self.fill is not default_outline_fill)

        # There are not examples of pictures with shape styles to implement calculation of effect extents.
        # So, this condition was added to mark this limitation.
        if (not is_outline_fill_from_shape_style) or (not parent_shape.is_image):
            DmlOutlineEffectExtentCalculator.update_weight_related_effect_extent_part(parent_shape, curWeight, newWeight)
        else:
            pass

    @property
    def weight(self) -> float:
        return convertutilcore.emu_to_point(self.width_in_emus)

    @weight.setter
    def weight(self, value: float) -> None:
        if value < 0:
            raise ArgumentOutOfRangeException("value")

        # WORDSNET-14095 Add required effect extent to enable display outline of the image.
        if self.on:
            self.update_effect_extent(convertutilcore.emu_to_point(self.width_in_emus), value)

        self.width_in_emus = convertutilcore.point_to_emu(value)

    @property
    def width_in_emus(self) -> float:
        return float(self.get_property(DmlOutlinePropertiesIds.WidthInEmus))

    @width_in_emus.setter
    def width_in_emus(self, value: float) -> None:
        self.set_property(DmlOutlinePropertiesIds.WidthInEmus, float(value))
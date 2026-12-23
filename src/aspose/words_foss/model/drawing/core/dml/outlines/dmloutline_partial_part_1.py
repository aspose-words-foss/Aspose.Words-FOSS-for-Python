from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.dashstyle import DashStyle
    from aspose.words_foss.model.drawing.core.dml.outlines.dmldashtype import DmlDashType
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutlinepropertiesids import DmlOutlinePropertiesIds
else:
    DashStyle = _lazy_import(globals(), 'DashStyle', 'aspose.words_foss.model.drawing.dashstyle', 'DashStyle')
    DmlDashType = _lazy_import(globals(), 'DmlDashType', 'aspose.words_foss.model.drawing.core.dml.outlines.dmldashtype', 'DmlDashType')
    DmlOutlinePropertiesIds = _lazy_import(globals(), 'DmlOutlinePropertiesIds', 'aspose.words_foss.model.drawing.core.dml.outlines.dmloutlinepropertiesids', 'DmlOutlinePropertiesIds')

if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.words_foss.model.drawing.arrowlength import ArrowLength
    from aspose.words_foss.model.drawing.arrowtype import ArrowType
    from aspose.words_foss.model.drawing.arrowwidth import ArrowWidth
    from aspose.words_foss.model.drawing.core.dml.outlines.dmldash import DmlDash
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.core.dml.outlines.dmlheadlineendstyle import DmlHeadLineEndStyle
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.drawing.core.dml.outlines.dmltaillineendstyle import DmlTailLineEndStyle
    from aspose.words_foss.model.drawing.endcap import EndCap
    from aspose.words_foss.model.drawing.joinstyle import JoinStyle
    from aspose.words_foss.model.drawing.shapelinestyle import ShapeLineStyle


class DmlOutline_partial_part_1:
    def clone(self) -> DmlOutline:
        from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline

        lhs = DmlOutline()

        if self._DmlOutline__property_bag is not None:
            lhs._DmlOutline__property_bag = self._DmlOutline__property_bag.clone()

        if self.is_property_specified(DmlOutlinePropertiesIds.Fill):
            lhs.fill = self.fill.clone()

        if self.is_property_specified(DmlOutlinePropertiesIds.Dash):
            lhs.dash = self.dash.clone()

        if self.is_property_specified(DmlOutlinePropertiesIds.HeadLineEndStyle):
            lhs.head_line_end_style = self.head_line_end_style.clone()

        if self.is_property_specified(DmlOutlinePropertiesIds.TailLineEndStyle):
            lhs.tail_line_end_style = self.tail_line_end_style.clone()

        if self.is_property_specified(DmlOutlinePropertiesIds.Extensions):
            lhs.extensions = self.clone_extensions()

        return lhs

    def clone_if_required(self, propertiesId: DmlOutlinePropertiesIds) -> None:
        if not self.is_property_specified(propertiesId):
            if propertiesId == DmlOutlinePropertiesIds.HeadLineEndStyle:
                self.head_line_end_style = self.head_line_end_style.clone()
            elif propertiesId == DmlOutlinePropertiesIds.TailLineEndStyle:
                self.tail_line_end_style = self.tail_line_end_style.clone()

    @property
    def compound_line_type(self) -> ShapeLineStyle:
        return self.get_property(DmlOutlinePropertiesIds.CompoundLineType)

    @compound_line_type.setter
    def compound_line_type(self, value: ShapeLineStyle) -> None:
        self.set_property(DmlOutlinePropertiesIds.CompoundLineType, value)

    @property
    def dash(self) -> DmlDash:
        return self.get_property(DmlOutlinePropertiesIds.Dash)

    @dash.setter
    def dash(self, value: DmlDash) -> None:
        self.set_property(DmlOutlinePropertiesIds.Dash, value)

    @property
    def dash_style(self) -> DashStyle:
        # In case of DmlDashType.CustomDash return DashStyle.Default.
        if self.dash.dash_type == DmlDashType.PresetDash:
            return self.dash.preset

        return DashStyle.Default

    @dash_style.setter
    def dash_style(self, value: DashStyle) -> None:
        from aspose.words_foss.model.drawing.core.dml.outlines.dmlpresetdash import DmlPresetDash

        if self.is_property_specified(DmlOutlinePropertiesIds.Dash) and (self.dash.dash_type == DmlDashType.PresetDash):
            self.dash.preset = value

        # Create and set new DmlPresetDash with specified Preset value.
        dml_preset = DmlPresetDash()
        dml_preset.preset = value
        self.dash = dml_preset

    @property
    def direct_properties_count(self) -> int:
        return self._DmlOutline__property_bag.count

    @property
    def end_arrow_length(self) -> ArrowLength:
        return self.tail_line_end_style.length

    @end_arrow_length.setter
    def end_arrow_length(self, value: ArrowLength) -> None:
        self.clone_if_required(DmlOutlinePropertiesIds.TailLineEndStyle)
        self.tail_line_end_style.length = value

    @property
    def end_arrow_type(self) -> ArrowType:
        return self.tail_line_end_style.type_

    @end_arrow_type.setter
    def end_arrow_type(self, value: ArrowType) -> None:
        self.clone_if_required(DmlOutlinePropertiesIds.TailLineEndStyle)
        self.tail_line_end_style.type_ = value

    @property
    def end_arrow_width(self) -> ArrowWidth:
        return self.tail_line_end_style.width

    @end_arrow_width.setter
    def end_arrow_width(self, value: ArrowWidth) -> None:
        self.clone_if_required(DmlOutlinePropertiesIds.TailLineEndStyle)
        self.tail_line_end_style.width = value

    @property
    def end_cap(self) -> EndCap:
        return self.line_ending_cap_type

    @end_cap.setter
    def end_cap(self, value: EndCap) -> None:
        self.line_ending_cap_type = value

    @property
    def extensions(self) -> StringToObjDictionary[DmlExtension]:
        return self.get_property(DmlOutlinePropertiesIds.Extensions)

    @extensions.setter
    def extensions(self, value: StringToObjDictionary[DmlExtension]) -> None:
        self.set_property(DmlOutlinePropertiesIds.Extensions, value)

    @property
    def head_line_end_style(self) -> DmlHeadLineEndStyle:
        return self.get_property(DmlOutlinePropertiesIds.HeadLineEndStyle)

    @head_line_end_style.setter
    def head_line_end_style(self, value: DmlHeadLineEndStyle) -> None:
        self.set_property(DmlOutlinePropertiesIds.HeadLineEndStyle, value)

    @property
    def is_line_join_style_specified(self) -> bool:
        return self.is_property_specified(DmlOutlinePropertiesIds.LineJoinStyle)

    @property
    def join_style(self) -> JoinStyle:
        return self.line_join_style

    @join_style.setter
    def join_style(self, value: JoinStyle) -> None:
        self.line_join_style = value

    @property
    def line_ending_cap_type(self) -> EndCap:
        return self.get_property(DmlOutlinePropertiesIds.LineEndingCapType)

    @line_ending_cap_type.setter
    def line_ending_cap_type(self, value: EndCap) -> None:
        self.set_property(DmlOutlinePropertiesIds.LineEndingCapType, value)

    @property
    def line_join_style(self) -> JoinStyle:
        return self.get_property(DmlOutlinePropertiesIds.LineJoinStyle)

    @line_join_style.setter
    def line_join_style(self, value: JoinStyle) -> None:
        self.set_property(DmlOutlinePropertiesIds.LineJoinStyle, value)

    @property
    def line_style(self) -> ShapeLineStyle:
        return self.compound_line_type

    @line_style.setter
    def line_style(self, value: ShapeLineStyle) -> None:
        self.compound_line_type = value

    @property
    def start_arrow_length(self) -> ArrowLength:
        return self.head_line_end_style.length

    @start_arrow_length.setter
    def start_arrow_length(self, value: ArrowLength) -> None:
        self.clone_if_required(DmlOutlinePropertiesIds.HeadLineEndStyle)
        self.head_line_end_style.length = value

    @property
    def start_arrow_type(self) -> ArrowType:
        return self.head_line_end_style.type_

    @start_arrow_type.setter
    def start_arrow_type(self, value: ArrowType) -> None:
        self.clone_if_required(DmlOutlinePropertiesIds.HeadLineEndStyle)
        self.head_line_end_style.type_ = value

    @property
    def start_arrow_width(self) -> ArrowWidth:
        return self.head_line_end_style.width

    @start_arrow_width.setter
    def start_arrow_width(self, value: ArrowWidth) -> None:
        self.clone_if_required(DmlOutlinePropertiesIds.HeadLineEndStyle)
        self.head_line_end_style.width = value

    @property
    def stroke_alignment(self) -> bool:
        return self.get_property(DmlOutlinePropertiesIds.StrokeAlignment)

    @stroke_alignment.setter
    def stroke_alignment(self, value: bool) -> None:
        self.set_property(DmlOutlinePropertiesIds.StrokeAlignment, value)

    @property
    def tail_line_end_style(self) -> DmlTailLineEndStyle:
        return self.get_property(DmlOutlinePropertiesIds.TailLineEndStyle)

    @tail_line_end_style.setter
    def tail_line_end_style(self, value: DmlTailLineEndStyle) -> None:
        self.set_property(DmlOutlinePropertiesIds.TailLineEndStyle, value)
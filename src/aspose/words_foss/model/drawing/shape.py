from __future__ import annotations
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.drawing.imagedata import ImageData
from aspose.words_foss.model.drawing.core.istrokable import IStrokable
from aspose.words_foss.model.drawing.core.itextbox import ITextBox
from aspose.words_foss.model.drawing.shapebase import ShapeBase
from aspose.words_foss.model.drawing.shape_partial_part_1 import Shape_partial_part_1
from aspose.words_foss.model.drawing.shape_partial_part_2 import Shape_partial_part_2
from aspose.words_foss.model.drawing.shape_partial_part_3 import Shape_partial_part_3
from aspose.words_foss.model.drawing.shape_partial_part_4 import Shape_partial_part_4
from aspose.words_foss.model.drawing.shape_partial_part_5 import Shape_partial_part_5
from aspose.words_foss.model.drawing.shape_partial_part_6 import Shape_partial_part_6
from aspose.words_foss.model.drawing.shape_partial_part_7 import Shape_partial_part_7
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.dmlenum import has_vml_preset_geometry
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from dotnet.exceptions import InvalidOperationException
    from dotnet.exceptions import NotSupportedException
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.drawing.core.istroke import IStroke
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
    from aspose.words_foss.model.drawing.layoutflow import LayoutFlow
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.drawing.stroke import Stroke
    from aspose.words_foss.model.drawing.textbox import TextBox
    from aspose.words_foss.model.drawing.textboxwrapmode import TextBoxWrapMode
    from aspose.words_foss.model.drawing.core.vmloutline import VmlOutline
else:
    has_vml_preset_geometry = _lazy_import(globals(), 'has_vml_preset_geometry', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'has_vml_preset_geometry')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    DmlOutline = _lazy_import(globals(), 'DmlOutline', 'aspose.words_foss.model.drawing.core.dml.outlines.dmloutline', 'DmlOutline')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    LayoutFlow = _lazy_import(globals(), 'LayoutFlow', 'aspose.words_foss.model.drawing.layoutflow', 'LayoutFlow')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    Stroke = _lazy_import(globals(), 'Stroke', 'aspose.words_foss.model.drawing.stroke', 'Stroke')
    TextBox = _lazy_import(globals(), 'TextBox', 'aspose.words_foss.model.drawing.textbox', 'TextBox')
    VmlOutline = _lazy_import(globals(), 'VmlOutline', 'aspose.words_foss.model.drawing.core.vmloutline', 'VmlOutline')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.chart import Chart
    from aspose.words_foss.model.drawing.horizontalruleformat import HorizontalRuleFormat
    from aspose.words_foss.model.drawing.signatureline import SignatureLine


class Shape(Shape_partial_part_1, Shape_partial_part_2, Shape_partial_part_3, Shape_partial_part_4, Shape_partial_part_5, Shape_partial_part_6, Shape_partial_part_7, ShapeBase, ITextBox, IStrokable):
    @overload
    def __init__(self, doc: DocumentBase, /) -> None: ...
    @overload
    def __init__(self, doc: DocumentBase, markupLanguage: ShapeMarkupLanguage, /) -> None: ...
    @overload
    def __init__(self, doc: DocumentBase, shapeType: ShapeType, /) -> None: ...
    def __init__(self, doc: DocumentBase, markupLanguage: ShapeMarkupLanguage | ShapeType = ..., /) -> None:
        if isinstance(markupLanguage, ShapeType):
            shape_type = markupLanguage
            Shape.__init__(self, doc, ShapeMarkupLanguage.Vml)
            if not ShapeBase.is_allowed_shape_types(shape_type) or not has_vml_preset_geometry(shape_type):
                raise NotSupportedException("Cannot create shapes of this type.")
            self.set_shape_type(shape_type)
            return
        if markupLanguage is ...:
            markupLanguage = ShapeMarkupLanguage.Vml
        self.__stroke: Stroke = None
        self.__text_box_cache: TextBox = None
        self.__image_data_cache: ImageData = None
        self.__chart: "Chart" = None
        self.__signature_line_cache: "SignatureLine" = None
        self.__horizontal_rule_format_cache: "HorizontalRuleFormat" = None
        self.__stroke_core: IStroke = None
        ShapeBase.__init__(self, doc, markupLanguage)

    @property
    def chart(self) -> "Chart":
        from aspose.words_foss.model.drawing.charts.chart import Chart

        if self.has_chart:
            if self.__chart is None:
                self.__chart = Chart(self.dml_node)
            return self.__chart

        raise InvalidOperationException("This Shape does not have a Chart.")

    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener = ..., /) -> Node:
        if cloningListener is ...:
            return Node.clone(self, isCloneChildren)
        lhs = ShapeBase.clone(self, isCloneChildren, cloningListener)
        lhs.__stroke = None
        lhs.__stroke_core = None
        lhs.__text_box_cache = None
        lhs.__signature_line_cache = None
        lhs.__chart = None
        lhs.__image_data_cache = None
        lhs.set_fill(None)
        return lhs

    def get_theme_outline_properties(self) -> DmlOutline:

        line_reference = self.dml_node.style.line_reference
        style_matrix_index = line_reference.style_matrix_index
        theme_provider = self.document_theme

        # It seems that 0 index disables outline and also if there are no Themes inside document return
        # default outline.
        if style_matrix_index == 0 or theme_provider is None:
            outline = DmlOutline()
        else:
            outline = theme_provider.get_line_style(style_matrix_index - 1)

        outline.apply_style_color(line_reference.color)

        return outline

    @property
    def has_chart(self) -> bool:
        return (self.dml_node is not None) and (
            (self.dml_node.dml_node_type == DmlNodeType.Chart)
            or (self.dml_node.dml_node_type == DmlNodeType.ChartEx)
        )

    def has_vertical_text_flow(self) -> bool:
        layout_flow = self.layout_flow
        return layout_flow in (
            LayoutFlow.Vertical,
            LayoutFlow.TopToBottom,
            LayoutFlow.TopToBottomIdeographic,
            LayoutFlow.BottomToTop,
        )

    @property
    def has_vertical_text_flow_i_text_box(self) -> bool:
        return self.has_vertical_text_flow()

    @property
    def markup_language_i_text_box(self) -> ShapeMarkupLanguage:
        return self.markup_language

    @property
    def stroke(self) -> Stroke:
        if self.__stroke is None:
            self.__stroke = Stroke(self)
        return self.__stroke

    @property
    def stroke_core(self) -> IStroke:
        if self.__stroke_core is None:
            if self.markup_language == ShapeMarkupLanguage.Vml:
                self.__stroke_core = VmlOutline(self)
            else:
                dml_shape = self.dml_node
                dml_outline = dml_shape.outline

                if dml_shape.style is not None:
                    # Set parent properties here, because previously we have not Document Themes to achieve this.
                    dml_outline.set_parent_properties(self.get_theme_outline_properties())

                # Set Shape for outline fill, we need this to get color from
                # Document Themes and to reset fill, please see DmlFill class.
                dml_outline.fill.parent = self

                self.__stroke_core = dml_outline

        return self.__stroke_core

    @property
    def stroke_theme_provider(self) -> IThemeProvider:
        return self.document_theme

    @property
    def text_box(self) -> TextBox:
        if self.__text_box_cache is None:
            self.__text_box_cache = TextBox(self)
        return self.__text_box_cache

    @property
    def text_box_wrap_mode_i_text_box(self) -> TextBoxWrapMode:
        return self.text_box.text_box_wrap_mode

    @property
    def textbox_layout_flow_i_text_box(self) -> LayoutFlow:
        return self.layout_flow


from inspect import getattr_static as _static

Shape.__init__ = _api.keywords(_static(Shape, '__init__'), False, [['doc'], ['doc', 'markupLanguage'], ['doc', 'shapeType']])
Shape.clone = _api.keywords(_static(Shape, 'clone'), False, [['isCloneChildren', 'cloningListener'], ['isCloneChildren']])

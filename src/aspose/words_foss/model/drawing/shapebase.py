from __future__ import annotations
from aspose.words_foss.model.drawing.shapebase_partial_part_1 import ShapeBase_partial_part_1
from aspose.words_foss.model.drawing.shapebase_partial_part_2 import ShapeBase_partial_part_2
from aspose.words_foss.model.drawing.shapebase_partial_part_3 import ShapeBase_partial_part_3
from aspose.words_foss.model.drawing.shapebase_partial_part_4 import ShapeBase_partial_part_4
from aspose.words_foss.model.drawing.shapebase_partial_part_5 import ShapeBase_partial_part_5
from aspose.words_foss.model.drawing.shapebase_partial_part_6 import ShapeBase_partial_part_6
from aspose.words_foss.model.drawing.shapebase_partial_part_7 import ShapeBase_partial_part_7
from aspose.words_foss.model.drawing.shapebase_partial_part_8 import ShapeBase_partial_part_8
from aspose.words_foss.model.drawing.shapebase_partial_part_9 import ShapeBase_partial_part_9
from aspose.words_foss.model.drawing.shapebase_partial_part_10 import ShapeBase_partial_part_10
from aspose.words_foss.model.drawing.shapebase_partial_part_11 import ShapeBase_partial_part_11
from aspose.words_foss.model.drawing.shapebase_partial_part_12 import ShapeBase_partial_part_12
from aspose.words_foss.model.drawing.shapebase_partial_part_13 import ShapeBase_partial_part_13
from aspose.words_foss.model.drawing.shapebase_partial_part_14 import ShapeBase_partial_part_14
from aspose.words_foss.model.drawing.shapebase_partial_part_15 import ShapeBase_partial_part_15
from aspose.words_foss.model.drawing.shapebase_partial_part_16 import ShapeBase_partial_part_16
from aspose.words_foss.model.drawing.shapebase_partial_part_17 import ShapeBase_partial_part_17
from aspose.words_foss.model.drawing.shapebase_partial_part_18 import ShapeBase_partial_part_18
from aspose.words_foss.model.drawing.shapebase_partial_part_19 import ShapeBase_partial_part_19
from aspose.words_foss.model.nodes.compositenode import CompositeNode
from aspose.words_foss.model.drawing.core.ifillable import IFillable
from aspose.words_foss.model.drawing.core.iglow import IGlow
from aspose.words_foss.model.text.iinline import IInline
from aspose.words_foss.model.drawing.core.ireflection import IReflection
from aspose.words_foss.model.drawing.core.ishadow import IShadow
from aspose.words_foss.model.drawing.core.ishape import IShape
from aspose.words_foss.model.formatting.ishapeattrsource import IShapeAttrSource
from aspose.words_foss.model.drawing.core.isoftedge import ISoftEdge
from aspose.words_foss.model.revisions.itrackablenode import ITrackableNode
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from dotnet.drawing import PointF
    from dotnet.drawing import Size
    from dotnet.drawing import SizeF
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartusershapeanchortype import DmlChartUserShapeAnchorType
    from aspose.words_foss.model.drawing.fill import Fill
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.drawing.glowformat import GlowFormat
    from aspose.words_foss.model.drawing.core.ifill import IFill
    from aspose.words_foss.model.drawing.core.locks import Locks
    from aspose.words_foss.model.drawing.reflectionformat import ReflectionFormat
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.drawing.shadowformat import ShadowFormat
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr
    from aspose.words_foss.model.drawing.softedgeformat import SoftEdgeFormat
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    PointF = _lazy_import(globals(), 'PointF', 'dotnet.drawing', 'PointF')
    Size = _lazy_import(globals(), 'Size', 'dotnet.drawing', 'Size')
    SizeF = _lazy_import(globals(), 'SizeF', 'dotnet.drawing', 'SizeF')
    DmlChartUserShapeAnchorType = _lazy_import(globals(), 'DmlChartUserShapeAnchorType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartusershapeanchortype', 'DmlChartUserShapeAnchorType')
    GlowFormat = _lazy_import(globals(), 'GlowFormat', 'aspose.words_foss.model.drawing.glowformat', 'GlowFormat')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    ShadowFormat = _lazy_import(globals(), 'ShadowFormat', 'aspose.words_foss.model.drawing.shadowformat', 'ShadowFormat')
    ShapePr = _lazy_import(globals(), 'ShapePr', 'aspose.words_foss.model.drawing.core.shapepr', 'ShapePr')


class ShapeBase(ShapeBase_partial_part_1, ShapeBase_partial_part_2, ShapeBase_partial_part_3, ShapeBase_partial_part_4, ShapeBase_partial_part_5, ShapeBase_partial_part_6, ShapeBase_partial_part_7, ShapeBase_partial_part_8, ShapeBase_partial_part_9, ShapeBase_partial_part_10, ShapeBase_partial_part_11, ShapeBase_partial_part_12, ShapeBase_partial_part_13, ShapeBase_partial_part_14, ShapeBase_partial_part_15, ShapeBase_partial_part_16, ShapeBase_partial_part_17, ShapeBase_partial_part_18, ShapeBase_partial_part_19, CompositeNode, IInline, IShape, IShapeAttrSource, ITrackableNode, IFillable, IGlow, IReflection, ISoftEdge, IShadow):
    DefaultShapeSize: float = 216.0
    MainDrawingPatriarchShapeId: int = 0x0400
    ShapeIdClusterSize: int = 0x0400
    InvalidShapeSizeDefault: float = 50.25
    __default_percent_value: int = -10001
    __invalid_action: str = "Object doesn't support this action."

    def __init__(self, doc: DocumentBase, markupLanguage: ShapeMarkupLanguage) -> None:
        CompositeNode.__init__(self, doc)
        self.__shape_pr: ShapePr = ShapePr()
        self.__run_pr: RunPr = RunPr()
        self.__dml_shape: 'DmlShape' = None
        self.__locks_cache: Locks = None
        self.__font_cache: Font = None
        self.__dml_node: 'DmlNode' = None
        self.__graphic_data: 'Graphic' = None
        self.__anchor_type: DmlChartUserShapeAnchorType = DmlChartUserShapeAnchorType(0)
        self.__from: PointF = PointF()
        self.__to: PointF = PointF()
        self.__markup_language: ShapeMarkupLanguage = markupLanguage
        self.__textbox_id: int = 0
        self.__linked_textbox_id: int = 0
        self.__linked_textbox_seq: int = 0
        self.__hash_code_cache: int = 0
        self.__is_fallback: bool = False
        self.__effective_coord_size: Size = Size(0, 0)
        self.__bounds_for_relative_size: SizeF = SizeF(0.0, 0.0)
        self.__fill: Fill = None
        self.__fill_core: IFill = None
        self.__shadow: ShadowFormat = None
        self.__glow_format: GlowFormat = None
        self.__reflection_format: ReflectionFormat = None
        self.__soft_edge_format: SoftEdgeFormat = None
        if doc is not None:
            self.id = doc.get_next_shape_id()

    @property
    def fall_back(self) -> CompositeNode:
        ac = self.run_pr.alternate_content
        if ac is not None and ac.fall_back is not None:
            return ac.fall_back
        return None

    def fetch_shape_attr_internal(self, key: int) -> object:
        return self.fetch_shape_attr(key)

    @property
    def glow(self) -> GlowFormat:
        if self.__glow_format is None:
            self.__glow_format = GlowFormat(self)
        return self.__glow_format

    @property
    def graphic_data(self) -> 'Graphic':
        if self.__graphic_data is None:
            from aspose.words_foss.model.drawing.core.vmlnode import VmlNode
            self.__graphic_data = VmlNode(self)
        return self.__graphic_data

    @property
    def id(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.ShapeId))

    @id.setter
    def id(self, value: int) -> None:
        self.set_shape_attr_internal(shapeattr.ShapeId, value)

    @property
    def markup_language(self) -> ShapeMarkupLanguage:
        return self.__markup_language

    @property
    def rotation(self) -> float:
        return self.graphic_data.rotation

    @rotation.setter
    def rotation(self, value: float) -> None:
        self.graphic_data.rotation = value

    @property
    def run_pr(self) -> RunPr:
        return self.__run_pr

    @run_pr.setter
    def run_pr(self, value: RunPr) -> None:
        self.__run_pr = value

    @property
    def run_pr_i_inline(self) -> RunPr:
        return self.__run_pr

    @run_pr_i_inline.setter
    def run_pr_i_inline(self, value: RunPr) -> None:
        self.__run_pr = value

    def set_shape_attr_internal(self, key: int, value: object) -> None:
        self.set_shape_attr(key, value)

    @property
    def shadow_format(self) -> ShadowFormat:
        if self.__shadow is None:
            self.__shadow = ShadowFormat(self)
        return self.__shadow

    @property
    def shadow_transparency(self) -> float:
        return self.graphic_data.shadow_transparency

    @shadow_transparency.setter
    def shadow_transparency(self, value: float) -> None:
        self.graphic_data.shadow_transparency = value

    @property
    def shape_pr(self) -> ShapePr:
        return self.__shape_pr

    @shape_pr.setter
    def shape_pr(self, value: ShapePr) -> None:
        self.__shape_pr = value


from inspect import getattr_static as _static

ShapeBase.__init__ = _api.keywords(_static(ShapeBase, '__init__'), False, [['doc', 'markupLanguage']])
ShapeBase.href = _static(ShapeBase, 'h_ref')

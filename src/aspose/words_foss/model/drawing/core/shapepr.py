from __future__ import annotations
from aspose.words_foss.model.drawing.core.shapepr_partial_part_1 import ShapePr_partial_part_1
from aspose.words_foss.model.formatting.attrcollection import AttrCollection
from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.drawing.joinstyle import JoinStyle
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from aspose.words_foss.model.drawing.wraptype import WrapType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.arrowlength import ArrowLength
    from aspose.words_foss.model.drawing.arrowtype import ArrowType
    from aspose.words_foss.model.drawing.arrowwidth import ArrowWidth
    from aspose.words_foss.model.drawing.core.bwmode import BWMode
    from aspose.words_foss.model.drawing.core.calloutangle import CalloutAngle
    from aspose.words_foss.model.drawing.core.calloutdroptype import CalloutDropType
    from aspose.words_foss.model.drawing.core.callouttype import CalloutType
    from aspose.words_foss.model.drawing.core.connectionsitetype import ConnectionSiteType
    from aspose.words_foss.model.drawing.core.connectortype import ConnectorType
    from aspose.words_foss.model.drawing.dashstyle import DashStyle
    from aspose.words_foss.model.drawing.core.diagramnodekind import DiagramNodeKind
    from aspose.words_foss.model.drawing.core.diagramnodelayout import DiagramNodeLayout
    from aspose.words_foss.model.drawing.core.editas import EditAs
    from aspose.words_foss.model.drawing.endcap import EndCap
    from aspose.words_foss.model.drawing.core.filldimensiontype import FillDimensionType
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.model.drawing.fliporientation import FlipOrientation
    from aspose.words_foss.model.drawing.core.fontrotation import FontRotation
    from aspose.words_foss.model.drawing.horizontalrulealignment import HorizontalRuleAlignment
    from aspose.words_foss.model.drawing.layoutflow import LayoutFlow
    from aspose.words_foss.model.drawing.core.linefilltype import LineFillType
    from aspose.words_foss.model.drawing.ole.core.olelinktype import OleLinkType
    from aspose.words_foss.model.drawing.core.perspectivetype import PerspectiveType
    from aspose.words_foss.model.drawing.core.planetype import PlaneType
    from aspose.words_foss.model.drawing.core.presettexturecore import PresetTextureCore
    from aspose.words_foss.model.drawing.relativehorizontalsize import RelativeHorizontalSize
    from aspose.words_foss.model.drawing.relativeverticalsize import RelativeVerticalSize
    from aspose.words_foss.model.drawing.core.shadowtypecore import ShadowTypeCore
    from aspose.words_foss.model.drawing.shapelinestyle import ShapeLineStyle
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.drawing.textboxanchor import TextBoxAnchor
    from aspose.words_foss.model.drawing.textboxwrapmode import TextBoxWrapMode
    from aspose.words_foss.model.drawing.textpathalignment import TextPathAlignment
    from aspose.words_foss.model.drawing.core.threedrendermode import ThreeDRenderMode
    from aspose.words_foss.model.drawing.wrapside import WrapSide
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    ArrowLength = _lazy_import(globals(), 'ArrowLength', 'aspose.words_foss.model.drawing.arrowlength', 'ArrowLength')
    ArrowType = _lazy_import(globals(), 'ArrowType', 'aspose.words_foss.model.drawing.arrowtype', 'ArrowType')
    ArrowWidth = _lazy_import(globals(), 'ArrowWidth', 'aspose.words_foss.model.drawing.arrowwidth', 'ArrowWidth')
    BWMode = _lazy_import(globals(), 'BWMode', 'aspose.words_foss.model.drawing.core.bwmode', 'BWMode')
    CalloutAngle = _lazy_import(globals(), 'CalloutAngle', 'aspose.words_foss.model.drawing.core.calloutangle', 'CalloutAngle')
    CalloutDropType = _lazy_import(globals(), 'CalloutDropType', 'aspose.words_foss.model.drawing.core.calloutdroptype', 'CalloutDropType')
    CalloutType = _lazy_import(globals(), 'CalloutType', 'aspose.words_foss.model.drawing.core.callouttype', 'CalloutType')
    ConnectionSiteType = _lazy_import(globals(), 'ConnectionSiteType', 'aspose.words_foss.model.drawing.core.connectionsitetype', 'ConnectionSiteType')
    ConnectorType = _lazy_import(globals(), 'ConnectorType', 'aspose.words_foss.model.drawing.core.connectortype', 'ConnectorType')
    DashStyle = _lazy_import(globals(), 'DashStyle', 'aspose.words_foss.model.drawing.dashstyle', 'DashStyle')
    DiagramNodeKind = _lazy_import(globals(), 'DiagramNodeKind', 'aspose.words_foss.model.drawing.core.diagramnodekind', 'DiagramNodeKind')
    DiagramNodeLayout = _lazy_import(globals(), 'DiagramNodeLayout', 'aspose.words_foss.model.drawing.core.diagramnodelayout', 'DiagramNodeLayout')
    EditAs = _lazy_import(globals(), 'EditAs', 'aspose.words_foss.model.drawing.core.editas', 'EditAs')
    EndCap = _lazy_import(globals(), 'EndCap', 'aspose.words_foss.model.drawing.endcap', 'EndCap')
    FillDimensionType = _lazy_import(globals(), 'FillDimensionType', 'aspose.words_foss.model.drawing.core.filldimensiontype', 'FillDimensionType')
    FillTypeCore = _lazy_import(globals(), 'FillTypeCore', 'aspose.words_foss.model.drawing.core.filltypecore', 'FillTypeCore')
    FlipOrientation = _lazy_import(globals(), 'FlipOrientation', 'aspose.words_foss.model.drawing.fliporientation', 'FlipOrientation')
    FontRotation = _lazy_import(globals(), 'FontRotation', 'aspose.words_foss.model.drawing.core.fontrotation', 'FontRotation')
    HorizontalRuleAlignment = _lazy_import(globals(), 'HorizontalRuleAlignment', 'aspose.words_foss.model.drawing.horizontalrulealignment', 'HorizontalRuleAlignment')
    LayoutFlow = _lazy_import(globals(), 'LayoutFlow', 'aspose.words_foss.model.drawing.layoutflow', 'LayoutFlow')
    LineFillType = _lazy_import(globals(), 'LineFillType', 'aspose.words_foss.model.drawing.core.linefilltype', 'LineFillType')
    OleLinkType = _lazy_import(globals(), 'OleLinkType', 'aspose.words_foss.model.drawing.ole.core.olelinktype', 'OleLinkType')
    PerspectiveType = _lazy_import(globals(), 'PerspectiveType', 'aspose.words_foss.model.drawing.core.perspectivetype', 'PerspectiveType')
    PlaneType = _lazy_import(globals(), 'PlaneType', 'aspose.words_foss.model.drawing.core.planetype', 'PlaneType')
    PresetTextureCore = _lazy_import(globals(), 'PresetTextureCore', 'aspose.words_foss.model.drawing.core.presettexturecore', 'PresetTextureCore')
    RelativeHorizontalSize = _lazy_import(globals(), 'RelativeHorizontalSize', 'aspose.words_foss.model.drawing.relativehorizontalsize', 'RelativeHorizontalSize')
    RelativeVerticalSize = _lazy_import(globals(), 'RelativeVerticalSize', 'aspose.words_foss.model.drawing.relativeverticalsize', 'RelativeVerticalSize')
    ShadowTypeCore = _lazy_import(globals(), 'ShadowTypeCore', 'aspose.words_foss.model.drawing.core.shadowtypecore', 'ShadowTypeCore')
    ShapeLineStyle = _lazy_import(globals(), 'ShapeLineStyle', 'aspose.words_foss.model.drawing.shapelinestyle', 'ShapeLineStyle')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    TextBoxAnchor = _lazy_import(globals(), 'TextBoxAnchor', 'aspose.words_foss.model.drawing.textboxanchor', 'TextBoxAnchor')
    TextBoxWrapMode = _lazy_import(globals(), 'TextBoxWrapMode', 'aspose.words_foss.model.drawing.textboxwrapmode', 'TextBoxWrapMode')
    TextPathAlignment = _lazy_import(globals(), 'TextPathAlignment', 'aspose.words_foss.model.drawing.textpathalignment', 'TextPathAlignment')
    ThreeDRenderMode = _lazy_import(globals(), 'ThreeDRenderMode', 'aspose.words_foss.model.drawing.core.threedrendermode', 'ThreeDRenderMode')
    WrapSide = _lazy_import(globals(), 'WrapSide', 'aspose.words_foss.model.drawing.wrapside', 'WrapSide')


class ShapePr(ShapePr_partial_part_1, AttrCollection):
    __defaults: "ShapePr"

    BehindTextDefault: bool = False
    AnchorLockedDefault: bool = False
    AllowInCellDefault: bool = True
    HiddenDefault: bool = False
    AllowOverlapDefault: bool = True
    DmlEffectExtentLeftDefault: int = 0
    DmlEffectExtentTopDefault: int = 0
    DmlEffectExtentRightDefault: int = 0
    DmlEffectExtentBottomDefault: int = 0
    GeoTextSizeDefault: float = 36.0
    ShapeIdDefault: int = 0
    ShapeNameDefault: str = ""
    HorizontalAlignmentDefault: HorizontalAlignment = HorizontalAlignment.None_
    VerticalAlignmentDefault: VerticalAlignment = VerticalAlignment.None_
    RelativeHorizontalPositionDefault: RelativeHorizontalPosition = RelativeHorizontalPosition.Default
    RelativeVerticalPositionDefault: RelativeVerticalPosition = RelativeVerticalPosition.TextFrameDefault
    WrapTypeDefault: WrapType = WrapType.None_
    LeftDefault: float = 0.0
    TopDefault: float = 0.0
    WidthDefault: float = 0.0
    HeightDefault: float = 0.0
    LeftPercentDefault: int = 0
    TopPercentDefault: int = 0
    WidthPercentDefault: int = 0
    HeightPercentDefault: int = 0

    @classmethod
    def _static_init(cls) -> None:
        defaults = cls()
        cls.__defaults = defaults

        # Transform properties
        defaults.add(shapeattr.TransformRotation, 0)

        # Protection properties
        defaults.add(shapeattr.LockRotation, False)
        defaults.add(shapeattr.LockAspectRatio, False)
        defaults.add(shapeattr.LockPosition, False)
        defaults.add(shapeattr.LockAgainstSelect, False)
        defaults.add(shapeattr.LockCropping, False)
        defaults.add(shapeattr.LockVertices, False)
        defaults.add(shapeattr.LockText, False)
        defaults.add(shapeattr.LockAdjustHandles, False)
        defaults.add(shapeattr.LockAgainstGrouping, False)

        # Text properties
        defaults.add(shapeattr.TextboxTxid, 0)
        defaults.add(shapeattr.TextboxLeft, convertutilcore.point_to_emu(7.2))  # 1/10 inch
        defaults.add(shapeattr.TextboxRight, convertutilcore.point_to_emu(7.2))  # 1/10 inch
        defaults.add(shapeattr.TextboxTop, convertutilcore.point_to_emu(3.6))  # 1/20 inch
        defaults.add(shapeattr.TextboxBottom, convertutilcore.point_to_emu(3.6))  # 1/20 inch
        defaults.add(shapeattr.TextboxWrapMode, TextBoxWrapMode.Square)
        defaults.add(shapeattr.TextboxZoom, 0)
        defaults.add(shapeattr.TextboxAnchor, TextBoxAnchor.Top)
        defaults.add(shapeattr.TextboxLayoutFlow, LayoutFlow.Horizontal)
        defaults.add(shapeattr.TextboxFontRotation, FontRotation.Right)
        defaults.add(shapeattr.TextboxNextShapeId, 0)
        defaults.add(shapeattr.TextboxSelectText, True)
        defaults.add(shapeattr.TextboxAutoTextMargin, False)
        defaults.add(shapeattr.TextboxRotateText, False)
        defaults.add(shapeattr.TextboxFitShapeToText, False)
        defaults.add(shapeattr.TextboxFitTextToShape, False)

        # GeoText (WordArt) properties.
        defaults.add(shapeattr.GeoTextText, "")
        defaults.add(shapeattr.GeoTextRtf, "")
        defaults.add(shapeattr.GeoTextAlign, TextPathAlignment.Center)
        defaults.add(shapeattr.GeoTextSize, convertutilcore.double_to_fixed(cls.GeoTextSizeDefault))
        defaults.add(shapeattr.GeoTextSpacing, convertutilcore.double_to_fixed(1.0))
        defaults.add(shapeattr.GeoTextFont, "Arial")  # MS Word says default is null, but I don't think its good.
        defaults.add(shapeattr.GeoTextReverseRows, False)
        defaults.add(shapeattr.GeoTextOn, False)
        defaults.add(shapeattr.GeoTextVertical, False)
        defaults.add(shapeattr.GeoTextKerning, False)
        defaults.add(shapeattr.GeoTextTight, False)
        defaults.add(shapeattr.GeoTextStretch, False)
        defaults.add(shapeattr.GeoTextShrinkFit, False)
        defaults.add(shapeattr.GeoTextBestFit, False)
        defaults.add(shapeattr.GeoTextNormalize, False)
        defaults.add(shapeattr.GeoTextDxMeasure, False)
        defaults.add(shapeattr.GeoTextBold, False)
        defaults.add(shapeattr.GeoTextItalic, False)
        defaults.add(shapeattr.GeoTextUnderline, False)
        defaults.add(shapeattr.GeoTextShadow, False)
        defaults.add(shapeattr.GeoTextSmallCaps, False)
        defaults.add(shapeattr.GeoTextStrikeThrough, False)

        # Blip properties
        defaults.add(shapeattr.ImageCropTop, 0)
        defaults.add(shapeattr.ImageCropBottom, 0)
        defaults.add(shapeattr.ImageCropLeft, 0)
        defaults.add(shapeattr.ImageCropRight, 0)

        defaults.add(shapeattr.GraphicFrameExtHeight, 0)
        defaults.add(shapeattr.GraphicFrameExtWidth, 0)

        defaults.add(shapeattr.FillRectBottom, 0)
        defaults.add(shapeattr.FillRectTop, 0)
        defaults.add(shapeattr.FillRectLeft, 0)
        defaults.add(shapeattr.FillRectRight, 0)
        defaults.add(shapeattr.FillBlipName, "")

        # No defaults for ImageBlipId, ImageName, ImageNameFlags.
        # According to the SPEC it should be 0xFFFFFFFF, but in Escher color top 8 bits are special
        # and we don't handle them yet, therefore let's make it just empty color for now.
        defaults.add(shapeattr.ImageTransparent, DrColor.Empty)
        defaults.add(shapeattr.ImageContrast, convertutilcore.double_to_fixed(1.0))
        defaults.add(shapeattr.ImageBrightness, 0)
        defaults.add(shapeattr.ImageGamma, 0)
        # No default for OleTxid
        # No defaults for ImageDblCrMod, ImageFillCrMod, ImageLineCrMod
        # No defaults for ImagePrint, ImagePrintName, ImagePrintNameFlags
        defaults.add(shapeattr.ImageNoHitTest, False)
        defaults.add(shapeattr.ImageGrayScale, False)
        defaults.add(shapeattr.ImageBiLevel, False)
        defaults.add(shapeattr.ImageActive, False)

        # Geometry properties.
        defaults.add(shapeattr.GeometryVertices, None)
        defaults.add(shapeattr.GeometrySegmentInfo, None)
        defaults.add(shapeattr.GeometryAdjust1, 0)
        defaults.add(shapeattr.GeometryAdjust2, 0)
        defaults.add(shapeattr.GeometryAdjust3, 0)
        defaults.add(shapeattr.GeometryAdjust4, 0)
        defaults.add(shapeattr.GeometryAdjust5, 0)
        defaults.add(shapeattr.GeometryAdjust6, 0)
        defaults.add(shapeattr.GeometryAdjust7, 0)
        defaults.add(shapeattr.GeometryAdjust8, 0)
        defaults.add(shapeattr.GeometryAdjust9, 0)
        defaults.add(shapeattr.GeometryAdjust10, 0)
        defaults.add(shapeattr.GeometryConnectLocs, None)
        defaults.add(shapeattr.GeometryConnectAngles, None)
        defaults.add(shapeattr.GeometryXLimo, 0)
        defaults.add(shapeattr.GeometryYLimo, 0)
        defaults.add(shapeattr.GeometryHandles, None)
        defaults.add(shapeattr.GeometryFormulas, None)

        defaults.add(shapeattr.GeometryPathTextBoxRects, None)
        defaults.add(shapeattr.GeometryConnectionSiteType, ConnectionSiteType.None_)
        defaults.add(shapeattr.GeometryShadowOK, True)
        defaults.add(shapeattr.GeometryThreeDOK, True)
        defaults.add(shapeattr.GeometryLineOK, True)
        defaults.add(shapeattr.GeometryGTextOK, False)
        defaults.add(shapeattr.GeometryFillShadeShapeOK, False)
        defaults.add(shapeattr.GeometryFillOK, True)

        # Fill properties.
        defaults.add(shapeattr.FillType, FillTypeCore.Solid)
        defaults.add(shapeattr.FillColor, DrColor.White)
        defaults.add(shapeattr.FillOpacity, convertutilcore.double_to_fixed(1.0))
        defaults.add(shapeattr.FillBackColor, DrColor.White)
        defaults.add(shapeattr.FillBackOpacity, convertutilcore.double_to_fixed(1.0))
        # No default for FillCrMod, FillBlipId, FillBlipName, FillBlipNameFlags.
        # No default for FillWidth, FillHeight
        defaults.add(shapeattr.FillAngle, 0)
        defaults.add(shapeattr.FillFocus, 0)
        defaults.add(shapeattr.FillToLeft, 0)
        defaults.add(shapeattr.FillToTop, 0)
        defaults.add(shapeattr.FillToRight, 0)
        defaults.add(shapeattr.FillToBottom, 0)
        defaults.add(shapeattr.FillDimensionType, FillDimensionType.Default)
        defaults.add(shapeattr.FillShadePreset, 0)
        defaults.add(shapeattr.FillShadeColors, None)
        defaults.add(shapeattr.FillOriginX, 0)
        defaults.add(shapeattr.FillOriginY, 0)
        defaults.add(shapeattr.FillShapeOriginX, 0)
        defaults.add(shapeattr.FillShapeOriginY, 0)
        # No default FillShadeType.
        defaults.add(shapeattr.FillRecolorAsPicture, False)
        defaults.add(shapeattr.FillUseShapeAnchor, False)  # DB: Found experimentally.
        defaults.add(shapeattr.Filled, True)
        defaults.add(shapeattr.FillHitTest, True)
        defaults.add(shapeattr.FillShape, True)
        defaults.add(shapeattr.FillUseRect, False)
        defaults.add(shapeattr.FillNoFillHitTest, False)

        # Stroke properties.
        defaults.add(shapeattr.LineColor, DrColor.Black)
        defaults.add(shapeattr.LineOpacity, convertutilcore.double_to_fixed(1.0))
        defaults.add(shapeattr.LineBackColor, DrColor.White)
        defaults.add(shapeattr.LineFillType, LineFillType.Solid)
        # No default for LineFillBlipId, LineFillBlipName, LineFillBlipNameFlags.
        # No default for LineFillWidth, LineFillHeight
        defaults.add(shapeattr.LineFillDimensionType, FillDimensionType.Default)
        defaults.add(shapeattr.LineWidth, 9525)
        # No default for LineMiterLimit.
        defaults.add(shapeattr.LineStyle, ShapeLineStyle.Default)
        defaults.add(shapeattr.LineDashStyle, DashStyle.Solid)
        defaults.add(shapeattr.LineDashData, None)
        defaults.add(shapeattr.LineStartArrow, ArrowType.None_)
        defaults.add(shapeattr.LineEndArrow, ArrowType.None_)
        defaults.add(shapeattr.LineStartArrowWidth, ArrowWidth.Medium)
        defaults.add(shapeattr.LineStartArrowLength, ArrowLength.Medium)
        defaults.add(shapeattr.LineEndArrowWidth, ArrowWidth.Medium)
        defaults.add(shapeattr.LineEndArrowLength, ArrowLength.Medium)
        defaults.add(shapeattr.LineJoinStyle, JoinStyle.Round)
        defaults.add(shapeattr.LineEndCapStyle, EndCap.Default)
        defaults.add(shapeattr.LineArrowHeadsOK, False)
        defaults.add(shapeattr.LineOn, True)
        defaults.add(shapeattr.LineHitTest, True)
        defaults.add(shapeattr.LineFillShape, True)
        defaults.add(shapeattr.LineNoLineDrawDash, False)
        defaults.add(shapeattr.LineInsetPen, False)

        # Shadow properties
        defaults.add(shapeattr.ShadowType, ShadowTypeCore.Offset)
        defaults.add(shapeattr.ShadowColor, DrColor(0x80, 0x80, 0x80))
        defaults.add(shapeattr.ShadowHighlight, DrColor(0xcb, 0xcb, 0xcb))
        # No default for ShadowCrMod.
        defaults.add(shapeattr.ShadowOpacity, convertutilcore.double_to_fixed(1.0))
        defaults.add(shapeattr.ShadowOffsetX, 25400)
        defaults.add(shapeattr.ShadowOffsetY, 25400)
        defaults.add(shapeattr.ShadowSecondOffsetX, 0)
        defaults.add(shapeattr.ShadowSecondOffsetY, 0)
        defaults.add(shapeattr.ShadowScaleXtoX, convertutilcore.double_to_fixed(1.0))
        defaults.add(shapeattr.ShadowScaleYtoX, 0)
        defaults.add(shapeattr.ShadowScaleXtoY, 0)
        defaults.add(shapeattr.ShadowScaleYtoY, convertutilcore.double_to_fixed(1.0))
        defaults.add(shapeattr.ShadowPerspectiveX, 0)
        defaults.add(shapeattr.ShadowPerspectiveY, 0)
        defaults.add(shapeattr.ShadowWeight, 256)
        defaults.add(shapeattr.ShadowOriginX, 0)
        defaults.add(shapeattr.ShadowOriginY, 0)
        defaults.add(shapeattr.ShadowOn, False)
        defaults.add(shapeattr.ShadowObscured, False)

        # Perspective properties
        defaults.add(shapeattr.PerspectiveType, PerspectiveType.Shape)
        defaults.add(shapeattr.PerspectiveOffsetX, 0)
        defaults.add(shapeattr.PerspectiveOffsetY, 0)
        defaults.add(shapeattr.PerspectiveScaleXToX, 65536)
        defaults.add(shapeattr.PerspectiveScaleYToX, 0)
        defaults.add(shapeattr.PerspectiveScaleXToY, 0)
        defaults.add(shapeattr.PerspectiveScaleYToY, 65536)
        defaults.add(shapeattr.PerspectiveX, 0)
        defaults.add(shapeattr.PerspectiveY, 0)
        defaults.add(shapeattr.PerspectiveWeight, 256)
        defaults.add(shapeattr.PerspectiveOriginX, 32768)
        defaults.add(shapeattr.PerspectiveOriginY, 32768)
        defaults.add(shapeattr.PerspectiveOn, False)

        # 3D object properties
        defaults.add(shapeattr.TDSpecularAmount, 0)
        defaults.add(shapeattr.TDDiffuseAmount, 65536)
        defaults.add(shapeattr.TDShininess, 5)
        defaults.add(shapeattr.TDEdgeThickness, 12700)
        defaults.add(shapeattr.TDExtrudeForward, 0)
        defaults.add(shapeattr.TDExtrudeBackward, 457200)
        # See "[MS-OI29500] 2.1.1799 Part 4 Section 14.2.2.11, extrusion (3D Extrusion)".
        # Word does not support the plane attribute.
        defaults.add(shapeattr.TDExtrudePlane, PlaneType.XY)
        # According to the spec the default is 0x100000F7, but we can't represent this in the model yet.
        defaults.add(shapeattr.TDExtrusionColor, DrColor.Empty)
        # According to the spec the default is 0x20000000, but we can't represent this in the model yet.
        defaults.add(shapeattr.TDCrMod, DrColor.Empty)
        defaults.add(shapeattr.TDOn, False)
        defaults.add(shapeattr.TDMetallic, False)
        defaults.add(shapeattr.TDUseExtrusionColor, False)
        defaults.add(shapeattr.TDLightFace, True)

        # 3D style properties
        defaults.add(shapeattr.TDRotationAngleY, 0)
        defaults.add(shapeattr.TDRotationAngleX, 0)
        defaults.add(shapeattr.TDRotationAxisX, 100)
        defaults.add(shapeattr.TDRotationAxisY, 0)
        defaults.add(shapeattr.TDRotationAxisZ, 0)
        defaults.add(shapeattr.TDRotationAngle, 0)
        defaults.add(shapeattr.TDRotationCenterX, 0)
        defaults.add(shapeattr.TDRotationCenterY, 0)
        defaults.add(shapeattr.TDRotationCenterZ, 0)
        defaults.add(shapeattr.TDRenderMode, ThreeDRenderMode.FullRender)
        defaults.add(shapeattr.TDTolerance, 30000)
        defaults.add(shapeattr.TDViewpointX, 1250000)
        defaults.add(shapeattr.TDViewpointY, -1250000)
        defaults.add(shapeattr.TDViewpointZ, 9000000)
        defaults.add(shapeattr.TDOriginX, 32768)
        defaults.add(shapeattr.TDOriginY, -32768)
        defaults.add(shapeattr.TDSkewAngle, -8847360)
        defaults.add(shapeattr.TDSkewAmount, 50)
        defaults.add(shapeattr.TDAmbientIntensity, 20000)
        defaults.add(shapeattr.TDKeyX, 50000)
        defaults.add(shapeattr.TDKeyY, 0)
        defaults.add(shapeattr.TDKeyZ, 10000)
        defaults.add(shapeattr.TDKeyIntensity, 38000)
        defaults.add(shapeattr.TDFillX, -50000)
        defaults.add(shapeattr.TDFillY, 0)
        defaults.add(shapeattr.TDFillZ, 10000)
        defaults.add(shapeattr.TDFillIntensity, 38000)
        defaults.add(shapeattr.TDConstrainRotation, True)
        defaults.add(shapeattr.TDRotationCenterAuto, False)
        defaults.add(shapeattr.TDParallel, True)
        defaults.add(shapeattr.TDKeyHarsh, True)
        defaults.add(shapeattr.TDFillHarsh, False)

        # Shape properties (non group shape only)
        defaults.add(shapeattr.ConnectorType, ConnectorType.None_)
        defaults.add(shapeattr.BWMode, BWMode.Default)
        defaults.add(shapeattr.BWPure, BWMode.Default)
        defaults.add(shapeattr.BWNormal, BWMode.Default)
        defaults.add(shapeattr.DiagramNodeLayout, DiagramNodeLayout.Standard)
        defaults.add(shapeattr.DiagramNodeKind, DiagramNodeKind.Node)
        defaults.add(shapeattr.OleIcon, False)
        defaults.add(shapeattr.PreferRelativeResize, False)
        defaults.add(shapeattr.LockShapeType, False)
        defaults.add(shapeattr.DeleteAttachedObject, False)
        # No default for Background.

        # Callout properties
        defaults.add(shapeattr.CalloutType, CalloutType.TwoSegment)
        defaults.add(shapeattr.CalloutGap, convertutilcore.point_to_emu(6))  # 1/12 inch.
        defaults.add(shapeattr.CalloutAngle, CalloutAngle.Any)
        defaults.add(shapeattr.CalloutDropType, CalloutDropType.Specified)
        defaults.add(shapeattr.CalloutDropDistance, convertutilcore.point_to_emu(9))
        defaults.add(shapeattr.CalloutLength, 0)
        defaults.add(shapeattr.CalloutOn, False)
        defaults.add(shapeattr.CalloutAccentBar, False)
        defaults.add(shapeattr.CalloutTextBorder, True)
        defaults.add(shapeattr.CalloutMinusX, False)
        defaults.add(shapeattr.CalloutMinusY, False)
        defaults.add(shapeattr.CalloutDropAuto, False)
        defaults.add(shapeattr.CalloutLengthSpecified, False)

        # Group shape properties (applicable to normal and group shapes).
        defaults.add(shapeattr.ShapeName, cls.ShapeNameDefault)
        defaults.add(shapeattr.ShapeDescription, "")
        defaults.add(shapeattr.ShapeTitle, "")
        defaults.add(shapeattr.HyperlinkAddress, "")
        defaults.add(shapeattr.WrapPolygonVertices, None)
        defaults.add(shapeattr.DistanceLeft, convertutilcore.point_to_emu(9))  # 1/8inch
        defaults.add(shapeattr.DistanceTop, 0)
        defaults.add(shapeattr.DistanceRight, convertutilcore.point_to_emu(9))  # 1/8inch
        defaults.add(shapeattr.DistanceBottom, 0)
        defaults.add(shapeattr.ScreenTip, "")
        defaults.add(shapeattr.ScriptText, "")
        defaults.add(shapeattr.HorizontalAlignment, cls.HorizontalAlignmentDefault)
        defaults.add(shapeattr.VerticalAlignment, cls.VerticalAlignmentDefault)
        defaults.add(shapeattr.RelativeHorizontalPosition, cls.RelativeHorizontalPositionDefault)
        defaults.add(shapeattr.RelativeVerticalPosition, cls.RelativeVerticalPositionDefault)
        # No default for BorderXXXColor
        defaults.add(shapeattr.HRPct, 1000)
        defaults.add(shapeattr.HRAlign, HorizontalRuleAlignment.Left)
        # No default for HRHeight and HRWidth because we don't have them in the model.
        defaults.add(shapeattr.ScriptType, "")
        defaults.add(shapeattr.AllowInCell, cls.AllowInCellDefault)
        defaults.add(shapeattr.PictureBullet, False)
        defaults.add(shapeattr.HRStandard, False)
        defaults.add(shapeattr.HRNoShade, False)
        defaults.add(shapeattr.HROn, False)
        defaults.add(shapeattr.AllowOverlap, cls.AllowOverlapDefault)
        defaults.add(shapeattr.ReallyHidden, False)
        defaults.add(shapeattr.ScriptAnchor, False)
        defaults.add(shapeattr.EditedWrap, False)
        defaults.add(shapeattr.BehindText, cls.BehindTextDefault)
        defaults.add(shapeattr.OnDblClickNotify, False)
        defaults.add(shapeattr.Button, False)
        defaults.add(shapeattr.OneD, False)
        defaults.add(shapeattr.Hidden, cls.HiddenDefault)
        defaults.add(shapeattr.Print, True)

        # Diagram attributes.
        defaults.add(shapeattr.EditAs, EditAs.Group)
        defaults.add(shapeattr.DiagramStyle, 0)
        defaults.add(shapeattr.DiagramRelationsTable, None)
        defaults.add(shapeattr.DiagramScaleX, convertutilcore.double_to_fixed(1.0))
        defaults.add(shapeattr.DiagramScaleY, convertutilcore.double_to_fixed(1.0))
        defaults.add(shapeattr.DiagramFontSize, 12)
        defaults.add(shapeattr.DiagramConstrainBounds, None)
        defaults.add(shapeattr.DiagramBaseTextScale, convertutilcore.double_to_fixed(1.0))
        defaults.add(shapeattr.DiagramAutoFormat, False)
        defaults.add(shapeattr.DiagramReverse, False)
        defaults.add(shapeattr.DiagramAutoLayout, False)
        defaults.add(shapeattr.PseudoInline, False)

        # Attributes that are not like normal properties in Escher.
        defaults.add(shapeattr.Flip, FlipOrientation.None_)
        defaults.add(shapeattr.WrapType, cls.WrapTypeDefault)
        defaults.add(shapeattr.WrapSide, WrapSide.Default)
        defaults.add(shapeattr.AnchorLocked, cls.AnchorLockedDefault)
        defaults.add(shapeattr.CoordOriginX, 0)
        defaults.add(shapeattr.CoordOriginY, 0)
        # This is the default value for coord size for all shapes except group. For group it is 1000.
        # I think it is okay to have only one default value here because all requests for coord size
        # when it is missing, will actually be satisfied from the shape definitions resource.
        defaults.add(shapeattr.CoordSizeWidth, 21600)
        defaults.add(shapeattr.CoordSizeHeight, 21600)
        defaults.add(shapeattr.ImageBytes, None)
        defaults.add(shapeattr.ImageTitle, "")
        defaults.add(shapeattr.ImageSourceFullName, "")
        defaults.add(shapeattr.BorderTop, Border())
        defaults.add(shapeattr.BorderLeft, Border())
        defaults.add(shapeattr.BorderBottom, Border())
        defaults.add(shapeattr.BorderRight, Border())
        defaults.add(shapeattr.LineImageBytes, None)
        defaults.add(shapeattr.FillImageBytes, None)
        defaults.add(shapeattr.OleObject, None)
        defaults.add(shapeattr.OleProgID, "")
        defaults.add(shapeattr.OleSourceFullName, "")
        defaults.add(shapeattr.OleSourceItem, "")
        defaults.add(shapeattr.OleAutoUpdate, False)
        defaults.add(shapeattr.OleLocked, False)
        defaults.add(shapeattr.OleLinkType, OleLinkType.Picture)
        defaults.add(shapeattr.OleFormatUpdateType, 0)
        defaults.add(shapeattr.HyperlinkTarget, "")
        defaults.add(shapeattr.LineFillPresetTexture, PresetTextureCore.Custom)
        defaults.add(shapeattr.FillPresetTexture, PresetTextureCore.Custom)
        defaults.add(shapeattr.ShapeId, cls.ShapeIdDefault)
        defaults.add(shapeattr.Left, cls.LeftDefault)
        defaults.add(shapeattr.Top, cls.TopDefault)
        defaults.add(shapeattr.Width, cls.WidthDefault)
        defaults.add(shapeattr.Height, cls.HeightDefault)
        defaults.add(shapeattr.LeftPercent, cls.LeftPercentDefault)
        defaults.add(shapeattr.TopPercent, cls.TopPercentDefault)
        defaults.add(shapeattr.WidthPercent, cls.WidthPercentDefault)
        defaults.add(shapeattr.HeightPercent, cls.HeightPercentDefault)
        defaults.add(shapeattr.RelativeWidth, RelativeHorizontalSize.Default)
        defaults.add(shapeattr.RelativeHeight, RelativeVerticalSize.Default)
        defaults.add(shapeattr.ZOrder, 0)
        defaults.add(shapeattr.ShapeType, ShapeType.NonPrimitive)
        defaults.add(shapeattr.InkAnnotation, False)
        defaults.add(shapeattr.DmlEffectExtentBottom, 0)
        defaults.add(shapeattr.DmlEffectExtentLeft, 0)
        defaults.add(shapeattr.DmlEffectExtentRight, 0)
        defaults.add(shapeattr.DmlEffectExtentTop, 0)

        defaults.add(shapeattr.SigSetupAddlXml, None)
        defaults.add(shapeattr.SigSetupAllowComments, False)
        defaults.add(shapeattr.SigSetupId, None)
        defaults.add(shapeattr.IsSignatureLine, False)
        defaults.add(shapeattr.SigSetupProvId, None)
        defaults.add(shapeattr.SigSetupShowSignDate, True)
        defaults.add(shapeattr.SigSetupSignInst, None)
        defaults.add(shapeattr.SigSetupSignInstSet, False)
        defaults.add(shapeattr.SigSetupProvUrl, None)
        defaults.add(shapeattr.SigSetupSuggSigner, None)
        defaults.add(shapeattr.SigSetupSuggSigner2, None)
        defaults.add(shapeattr.SigSetupSuggSignerEmail, None)

        defaults.add(shapeattr.Sys_LayoutWidth, cls.WidthDefault)
        defaults.add(shapeattr.Sys_LayoutHeight, cls.HeightDefault)


ShapePr._static_init()
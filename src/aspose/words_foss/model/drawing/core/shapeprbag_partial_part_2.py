from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')


class ShapePrBag_partial_part_2:
    def fill_cases_1(self, key: int, value: object) -> bool:
        match key:
            case shapeattr.TransformRotation:
                self.TransformRotation = value
            case shapeattr.LockAgainstUngrouping:
                self.LockAgainstUngrouping = value
            case shapeattr.LockRotation:
                self.LockRotation = value
            case shapeattr.LockAspectRatio:
                self.LockAspectRatio = value
            case shapeattr.LockPosition:
                self.LockPosition = value
            case shapeattr.LockAgainstSelect:
                self.LockAgainstSelect = value
            case shapeattr.LockCropping:
                self.LockCropping = value
            case shapeattr.LockVertices:
                self.LockVertices = value
            case shapeattr.LockText:
                self.LockText = value
            case shapeattr.LockAdjustHandles:
                self.LockAdjustHandles = value
            case shapeattr.LockAgainstGrouping:
                self.LockAgainstGrouping = value
            case shapeattr.TextboxTxid:
                self.TextboxTxid = value
            case shapeattr.TextboxLeft:
                self.TextboxLeft = value
            case shapeattr.TextboxTop:
                self.TextboxTop = value
            case shapeattr.TextboxRight:
                self.TextboxRight = value
            case shapeattr.TextboxBottom:
                self.TextboxBottom = value
            case shapeattr.TextboxWrapMode:
                self.TextboxWrapMode = value
            case shapeattr.TextboxZoom:
                self.TextboxZoom = value
            case shapeattr.TextboxAnchor:
                self.TextboxAnchor = value
            case shapeattr.TextboxLayoutFlow:
                self.TextboxLayoutFlow = value
            case shapeattr.TextboxFontRotation:
                self.TextboxFontRotation = value
            case shapeattr.TextboxNextShapeId:
                self.TextboxNextShapeId = value
            case shapeattr.TextDirection:
                self.TextDirection = value
            case shapeattr.TextboxColumns:
                self.TextboxColumns = value
            case shapeattr.TextboxColumnMargin:
                self.TextboxColumnMargin = value
            case shapeattr.Sys_TextboxNextShapeIdRaw:
                self.TextboxNextShapeIdRaw = value
            case shapeattr.TextboxSelectText:
                self.TextboxSelectText = value
            case shapeattr.TextboxAutoTextMargin:
                self.TextboxAutoTextMargin = value
            case shapeattr.TextboxRotateText:
                self.TextboxRotateText = value
            case shapeattr.TextboxFitShapeToText:
                self.TextboxFitShapeToText = value
            case shapeattr.TextboxFitTextToShape:
                self.TextboxFitTextToShape = value
            case shapeattr.GeoTextText:
                self.GeoTextText = value
            case shapeattr.GeoTextRtf:
                self.GeoTextRtf = value
            case shapeattr.GeoTextAlign:
                self.GeoTextAlign = value
            case shapeattr.GeoTextSize:
                self.GeoTextSize = value
            case shapeattr.GeoTextSpacing:
                self.GeoTextSpacing = value
            case shapeattr.GeoTextFont:
                self.GeoTextFont = value
            case shapeattr.GeoTextCssFont:
                self.GeoTextCssFont = value
            case shapeattr.GeoTextReverseRows:
                self.GeoTextReverseRows = value
            case shapeattr.GeoTextOn:
                self.GeoTextOn = value
            case shapeattr.GeoTextVertical:
                self.GeoTextVertical = value
            case shapeattr.GeoTextKerning:
                self.GeoTextKerning = value
            case shapeattr.GeoTextTight:
                self.GeoTextTight = value
            case shapeattr.GeoTextStretch:
                self.GeoTextStretch = value
            case shapeattr.GeoTextShrinkFit:
                self.GeoTextShrinkFit = value
            case shapeattr.GeoTextBestFit:
                self.GeoTextBestFit = value
            case shapeattr.GeoTextNormalize:
                self.GeoTextNormalize = value
            case shapeattr.GeoTextDxMeasure:
                self.GeoTextDxMeasure = value
            case shapeattr.GeoTextBold:
                self.GeoTextBold = value
            case shapeattr.GeoTextItalic:
                self.GeoTextItalic = value
            case shapeattr.GeoTextUnderline:
                self.GeoTextUnderline = value
            case shapeattr.GeoTextShadow:
                self.GeoTextShadow = value
            case shapeattr.GeoTextSmallCaps:
                self.GeoTextSmallCaps = value
            case shapeattr.GeoTextStrikeThrough:
                self.GeoTextStrikeThrough = value
            case shapeattr.ImageCropTop:
                self.ImageCropTop = value
            case shapeattr.ImageCropBottom:
                self.ImageCropBottom = value
            case shapeattr.ImageCropLeft:
                self.ImageCropLeft = value
            case shapeattr.ImageCropRight:
                self.ImageCropRight = value
            case shapeattr.GraphicFrameExtWidth:
                self.GraphicFrameExtWidth = value
            case shapeattr.GraphicFrameExtHeight:
                self.GraphicFrameExtHeight = value
            case shapeattr.ImageTransparent:
                self.ImageTransparent = value
            case shapeattr.ImageContrast:
                self.ImageContrast = value
            case shapeattr.ImageBrightness:
                self.ImageBrightness = value
            case shapeattr.ImageGamma:
                self.ImageGamma = value
            case shapeattr.OleTxid:
                self.OleTxid = value
            case shapeattr.ImageDblCrMod:
                self.ImageDblCrMod = value
            case shapeattr.ImageFillCrMod:
                self.ImageFillCrMod = value
            case shapeattr.ImageLineCrMod:
                self.ImageLineCrMod = value
            case shapeattr.ImageTransparentExt:
                self.ImageTransparentExt = value
            case shapeattr.ImageTransparentExtMod:
                self.ImageTransparentExtMod = value
            case shapeattr.ImageRecolor:
                self.ImageRecolor = value
            case shapeattr.ImageRecolorExt:
                self.ImageRecolorExt = value
            case shapeattr.Undocumented284:
                self.Undocumented284 = value
            case shapeattr.ImageRecolorExtCrMod:
                self.ImageRecolorExtCrMod = value
            case shapeattr.Undocumented286:
                self.Undocumented286 = value
            case shapeattr.Undocumented287:
                self.Undocumented287 = value
            case shapeattr.ImagePreserveGrays:
                self.ImagePreserveGrays = value
            case shapeattr.ImageNoHitTest:
                self.ImageNoHitTest = value
            case shapeattr.ImageGrayScale:
                self.ImageGrayScale = value
            case shapeattr.ImageBiLevel:
                self.ImageBiLevel = value
            case shapeattr.ImageActive:
                self.ImageActive = value
            case shapeattr.GeometryVertices:
                self.GeometryVertices = value
            case shapeattr.GeometrySegmentInfo:
                self.GeometrySegmentInfo = value
            case shapeattr.GeometryAdjust1:
                self.GeometryAdjust1 = value
            case shapeattr.GeometryAdjust2:
                self.GeometryAdjust2 = value
            case shapeattr.GeometryAdjust3:
                self.GeometryAdjust3 = value
            case shapeattr.GeometryAdjust4:
                self.GeometryAdjust4 = value
            case shapeattr.GeometryAdjust5:
                self.GeometryAdjust5 = value
            case shapeattr.GeometryAdjust6:
                self.GeometryAdjust6 = value
            case shapeattr.GeometryAdjust7:
                self.GeometryAdjust7 = value
            case shapeattr.GeometryAdjust8:
                self.GeometryAdjust8 = value
            case shapeattr.GeometryAdjust9:
                self.GeometryAdjust9 = value
            case shapeattr.GeometryAdjust10:
                self.GeometryAdjust10 = value
            case shapeattr.GeometryConnectLocs:
                self.GeometryConnectLocs = value
            case shapeattr.GeometryConnectAngles:
                self.GeometryConnectAngles = value
            case shapeattr.GeometryXLimo:
                self.GeometryXLimo = value
            case shapeattr.GeometryYLimo:
                self.GeometryYLimo = value
            case shapeattr.GeometryHandles:
                self.GeometryHandles = value
            case shapeattr.GeometryFormulas:
                self.GeometryFormulas = value
            case shapeattr.GeometryPathTextBoxRects:
                self.GeometryPathTextBoxRects = value
            case shapeattr.GeometryConnectionSiteType:
                self.GeometryConnectionSiteType = value
            case shapeattr.GeometryShadowOK:
                self.GeometryShadowOK = value
            case shapeattr.GeometryThreeDOK:
                self.GeometryThreeDOK = value
            case shapeattr.GeometryLineOK:
                self.GeometryLineOK = value
            case shapeattr.GeometryGTextOK:
                self.GeometryGTextOK = value
            case shapeattr.GeometryFillShadeShapeOK:
                self.GeometryFillShadeShapeOK = value
            case shapeattr.GeometryFillOK:
                self.GeometryFillOK = value
            case shapeattr.FillType:
                self.FillType = value
            case shapeattr.FillColor:
                self.FillColor = value
            case shapeattr.FillOpacity:
                self.FillOpacity = value
            case shapeattr.FillBackColor:
                self.FillBackColor = value
            case shapeattr.FillBackOpacity:
                self.FillBackOpacity = value
            case shapeattr.FillCrMod:
                self.FillCrMod = value
            case shapeattr.FillBlipName:
                self.FillBlipName = value
            case shapeattr.FillBlipNameFlags:
                self.FillBlipNameFlags = value
            case shapeattr.FillWidth:
                self.FillWidth = value
            case shapeattr.FillHeight:
                self.FillHeight = value
            case shapeattr.FillAngle:
                self.FillAngle = value
            case shapeattr.FillFocus:
                self.FillFocus = value
            case shapeattr.FillToLeft:
                self.FillToLeft = value
            case shapeattr.FillToTop:
                self.FillToTop = value
            case shapeattr.FillToRight:
                self.FillToRight = value
            case shapeattr.FillToBottom:
                self.FillToBottom = value
            case shapeattr.FillRectLeft:
                self.FillRectLeft = value
            case shapeattr.FillRectTop:
                self.FillRectTop = value
            case shapeattr.FillRectRight:
                self.FillRectRight = value
            case shapeattr.FillRectBottom:
                self.FillRectBottom = value
            case shapeattr.FillDimensionType:
                self.FillDimensionType = value
            case shapeattr.FillShadePreset:
                self.FillShadePreset = value
            case shapeattr.FillShadeColors:
                self.FillShadeColors = value
            case shapeattr.FillOriginX:
                self.FillOriginX = value
            case shapeattr.FillOriginY:
                self.FillOriginY = value
            case shapeattr.FillShapeOriginX:
                self.FillShapeOriginX = value
            case shapeattr.FillShapeOriginY:
                self.FillShapeOriginY = value
            case shapeattr.FillShadeType:
                self.FillShadeType = value
            case shapeattr.FillColorExt:
                self.FillColorExt = value
            case shapeattr.FillColorExtCMY:
                self.FillColorExtCMY = value
            case shapeattr.FillColorExtMod:
                self.FillColorExtMod = value
            case shapeattr.Undocumented417:
                self.Undocumented417 = value
            case shapeattr.FillBackColorExt:
                self.FillBackColorExt = value
            case shapeattr.FillBackColorExtCMY:
                self.FillBackColorExtCMY = value
            case shapeattr.FillBackColorExtMod:
                self.FillBackColorExtMod = value
            case shapeattr.Undocumented421:
                self.Undocumented421 = value
            case shapeattr.FillColorExtK:
                self.FillColorExtK = value
            case shapeattr.FillBackColorExtK:
                self.FillBackColorExtK = value
            case shapeattr.FillRecolorAsPicture:
                self.FillRecolorAsPicture = value
            case shapeattr.FillUseShapeAnchor:
                self.FillUseShapeAnchor = value
            case shapeattr.Filled:
                self.Filled = value
            case shapeattr.FillHitTest:
                self.FillHitTest = value
            case shapeattr.FillShape:
                self.FillShape = value
            case shapeattr.FillUseRect:
                self.FillUseRect = value
            case shapeattr.FillNoFillHitTest:
                self.FillNoFillHitTest = value
            case shapeattr.LineColor:
                self.LineColor = value
            case shapeattr.LineOpacity:
                self.LineOpacity = value
            case shapeattr.LineBackColor:
                self.LineBackColor = value
            case shapeattr.LineCrMod:
                self.LineCrMod = value
            case _:
                return False
        return True
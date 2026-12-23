from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')


class ShapePrBag_partial_part_4:
    def fill_cases_3(self, key: int, value: object) -> bool:
        match key:
            case shapeattr.CalloutOn:
                self.CalloutOn = value
            case shapeattr.CalloutAccentBar:
                self.CalloutAccentBar = value
            case shapeattr.CalloutTextBorder:
                self.CalloutTextBorder = value
            case shapeattr.CalloutMinusX:
                self.CalloutMinusX = value
            case shapeattr.CalloutMinusY:
                self.CalloutMinusY = value
            case shapeattr.CalloutDropAuto:
                self.CalloutDropAuto = value
            case shapeattr.CalloutLengthSpecified:
                self.CalloutLengthSpecified = value
            case shapeattr.ShapeName:
                self.ShapeName = value
            case shapeattr.ShapeDescription:
                self.ShapeDescription = value
            case shapeattr.ShapeTitle:
                self.ShapeTitle = value
            case shapeattr.HyperlinkAddress:
                self.HyperlinkAddress = value
            case shapeattr.WrapPolygonVertices:
                self.WrapPolygonVertices = value
            case shapeattr.DistanceLeft:
                self.DistanceLeft = value
            case shapeattr.DistanceTop:
                self.DistanceTop = value
            case shapeattr.DistanceRight:
                self.DistanceRight = value
            case shapeattr.DistanceBottom:
                self.DistanceBottom = value
            case shapeattr.RegroupId:
                self.RegroupId = value
            case shapeattr.ScreenTip:
                self.ScreenTip = value
            case shapeattr.ScriptText:
                self.ScriptText = value
            case shapeattr.HorizontalAlignment:
                self.HorizontalAlignment = value
            case shapeattr.RelativeHorizontalPosition:
                self.RelativeHorizontalPosition = value
            case shapeattr.VerticalAlignment:
                self.VerticalAlignment = value
            case shapeattr.RelativeVerticalPosition:
                self.RelativeVerticalPosition = value
            case shapeattr.HRPct:
                self.HRPct = value
            case shapeattr.HRAlign:
                self.HRAlign = value
            case shapeattr.HRHeight:
                self.HRHeight = value
            case shapeattr.HRWidth:
                self.HRWidth = value
            case shapeattr.ScriptType:
                self.ScriptType = value
            case shapeattr.ScriptLanguage:
                self.ScriptLanguage = value
            case shapeattr.ScriptIdAttr:
                self.ScriptIdAttr = value
            case shapeattr.ScriptLanguageName:
                self.ScriptLanguageName = value
            case shapeattr.BorderTopColor:
                self.BorderTopColor = value
            case shapeattr.BorderLeftColor:
                self.BorderLeftColor = value
            case shapeattr.BorderBottomColor:
                self.BorderBottomColor = value
            case shapeattr.BorderRightColor:
                self.BorderRightColor = value
            case shapeattr.MetroBlob:
                self.MetroBlob = value
            case shapeattr.Dhgt:
                self.Dhgt = value
            case shapeattr.AllowInCell:
                self.AllowInCell = value
            case shapeattr.PictureBullet:
                self.PictureBullet = value
            case shapeattr.HRStandard:
                self.HRStandard = value
            case shapeattr.HRNoShade:
                self.HRNoShade = value
            case shapeattr.HROn:
                self.HROn = value
            case shapeattr.UserDrawn:
                self.UserDrawn = value
            case shapeattr.AllowOverlap:
                self.AllowOverlap = value
            case shapeattr.ReallyHidden:
                self.ReallyHidden = value
            case shapeattr.ScriptAnchor:
                self.ScriptAnchor = value
            case shapeattr.EditedWrap:
                self.EditedWrap = value
            case shapeattr.BehindText:
                self.BehindText = value
            case shapeattr.OnDblClickNotify:
                self.OnDblClickNotify = value
            case shapeattr.Button:
                self.Button = value
            case shapeattr.OneD:
                self.OneD = value
            case shapeattr.Hidden:
                self.Hidden = value
            case shapeattr.Print:
                self.Print = value
            case shapeattr.UnknownHtmlFlags:
                self.UnknownHtmlFlags = value
            case shapeattr.EditAs:
                self.EditAs = value
            case shapeattr.DiagramStyle:
                self.DiagramStyle = value
            case shapeattr.Undocumented1282:
                self.Undocumented1282 = value
            case shapeattr.Undocumented1283:
                self.Undocumented1283 = value
            case shapeattr.DiagramRelationsTable:
                self.DiagramRelationsTable = value
            case shapeattr.DiagramScaleX:
                self.DiagramScaleX = value
            case shapeattr.DiagramScaleY:
                self.DiagramScaleY = value
            case shapeattr.DiagramFontSize:
                self.DiagramFontSize = value
            case shapeattr.DiagramConstrainBounds:
                self.DiagramConstrainBounds = value
            case shapeattr.DiagramBaseTextScale:
                self.DiagramBaseTextScale = value
            case shapeattr.DiagramAutoFormat:
                self.DiagramAutoFormat = value
            case shapeattr.DiagramReverse:
                self.DiagramReverse = value
            case shapeattr.DiagramAutoLayout:
                self.DiagramAutoLayout = value
            case shapeattr.PseudoInline:
                self.PseudoInline = value
            case shapeattr.ClipVertices:
                self.ClipVertices = value
            case shapeattr.ClipSegmentInfo:
                self.ClipSegmentInfo = value
            case shapeattr.ClipShapePath:
                self.ClipShapePath = value
            case shapeattr.ClipToWrap:
                self.ClipToWrap = value
            case shapeattr.ClipOK:
                self.ClipOK = value
            case shapeattr.InkData:
                self.InkData = value
            case shapeattr.InkAnnotation:
                self.InkAnnotation = value
            case shapeattr.SigSetupId:
                self.SigSetupId = value
            case shapeattr.SigSetupProvId:
                self.SigSetupProvId = value
            case shapeattr.SigSetupSuggSigner:
                self.SigSetupSuggSigner = value
            case shapeattr.SigSetupSuggSigner2:
                self.SigSetupSuggSigner2 = value
            case shapeattr.SigSetupSuggSignerEmail:
                self.SigSetupSuggSignerEmail = value
            case shapeattr.SigSetupSignInst:
                self.SigSetupSignInst = value
            case shapeattr.SigSetupAddlXml:
                self.SigSetupAddlXml = value
            case shapeattr.SigSetupProvUrl:
                self.SigSetupProvUrl = value
            case shapeattr.SigSetupShowSignDate:
                self.SigSetupShowSignDate = value
            case shapeattr.SigSetupAllowComments:
                self.SigSetupAllowComments = value
            case shapeattr.SigSetupSignInstSet:
                self.SigSetupSignInstSet = value
            case shapeattr.IsSignatureLine:
                self.IsSignatureLine = value
            case shapeattr.LeftPercent:
                self.LeftPercent = value
            case shapeattr.TopPercent:
                self.TopPercent = value
            case shapeattr.WidthPercent:
                self.WidthPercent = value
            case shapeattr.HeightPercent:
                self.HeightPercent = value
            case shapeattr.RelativeWidth:
                self.RelativeWidth = value
            case shapeattr.RelativeHeight:
                self.RelativeHeight = value
            case shapeattr.ColStart:
                self.ColStart = value
            case shapeattr.ColSpan:
                self.ColSpan = value
            case shapeattr.Flip:
                self.Flip = value
            case shapeattr.WrapType:
                self.WrapType = value
            case shapeattr.WrapSide:
                self.WrapSide = value
            case shapeattr.AnchorLocked:
                self.AnchorLocked = value
            case shapeattr.ImageBytes:
                self.ImageBytes = value
            case shapeattr.ImageTitle:
                self.ImageTitle = value
            case shapeattr.ImageSourceFullName:
                self.ImageSourceFullName = value
            case shapeattr.BorderTop:
                self.BorderTop = value
            case shapeattr.BorderLeft:
                self.BorderLeft = value
            case shapeattr.BorderBottom:
                self.BorderBottom = value
            case shapeattr.BorderRight:
                self.BorderRight = value
            case shapeattr.LineImageBytes:
                self.LineImageBytes = value
            case shapeattr.FillImageBytes:
                self.FillImageBytes = value
            case shapeattr.OleObject:
                self.OleObject = value
            case shapeattr.OleProgID:
                self.OleProgID = value
            case shapeattr.OleSourceFullName:
                self.OleSourceFullName = value
            case shapeattr.OleSourceItem:
                self.OleSourceItem = value
            case shapeattr.OleAutoUpdate:
                self.OleAutoUpdate = value
            case shapeattr.OleLocked:
                self.OleLocked = value
            case shapeattr.OleLinkType:
                self.OleLinkType = value
            case shapeattr.OleFormatUpdateType:
                self.OleFormatUpdateType = value
            case shapeattr.HyperlinkTarget:
                self.HyperlinkTarget = value
            case shapeattr.LineFillPresetTexture:
                self.LineFillPresetTexture = value
            case shapeattr.FillPresetTexture:
                self.FillPresetTexture = value
            case shapeattr.ShapeId:
                self.ShapeId = value
            case shapeattr.CoordOriginX:
                self.CoordOriginX = value
            case shapeattr.CoordOriginY:
                self.CoordOriginY = value
            case shapeattr.CoordSizeWidth:
                self.CoordSizeWidth = value
            case shapeattr.CoordSizeHeight:
                self.CoordSizeHeight = value
            case shapeattr.Left:
                self.Left = value
            case shapeattr.Top:
                self.Top = value
            case shapeattr.Width:
                self.Width = value
            case shapeattr.Height:
                self.Height = value
            case shapeattr.DmlLockArrowHeads:
                self.DmlLockArrowHeads = value
            case shapeattr.DmlLockResize:
                self.DmlLockResize = value
            case shapeattr.DmlLockDrillDown:
                self.DmlLockDrillDown = value
            case shapeattr.DmlEffectExtentLeft:
                self.DmlEffectExtentLeft = value
            case shapeattr.DmlEffectExtentTop:
                self.DmlEffectExtentTop = value
            case shapeattr.DmlEffectExtentRight:
                self.DmlEffectExtentRight = value
            case shapeattr.DmlEffectExtentBottom:
                self.DmlEffectExtentBottom = value
            case shapeattr.ThemeColor:
                self.ThemeColor = value
            case shapeattr.ThemeShade:
                self.ThemeShade = value
            case shapeattr.ThemeTint:
                self.ThemeTint = value
            case shapeattr.ZOrder:
                self.ZOrder = value
            case shapeattr.ShapeType:
                self.ShapeType = value
            # WORDSNET-16589 Skip readonly attribute.
            case shapeattr.GfxData:
                pass
            case shapeattr.ConnectorRule:
                # Ignore this for a while.
                pass
            case _:
                return False
        return True
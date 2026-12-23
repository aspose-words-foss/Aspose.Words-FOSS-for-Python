from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.styles import styleconvertutil
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.text import heightrule
    from aspose.words_foss.model.drawing import horizontalalignment
    from aspose.words_foss.rw.nrx import nrxtableenum
    from aspose.words_foss.rw.nrx import nrxtableutil
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.tables import preferredwidth
    from aspose.words_foss.model.drawing import relativehorizontalposition
    from aspose.words_foss.model.drawing import relativeverticalposition
    from aspose.words_foss.model.tables import tablealignment
    from aspose.words_foss.model.formatting import tableattr
    from aspose.words_foss.model.tables import tablegridattr
    from aspose.words_foss.model.tables import tablestyleoptions
    from aspose.words_foss.model.drawing import verticalalignment
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    heightrule = _lazy_import(globals(), 'heightrule', 'aspose.words_foss.model.text', 'heightrule')
    horizontalalignment = _lazy_import(globals(), 'horizontalalignment', 'aspose.words_foss.model.drawing', 'horizontalalignment')
    nrxtableenum = _lazy_import(globals(), 'nrxtableenum', 'aspose.words_foss.rw.nrx', 'nrxtableenum')
    nrxtableutil = _lazy_import(globals(), 'nrxtableutil', 'aspose.words_foss.rw.nrx', 'nrxtableutil')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    preferredwidth = _lazy_import(globals(), 'preferredwidth', 'aspose.words_foss.model.tables', 'preferredwidth')
    relativehorizontalposition = _lazy_import(globals(), 'relativehorizontalposition', 'aspose.words_foss.model.drawing', 'relativehorizontalposition')
    relativeverticalposition = _lazy_import(globals(), 'relativeverticalposition', 'aspose.words_foss.model.drawing', 'relativeverticalposition')
    tablealignment = _lazy_import(globals(), 'tablealignment', 'aspose.words_foss.model.tables', 'tablealignment')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    tablegridattr = _lazy_import(globals(), 'tablegridattr', 'aspose.words_foss.model.tables', 'tablegridattr')
    tablestyleoptions = _lazy_import(globals(), 'tablestyleoptions', 'aspose.words_foss.model.tables', 'tablestyleoptions')
    verticalalignment = _lazy_import(globals(), 'verticalalignment', 'aspose.words_foss.model.drawing', 'verticalalignment')

if TYPE_CHECKING:
    from aspose.words_foss.model.borders.border import Border
    from aspose.words_foss.rw.nrx.writer.inrxwritercontext import INrxWriterContext
    from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
    from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
    from aspose.words_foss.model.borders.shading import Shading
    from aspose.words_foss.model.tables.tablepr import TablePr


class NrxRowPrAttrContainer:
    def __init__(self, tablePr: TablePr, isStyle: bool, context: INrxWriterContext) -> None:
        self.styleId: str = None
        self.htmlBlockId: str = None
        self.styleRowBandSize: str = None
        self.styleColBandSize: str = None
        self.wDistanceFromTop: str = None
        self.wDistanceFromLeft: str = None
        self.wDistanceFromBottom: str = None
        self.wDistanceFromRight: str = None
        self.wVertAnchor: str = None
        self.wHorzAnchor: str = None
        self.wXSpec: str = None
        self.wX: str = None
        self.wYSpec: str = None
        self.wY: str = None
        self.wAllowOverlap: bool = True
        self.wBidi: bool = False
        self.wPrefferedWidth: PreferredWidth = None
        self.wAlignment: str = None
        self.wCellSpacing: PreferredWidth = None
        self.wLeftIndent: PreferredWidth = None
        self.wBorderBottom: Border = None
        self.wBorderHorizontal: Border = None
        self.wBorderLeft: Border = None
        self.wBorderRight: Border = None
        self.wBorderTop: Border = None
        self.wBorderVertical: Border = None
        self.wShading: Shading = None
        self.marginTop: PreferredWidth = None
        self.marginLeft: PreferredWidth = None
        self.marginBottom: PreferredWidth = None
        self.marginRight: PreferredWidth = None
        self.wStyleLook: str = None
        self.wRowHeight: str = None
        self.wRowHeightRule: str = None
        self.wHeader: object = None
        self.AllowBreakAcrossPages: object = None
        self.AllowAutoFit: object = None
        self.Hidden: bool = False
        self.wTblCaption: str = None
        self.wTblDescription: str = None
        self.rsidTr: str = None
        self.rsidR: str = None
        self.TrPrCount: int = 0
        self.TblPrExCount: int = 0
        self.GridBefore: int = 0
        self.GridAfter: int = 0
        self.WidthBefore: PreferredWidth = None
        self.WidthAfter: PreferredWidth = None
        self.IsDocx: bool = False
        self.Compliance: OoxmlComplianceCore = None

        self.IsDocx = context.is_docx
        self.Compliance = context.compliance

        # Collect existing attributes.
        for i in range(tablePr.count):
            key = tablePr.get_key(i)
            value = tablePr.get_by_index(i)
            if key == tableattr.Istd:
                if int(value) != 0:
                    self.styleId = context.get_style_id(int(value))
            elif key == tableattr.HtmlBlockId:
                self.htmlBlockId = formatterpal.int_to_xml(int(value))
                self.TrPrCount += 1
            elif key == tableattr.StyleRowBandSize:
                self.styleRowBandSize = formatterpal.int_to_xml(int(value))
            elif key == tableattr.StyleColBandSize:
                self.styleColBandSize = formatterpal.int_to_xml(int(value))
            elif key == tableattr.FrameDistanceFromTop:
                self.wDistanceFromTop = formatterpal.int_to_xml(int(value))
            elif key == tableattr.FrameDistanceFromLeft:
                self.wDistanceFromLeft = formatterpal.int_to_xml(int(value))
            elif key == tableattr.FrameDistanceFromBottom:
                self.wDistanceFromBottom = formatterpal.int_to_xml(int(value))
            elif key == tableattr.FrameDistanceFromRight:
                self.wDistanceFromRight = formatterpal.int_to_xml(int(value))
            elif key == tableattr.RelativeHorizontalPosition:
                relative_horizontal_position = relativehorizontalposition.RelativeHorizontalPosition(value)
                if relative_horizontal_position != relativehorizontalposition.RelativeHorizontalPosition.Default:
                    self.wHorzAnchor = styleconvertutil.relative_horizontal_position_to_xml(
                        relative_horizontal_position)
            elif key == tableattr.RelativeVerticalPosition:
                relative_vertical_position = relativeverticalposition.RelativeVerticalPosition(value)
                if relative_vertical_position != relativeverticalposition.RelativeVerticalPosition.TableDefault:
                    self.wVertAnchor = styleconvertutil.relative_vertical_position_to_xml(
                        relative_vertical_position)
            elif key == tableattr.HorizontalAlignment:
                # WORDSNET-6139 See "part 1 reference c059575_ISO_IEC_29500-1_2011 22.9.2.18 ST_XAlign".
                # Acceptable values: center, inside, left, outside, right
                ha = horizontalalignment.HorizontalAlignment(value)
                if ha != horizontalalignment.HorizontalAlignment.None_:
                    self.wXSpec = styleconvertutil.horizontal_alignment_to_xml(ha)
            elif key == tableattr.VerticalAlignment:
                # WORDSNET-6139 See "part 1 reference c059575_ISO_IEC_29500-1_2011 22.9.2.20 ST_YAlign".
                # Acceptable values: bottom, center, inline, inside, outside, top.
                va = verticalalignment.VerticalAlignment(value)
                if va != verticalalignment.VerticalAlignment.None_:
                    self.wYSpec = styleconvertutil.vertical_alignment_to_xml(va)
            elif key == tableattr.FrameLeft:
                # WORDSNET-3623 See test remarks.
                self.wX = formatterpal.int_to_xml(int(value) + 1)
            elif key == tableattr.FrameTop:
                # WORDSNET-3623 See test remarks.
                self.wY = formatterpal.int_to_xml(int(value) + 1)
            elif key == tableattr.AllowOverlap:
                self.wAllowOverlap = bool(value)
            elif key == tableattr.Bidi:
                self.wBidi = bool(value)
            elif key == tableattr.PreferredWidth:
                self.wPrefferedWidth = value
                if self.IsDocx:
                    # todo 0 rk check if this should be applied to WML too.
                    self.TblPrExCount += 1
            elif key == tableattr.Alignment:
                self.wAlignment = nrxtableenum.table_alignment_to_xml(
                    tablealignment.TableAlignment(value), self.IsDocx, context.compliance)
                self.TrPrCount += 1
                self.TblPrExCount += 1
            elif key == tableattr.CellSpacing:
                self.wCellSpacing = value
                self.TrPrCount += 1
                self.TblPrExCount += 1
            elif key == tableattr.LeftIndent:
                self.wLeftIndent = preferredwidth.PreferredWidth.from_twips_safe(int(value))
                self.TblPrExCount += 1
            elif key == tableattr.BorderTop:
                self.wBorderTop = value
                self.TblPrExCount += 1
            elif key == tableattr.BorderLeft:
                self.wBorderLeft = value
                self.TblPrExCount += 1
            elif key == tableattr.BorderBottom:
                self.wBorderBottom = value
                self.TblPrExCount += 1
            elif key == tableattr.BorderRight:
                self.wBorderRight = value
                self.TblPrExCount += 1
            elif key == tableattr.BorderHorizontal:
                self.wBorderHorizontal = value
                self.TblPrExCount += 1
            elif key == tableattr.BorderVertical:
                self.wBorderVertical = value
                self.TblPrExCount += 1
            elif key == tableattr.AllowAutoFit:
                # We do not write this in styles.
                if not isStyle:
                    self.AllowAutoFit = value
                    self.TblPrExCount += 1
            elif key == tableattr.TopPadding:
                self.marginTop = preferredwidth.PreferredWidth.from_twips_safe(int(value))
                self.TblPrExCount += 1
            elif key == tableattr.LeftPadding:
                self.marginLeft = preferredwidth.PreferredWidth.from_twips_safe(int(value))
                self.TblPrExCount += 1
            elif key == tableattr.BottomPadding:
                self.marginBottom = preferredwidth.PreferredWidth.from_twips_safe(int(value))
                self.TblPrExCount += 1
            elif key == tableattr.RightPadding:
                self.marginRight = preferredwidth.PreferredWidth.from_twips_safe(int(value))
                self.TblPrExCount += 1
            elif key == tableattr.Shading:
                self.wShading = value
                self.TblPrExCount += 1
            elif key == tableattr.StyleOptions:
                self.wStyleLook = formatterpal.int_to_str_x_4(
                    nrxtableutil.table_style_options_to_nrx(
                        tablestyleoptions.TableStyleOptions(value)))
                self.TblPrExCount += 1
            elif key == tableattr.RowHeight:
                self.TrPrCount += 1
                self.wRowHeight = formatterpal.int_to_xml(tablePr.height)
                height_rule = tablePr.height_rule
                if height_rule != heightrule.HeightRule.AtLeast:
                    self.wRowHeightRule = nrxtableenum.height_rule_to_xml(height_rule, self.IsDocx)
            elif key == tableattr.HeadingFormat:
                self.wHeader = bool(value)
                self.TrPrCount += 1
            elif key == tableattr.AllowBreakAcrossPages:
                self.AllowBreakAcrossPages = bool(value)
                self.TrPrCount += 1
            elif key == tableattr.RsidTr:
                self.rsidTr = nrxxmlutil.int_to_hex(int(value))
            elif key == tableattr.Title:
                self.wTblCaption = value
            elif key == tableattr.Description:
                self.wTblDescription = value
            elif key == tableattr.Hidden:
                # WordML doesn't support this attribute and Word fails on open.
                if context.is_docx:
                    is_hidden = bool(value)
                    self.Hidden = is_hidden
                    # Do not write 'w:trPr' if the value is false.
                    if is_hidden:
                        self.TrPrCount += 1
            elif key == tableattr.Sys_GridBefore:
                self.GridBefore = int(value)
                if self.GridBefore > 0:
                    self.TrPrCount += 1
            elif key == tableattr.Sys_GridAfter:
                self.GridAfter = int(value)
                if self.GridAfter > 0:
                    self.TrPrCount += 1

        self.WidthBefore = tablePr.get_direct_attr(tableattr.WidthBefore)
        self.WidthAfter = tablePr.get_direct_attr(tableattr.WidthAfter)

        # Use the original width before and width after value if the new table grid was not calculated successfully.
        # Fixes scenarios like Test22709 (NrxReader uses some naive technique to assign incorrect widthBefore).
        if not tablegridattr.TableGridAttr.is_applied(tablePr.calculated_grid):
            original_value = tablePr.get_direct_attr(tableattr.WidthBeforeOriginal)
            if preferredwidth.PreferredWidth.has_positive_value(original_value):
                self.WidthBefore = original_value

            # Test19759 shows a conversion scenario where new table layout logic is not invoked.
            # The original width after in percent units is lost without this line.
            original_value = tablePr.get_direct_attr(tableattr.WidthAfterOriginal)
            if preferredwidth.PreferredWidth.has_positive_value(original_value):
                self.WidthAfter = original_value

        if preferredwidth.PreferredWidth.has_positive_value(self.WidthBefore):
            self.TrPrCount += 1
        if preferredwidth.PreferredWidth.has_positive_value(self.WidthAfter):
            self.TrPrCount += 1

        # RK This is handling of an attribute whose default is different between model and DOCX/WML.
        # In the model we have one default value, but DOCX/WML has a different default value.
        # Hence if the attribute is missing - we have to write the default.
        if not isStyle:
            # If the attribute was not encountered in the loop above, this code below gets the default value from the model.
            if self.AllowAutoFit is None:
                self.AllowAutoFit = tablePr.allow_auto_fit
                self.TblPrExCount += 1

            # But we do not want to write the value if it is true.
            if bool(self.AllowAutoFit):
                self.TblPrExCount -= 1
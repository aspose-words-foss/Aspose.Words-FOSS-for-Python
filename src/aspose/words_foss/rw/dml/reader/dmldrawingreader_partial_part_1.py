from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.rw.dml.reader.dmlextensionlistreader import DmlExtensionListReader
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.dml.reader.dmlbasicsreader import read_cx_cy
    from aspose.words_foss.rw.dml.reader.dmlbasicsreader import read_locks
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_wrap_side
    from aspose.words_foss.rw.dml.reader.dmlgraphicsreader import DmlGraphicsReader
    from aspose.words_foss.rw.dml.reader.dmlhlinkreader import DmlHlinkReader
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningstrings import UnexpectedTagOrAttribute
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.drawing.wraptype import WrapType
    from aspose.words_foss.model.nrx.zorderutil import z_index_to_z_order
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    read_cx_cy = _lazy_import(globals(), 'read_cx_cy', 'aspose.words_foss.rw.dml.reader.dmlbasicsreader', 'read_cx_cy')
    read_locks = _lazy_import(globals(), 'read_locks', 'aspose.words_foss.rw.dml.reader.dmlbasicsreader', 'read_locks')
    dml_to_wrap_side = _lazy_import(globals(), 'dml_to_wrap_side', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_wrap_side')
    DmlGraphicsReader = _lazy_import(globals(), 'DmlGraphicsReader', 'aspose.words_foss.rw.dml.reader.dmlgraphicsreader', 'DmlGraphicsReader')
    DmlHlinkReader = _lazy_import(globals(), 'DmlHlinkReader', 'aspose.words_foss.rw.dml.reader.dmlhlinkreader', 'DmlHlinkReader')
    ShapePr = _lazy_import(globals(), 'ShapePr', 'aspose.words_foss.model.drawing.core.shapepr', 'ShapePr')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    UnexpectedTagOrAttribute = _lazy_import(globals(), 'UnexpectedTagOrAttribute', 'aspose.words_foss.model.document.warningstrings', 'UnexpectedTagOrAttribute')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')
    z_index_to_z_order = _lazy_import(globals(), 'z_index_to_z_order', 'aspose.words_foss.model.nrx.zorderutil', 'z_index_to_z_order')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.drawing.shapebase import ShapeBase


class DmlDrawingReader_partial_part_1:
    def parse_distance(self, value: str) -> int:
        result = formatterpal.parse_int_64(value)

        # MS Word limits value of distance as 1584pt or 20116800 emus, all values outside the range MS Word interprets as zero.
        if result > convertutilcore.MaxSizeEmus or result < 0:
            self._DmlDrawingReader__xml_reader.warn(
                WarningType.MinorFormattingLoss,
                WarningSource.DrawingML,
                "The distance value '{0}' is outside of the range and will be interpreted as zero.\n        The measurement must be between 0 and 1584pt".format(result))
            return 0
        return int(result)

    def read_alternate_content(self) -> None:
        while self._DmlDrawingReader__xml_reader.read_child("AlternateContent"):
            local_name = self._DmlDrawingReader__xml_reader.local_name
            # Read only Choice to the model, Fallback values will be generated during validation.
            # Please see UpdateSizeAndPositionFromRelative method.
            if local_name == "Choice":
                self.read_alternate_content_core()
            elif local_name == "Fallback":
                self._DmlDrawingReader__xml_reader.ignore_element()
            else:
                self._DmlDrawingReader__xml_reader.ignore_element()

    def read_alternate_content_core(self) -> None:
        tag_name = self._DmlDrawingReader__xml_reader.local_name

        while self._DmlDrawingReader__xml_reader.read_child(tag_name):
            local_name = self._DmlDrawingReader__xml_reader.local_name
            if local_name == "positionV":
                self.read_position_v()
            elif local_name == "positionH":
                self.read_position_h()
            else:
                self._DmlDrawingReader__xml_reader.ignore_element()

    def read_c_nv_graphic_frame_pr(self) -> None:
        # Has elements only.
        while self._DmlDrawingReader__xml_reader.read_child("cNvGraphicFramePr"):
            local_name = self._DmlDrawingReader__xml_reader.local_name
            if local_name == "graphicFrameLocks":
                read_locks(self._DmlDrawingReader__xml_reader, self._DmlDrawingReader__shape_pr)
            else:
                # "extLst" and any other element.
                self._DmlDrawingReader__xml_reader.ignore_element()

    def read_doc_pr(self) -> None:
        # Read attributes.
        while self._DmlDrawingReader__xml_reader.move_to_next_attribute():
            local_name = self._DmlDrawingReader__xml_reader.local_name
            if local_name == "descr":
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.ShapeDescription, self._DmlDrawingReader__xml_reader.value)
            elif local_name == "hidden":
                # WORDSNET-25714 Ignore hidden attribute for inline DML shapes.
                if self._DmlDrawingReader__shape_pr.wrap_type != WrapType.Inline:
                    self._DmlDrawingReader__shape_pr.set_attr(
                        shapeattr.Hidden, self._DmlDrawingReader__xml_reader.value_as_bool)
            elif local_name == "id":
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.ShapeId, self._DmlDrawingReader__xml_reader.value_as_int)
            elif local_name == "name":
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.ShapeName, self._DmlDrawingReader__xml_reader.value)
            elif local_name == "title":
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.ShapeTitle, self._DmlDrawingReader__xml_reader.value)
            else:
                self._DmlDrawingReader__xml_reader.warn(
                    WarningType.UnexpectedContent,
                    WarningSource.DrawingML,
                    UnexpectedTagOrAttribute.format(local_name))

        # Read elements.
        while self._DmlDrawingReader__xml_reader.read_child("docPr"):
            local_name = self._DmlDrawingReader__xml_reader.local_name
            if local_name == "hlinkClick":
                hlink = DmlHlinkReader.read(self._DmlDrawingReader__reader)

                self._DmlDrawingReader__shape_pr.set_attr_if_not_null(
                    shapeattr.HyperlinkAddress, hlink.id)
                self._DmlDrawingReader__shape_pr.set_attr_if_not_null(
                    shapeattr.HyperlinkTarget, hlink.target_frame)
                self._DmlDrawingReader__shape_pr.set_attr_if_not_null(
                    shapeattr.ScreenTip, hlink.tooltip)
            elif local_name == "extLst":
                self._DmlDrawingReader__doc_pr_extensions = DmlExtensionListReader.read(
                    self._DmlDrawingReader__reader)
            else:
                # "hlinkHover" and any other element.
                self._DmlDrawingReader__xml_reader.ignore_element()

    def read_drawing(self, reader: DocxDocumentReaderBase) -> ShapeBase:
        self._DmlDrawingReader__reader = reader
        self._DmlDrawingReader__xml_reader = reader.xml_reader

        self._DmlDrawingReader__shape_pr = ShapePr()
        self._DmlDrawingReader__drawing_ml = None

        while self._DmlDrawingReader__xml_reader.read_child("drawing"):
            local_name = self._DmlDrawingReader__xml_reader.local_name
            if local_name == "anchor":
                self.read_drawing_core(WrapType.None_)
            elif local_name == "inline":
                self.read_drawing_core(WrapType.Inline)
            else:
                self._DmlDrawingReader__xml_reader.ignore_element()

        if self._DmlDrawingReader__drawing_ml is not None:
            # Fill DrawingML ShapePr from DmlNode.
            self._DmlDrawingReader__shape_pr.expand_to(
                self._DmlDrawingReader__drawing_ml.shape_pr, False)

            if self._DmlDrawingReader__shape_pr.contains(shapeattr.ZOrder):
                self._DmlDrawingReader__reader.add_to_z_order_list(
                    self._DmlDrawingReader__drawing_ml)

        return self._DmlDrawingReader__drawing_ml

    def read_drawing_core(self, wrapType: WrapType) -> None:
        self._DmlDrawingReader__shape_pr.set_attr(shapeattr.WrapType, wrapType)

        # Specifies that this object shall be positioned using the positioning
        # information in the simplePos child element (section 5.5.2.13).
        is_simple_pos = False

        # Read attributes.
        while self._DmlDrawingReader__xml_reader.move_to_next_attribute():
            local_name = self._DmlDrawingReader__xml_reader.local_name
            if local_name == "allowOverlap":
                # anchor
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.AllowOverlap, self._DmlDrawingReader__xml_reader.value_as_bool)
            elif local_name == "behindDoc":
                # anchor
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.BehindText, self._DmlDrawingReader__xml_reader.value_as_bool)
            elif local_name == "distB":
                # anchor
                # inline
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.DistanceBottom,
                    self.parse_distance(self._DmlDrawingReader__xml_reader.value))
            elif local_name == "distL":
                # anchor
                # inline
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.DistanceLeft,
                    self.parse_distance(self._DmlDrawingReader__xml_reader.value))
            elif local_name == "distR":
                # anchor
                # inline
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.DistanceRight,
                    self.parse_distance(self._DmlDrawingReader__xml_reader.value))
            elif local_name == "distT":
                # anchor
                # inline
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.DistanceTop,
                    self.parse_distance(self._DmlDrawingReader__xml_reader.value))
            elif local_name == "hidden":
                # The 'hidden' attribute is not read/written because MS Word ignores it, see the chapter
                # 2.1.1345 of [MS-OI29500].
                pass
            elif local_name == "layoutInCell":
                # anchor
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.AllowInCell, self._DmlDrawingReader__xml_reader.value_as_bool)
            elif local_name == "locked":
                # anchor
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.AnchorLocked, self._DmlDrawingReader__xml_reader.value_as_bool)
            elif local_name == "relativeHeight":
                # anchor
                z_index = self._DmlDrawingReader__xml_reader.value_as_int
                # DrawingML z-index is based as in front of text.
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.ZOrder, z_index_to_z_order(z_index, False))
            elif local_name == "simplePos":
                # anchor
                is_simple_pos = self._DmlDrawingReader__xml_reader.value_as_bool
            elif local_name == "editId" or local_name == "anchorId":
                # Word 2010. Ignore for now.
                pass
            else:
                self._DmlDrawingReader__xml_reader.warn(
                    WarningType.UnexpectedContent,
                    WarningSource.DrawingML,
                    UnexpectedTagOrAttribute.format(local_name))

        self._DmlDrawingReader__xml_reader.move_to_element()
        tag_name = self._DmlDrawingReader__xml_reader.local_name
        while self._DmlDrawingReader__xml_reader.read_child(tag_name):
            self.read_drawing_core_child(is_simple_pos)

    def read_drawing_core_child(self, isSimplePos: bool) -> None:
        local_name = self._DmlDrawingReader__xml_reader.local_name
        if local_name == "cNvGraphicFramePr":
            self.read_c_nv_graphic_frame_pr()
        elif local_name == "docPr":
            self.read_doc_pr()
        elif local_name == "effectExtent":
            self.read_effect_extent()
        elif local_name == "extent":
            extent = read_cx_cy(
                self._DmlDrawingReader__xml_reader,
                self._DmlDrawingReader__reader.compliance_info)
            self._DmlDrawingReader__shape_pr.set_attr(
                shapeattr.Width, convertutilcore.emu_to_point(extent.width))
            self._DmlDrawingReader__shape_pr.set_attr(
                shapeattr.Height, convertutilcore.emu_to_point(extent.height))
        elif local_name == "graphic":
            self._DmlDrawingReader__drawing_ml = DmlGraphicsReader.read(
                self._DmlDrawingReader__reader)
            if self._DmlDrawingReader__doc_pr_extensions is not None:
                self._DmlDrawingReader__drawing_ml.dml_node.doc_pr_extensions = \
                    self._DmlDrawingReader__doc_pr_extensions
        elif local_name == "positionH":
            self.read_position_h()
        elif local_name == "positionV":
            self.read_position_v()
        elif local_name == "simplePos":
            if isSimplePos:
                self.read_simple_pos()
            else:
                self._DmlDrawingReader__xml_reader.ignore_element_no_warn()
        elif local_name == "wrapNone":
            self.read_wrap(WrapType.None_)
        elif local_name == "wrapSquare":
            self.read_wrap(WrapType.Square)
        elif local_name == "wrapThrough":
            self.read_wrap(WrapType.Through)
        elif local_name == "wrapTight":
            self.read_wrap(WrapType.Tight)
        elif local_name == "wrapTopAndBottom":
            self.read_wrap(WrapType.TopBottom)
        elif local_name == "sizeRelH":
            self.read_size_rel_h()
        elif local_name == "sizeRelV":
            self.read_size_rel_v()
        elif local_name == "AlternateContent":
            self.read_alternate_content()
        else:
            self._DmlDrawingReader__xml_reader.ignore_element()

    def read_effect_extent(self) -> None:
        compliance_info = self._DmlDrawingReader__reader.compliance_info
        while self._DmlDrawingReader__xml_reader.move_to_next_attribute():
            local_name = self._DmlDrawingReader__xml_reader.local_name
            if local_name == "b":
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.DmlEffectExtentBottom,
                    mathutil.double_to_int(
                        self._DmlDrawingReader__xml_reader.get_value_as_emus(compliance_info)))
            elif local_name == "l":
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.DmlEffectExtentLeft,
                    mathutil.double_to_int(
                        self._DmlDrawingReader__xml_reader.get_value_as_emus(compliance_info)))
            elif local_name == "r":
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.DmlEffectExtentRight,
                    mathutil.double_to_int(
                        self._DmlDrawingReader__xml_reader.get_value_as_emus(compliance_info)))
            elif local_name == "t":
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.DmlEffectExtentTop,
                    mathutil.double_to_int(
                        self._DmlDrawingReader__xml_reader.get_value_as_emus(compliance_info)))
            else:
                self._DmlDrawingReader__xml_reader.warn(
                    WarningType.UnexpectedContent,
                    WarningSource.DrawingML,
                    UnexpectedTagOrAttribute.format(local_name))

    def read_wrap(self, wrapType: WrapType) -> None:
        # WORDSNET-19671 If 'drawing' has got an 'anchor' element, then any of the 'wrap' sub-elements is possible.
        # But if there is an 'inline' element in 'drawing', then any of the 'wrap' sub-elements indicates
        # incorrect markup. MS Word ignores such 'wrap' sub-elements. We must do the same.
        if self._DmlDrawingReader__shape_pr.wrap_type == WrapType.Inline:
            return

        self._DmlDrawingReader__shape_pr.set_attr(shapeattr.WrapType, wrapType)

        # Read attributes.
        while self._DmlDrawingReader__xml_reader.move_to_next_attribute():
            local_name = self._DmlDrawingReader__xml_reader.local_name
            if local_name == "distB":
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.DistanceBottom, self._DmlDrawingReader__xml_reader.value_as_int)
            elif local_name == "distL":
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.DistanceLeft, self._DmlDrawingReader__xml_reader.value_as_int)
            elif local_name == "distR":
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.DistanceRight, self._DmlDrawingReader__xml_reader.value_as_int)
            elif local_name == "distT":
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.DistanceTop, self._DmlDrawingReader__xml_reader.value_as_int)
            elif local_name == "wrapText":
                self._DmlDrawingReader__shape_pr.set_attr(
                    shapeattr.WrapSide,
                    dml_to_wrap_side(self._DmlDrawingReader__xml_reader.value))
            else:
                self._DmlDrawingReader__xml_reader.warn(
                    WarningType.UnexpectedContent,
                    WarningSource.DrawingML,
                    UnexpectedTagOrAttribute.format(local_name))

        # Read children elements of any wrap element.
        self._DmlDrawingReader__xml_reader.move_to_element()
        tag_name = self._DmlDrawingReader__xml_reader.local_name
        while self._DmlDrawingReader__xml_reader.read_child(tag_name):
            local_name = self._DmlDrawingReader__xml_reader.local_name
            if local_name == "effectExtent":
                self.read_effect_extent()
            elif local_name == "wrapPolygon":
                self.read_wrap_polygon()
            else:
                self._DmlDrawingReader__xml_reader.ignore_element()
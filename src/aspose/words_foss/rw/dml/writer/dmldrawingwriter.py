from __future__ import annotations
from aspose.words_foss.model.nrx.docxnamespace import DocxNamespace
from aspose.words_foss.model.nrx.docxnamespaces import DocxNamespaces
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dmlbasicswriter
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.rw.dml.writer import dmlgraphicwriter
    from aspose.words_foss.rw.dml.writer import dmlhlinkwriter
    from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.drawing.core.pathpoint import PathPoint
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr
    from aspose.words_foss.model.drawing.core.shapeprbag import ShapePrBag
    from aspose.words_foss.model.drawing.wrapside import WrapSide
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    dmlbasicswriter = _lazy_import(globals(), 'dmlbasicswriter', 'aspose.words_foss.rw.dml.writer', 'dmlbasicswriter')
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    dmlgraphicwriter = _lazy_import(globals(), 'dmlgraphicwriter', 'aspose.words_foss.rw.dml.writer', 'dmlgraphicwriter')
    dmlhlinkwriter = _lazy_import(globals(), 'dmlhlinkwriter', 'aspose.words_foss.rw.dml.writer', 'dmlhlinkwriter')
    dmlpercentageutil = _lazy_import(globals(), 'dmlpercentageutil', 'aspose.words_foss.model.drawing.core.dml', 'dmlpercentageutil')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    ShapePr = _lazy_import(globals(), 'ShapePr', 'aspose.words_foss.model.drawing.core.shapepr', 'ShapePr')
    ShapePrBag = _lazy_import(globals(), 'ShapePrBag', 'aspose.words_foss.model.drawing.core.shapeprbag', 'ShapePrBag')
    WrapSide = _lazy_import(globals(), 'WrapSide', 'aspose.words_foss.model.drawing.wrapside', 'WrapSide')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')


def write_c_nv_graphic_frame_pr(shapePr: ShapePrBag, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    builder.start_element("wp:cNvGraphicFramePr")
    write_graphic_frame_locks(shapePr, writer)
    builder.end_element()


def write_doc_pr(shapePr: ShapePrBag, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    isIsoStrict = writer.compliance == OoxmlComplianceCore.IsoStrict

    builder.start_element("wp:docPr")
    builder.write_attribute("id", shapePr.ShapeId, ShapePr.ShapeIdDefault)
    # WORDSNET-21316 We must always write the name attribute. This is the method that always writes a string attribute.
    builder.write_attribute_string(
        "name",
        shapePr.ShapeName if shapePr.ShapeName is not None else ShapePr.ShapeNameDefault,
    )
    builder.write_attribute("descr", shapePr.ShapeDescription)
    builder.write_attribute("title", shapePr.ShapeTitle)

    if shapePr.Hidden is not None:
        builder.write_attribute_if_true("hidden", bool(shapePr.Hidden))

    dmlhlinkwriter.write_hlink(
        "a:hlinkClick",
        shapePr.HyperlinkAddress,
        shapePr.HyperlinkTarget,
        shapePr.ScreenTip,
        None,
        writer,
    )

    if shapePr.DocPrExtensions is not None:
        dmlextensionlistwriter.write(
            "a",
            DocxNamespaces.get_namespace(DocxNamespace.DrawingMLMain, isIsoStrict),
            shapePr.DocPrExtensions,
            writer,
        )

    builder.end_element()


def write_drawing_end(writer: DocxDocumentWriterBase, dml: ShapeBase) -> None:
    write_size_rel_h(dml.shape_pr, writer)
    write_size_rel_v(dml.shape_pr, writer)

    writer.current_builder.end_element()   # wp:inline or anchor
    writer.current_builder.end_element("w:drawing")


def write_drawing_start(dml: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    builder.start_element("w:drawing")

    # SPEED We convert attribute collection into a flat property bag for speed to avoid
    # lookup of every defined attribute.
    shapePr = ShapePrBag()

    shapePr.fill(dml.shape_pr)
    if dml.dml_node.doc_pr_extensions is not None:
        shapePr.DocPrExtensions = dml.dml_node.doc_pr_extensions

    builder.start_element("wp:inline" if dml.shape_pr.is_inline else "wp:anchor")

    builder.write_attribute("distT", shapePr.DistanceTop)
    builder.write_attribute("distB", shapePr.DistanceBottom)
    builder.write_attribute("distL", shapePr.DistanceLeft)
    builder.write_attribute("distR", shapePr.DistanceRight)

    if not dml.shape_pr.is_inline:
        # The 'hidden' attribute is not read/written because MS Word ignores it, see the chapter 2.1.1345 of
        # [MS-OI29500].

        builder.write_attribute("simplePos", False)
        builder.write_attribute("relativeHeight", writer.save_info.get_shape_z_index(dml))
        builder.write_attribute("behindDoc", shapePr.BehindText, ShapePr.BehindTextDefault)
        builder.write_attribute("locked", shapePr.AnchorLocked, ShapePr.AnchorLockedDefault)
        builder.write_attribute("layoutInCell", shapePr.AllowInCell, ShapePr.AllowInCellDefault)
        builder.write_attribute("allowOverlap", shapePr.AllowOverlap, ShapePr.AllowOverlapDefault)

        dmlbasicswriter.write_xy("wp:simplePos", 0, 0, builder)
        write_position_h(shapePr, writer)
        write_position_v(shapePr, writer)

    write_extent(shapePr, writer)
    write_effect_extent(shapePr, writer)
    write_wrap(shapePr, writer)
    write_doc_pr(shapePr, writer)
    write_c_nv_graphic_frame_pr(shapePr, writer)


def write_effect_extent(shapePr: ShapePrBag, writer: DocxDocumentWriterBase) -> None:
    if (shapePr.DmlEffectExtentLeft is None
            and shapePr.DmlEffectExtentTop is None
            and shapePr.DmlEffectExtentRight is None
            and shapePr.DmlEffectExtentBottom is None):
        return

    builder = writer.current_builder
    builder.start_element("wp:effectExtent")
    builder.write_attribute("l", shapePr.DmlEffectExtentLeft, ShapePr.DmlEffectExtentLeftDefault)
    builder.write_attribute("t", shapePr.DmlEffectExtentTop, ShapePr.DmlEffectExtentTopDefault)
    builder.write_attribute("r", shapePr.DmlEffectExtentRight, ShapePr.DmlEffectExtentRightDefault)
    builder.write_attribute("b", shapePr.DmlEffectExtentBottom, ShapePr.DmlEffectExtentBottomDefault)
    builder.end_element()


def write_end(dml: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    dmlgraphicwriter.write_end(dml, writer)

    if dml.is_top_level:
        write_drawing_end(writer, dml)


def write_extent(shapePr: ShapePrBag, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    dmlbasicswriter.write_cx_cy(
        "wp:extent",
        convertutilcore.point_to_emu(float(shapePr.Width)),
        convertutilcore.point_to_emu(float(shapePr.Height)),
        builder,
    )


def write_graphic_frame_locks(shapePr: ShapePrBag, writer: DocxDocumentWriterBase) -> None:
    if (shapePr.LockAspectRatio is None
            and shapePr.LockAgainstGrouping is None
            and shapePr.LockPosition is None
            and shapePr.LockAgainstSelect is None
            and shapePr.DmlLockDrillDown is None
            and shapePr.DmlLockResize is None):
        return

    builder = writer.current_builder
    builder.start_element("a:graphicFrameLocks")
    builder.write_attribute("xmlns:a", writer.docx_namespaces.drawing_ml_main)
    builder.write_attribute("noChangeAspect", shapePr.LockAspectRatio)
    builder.write_attribute("noGrp", shapePr.LockAgainstGrouping)
    builder.write_attribute("noMove", shapePr.LockPosition)
    builder.write_attribute("noSelect", shapePr.LockAgainstSelect)
    builder.write_attribute("noDrilldown", shapePr.DmlLockDrillDown)
    builder.write_attribute("noResize", shapePr.DmlLockResize)
    builder.end_element()


def write_percentage(element: str, vmlPercent: int, builder: NrxXmlBuilder, isIsoStrict: bool) -> None:
    asFraction = dmlpercentageutil.from_dml_percent(
        dmlpercentageutil.vml_to_dml_percent(vmlPercent)
    )
    builder.write_element(
        element,
        dmlpercentageutil.to_percent_or_dml_percent(asFraction, isIsoStrict),
    )


def write_polygon_line_to(pt: PathPoint, builder: NrxXmlBuilder) -> None:
    dmlbasicswriter.write_xy("wp:lineTo", pt.x.value, pt.y.value, builder)


def write_polygon_start(pt: PathPoint, builder: NrxXmlBuilder) -> None:
    dmlbasicswriter.write_xy("wp:start", pt.x.value, pt.y.value, builder)


def write_position_alternate_content(
    shapePr: ShapePrBag,
    builder: NrxXmlBuilder,
    isPositionH: bool,
    isIsoStrict: bool,
) -> None:
    builder.start_element("mc:AlternateContent")
    builder.write_attribute(
        "xmlns:mc",
        DocxNamespaces.get_namespace(DocxNamespace.MarkupCompatibility, isIsoStrict),
    )

    builder.start_element("mc:Choice")
    builder.write_attribute("Requires", "c14")
    builder.write_attribute(
        "xmlns:c14",
        DocxNamespaces.get_namespace(DocxNamespace.DrawingMLChart2007, isIsoStrict),
    )
    if isPositionH:
        write_position_h_core(shapePr, builder, False, isIsoStrict)
    else:
        write_position_v_core(shapePr, builder, False, isIsoStrict)
    builder.end_element("mc:Choice")

    builder.start_element("mc:Fallback")
    if isPositionH:
        write_position_h_core(shapePr, builder, True, isIsoStrict)
    else:
        write_position_v_core(shapePr, builder, True, isIsoStrict)
    builder.end_element("mc:Fallback")

    builder.end_element("mc:AlternateContent")


def write_position_h(shapePr: ShapePrBag, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    isIsoStrict = writer.compliance == OoxmlComplianceCore.IsoStrict

    # LeftPercent is not null, it means Choice was read, so we have to write AlternateContent.
    if shapePr.LeftPercent is not None:
        write_position_alternate_content(shapePr, builder, True, isIsoStrict)
    else:
        write_position_h_core(shapePr, builder, True, isIsoStrict)


def write_position_h_core(
    shapePr: ShapePrBag,
    builder: NrxXmlBuilder,
    isFallback: bool,
    isIsoStrict: bool,
) -> None:
    builder.start_element("wp:positionH")
    builder.write_attribute(
        "relativeFrom",
        dmlenum.relative_horizontal_position_to_dml(shapePr.RelativeHorizontalPosition),
    )

    if (shapePr.HorizontalAlignment is not None
            and HorizontalAlignment(shapePr.HorizontalAlignment) != HorizontalAlignment.None_):
        builder.write_element(
            "wp:align",
            dmlenum.horizontal_alignment_to_dml(shapePr.HorizontalAlignment),
        )
    else:
        if isFallback:
            left = convertutilcore.point_to_emu(float(shapePr.Left)) if shapePr.Left is not None else 0
            builder.write_element("wp:posOffset", formatterpal.int_to_xml(left))
        else:
            write_percentage("wp14:pctPosHOffset", int(shapePr.LeftPercent), builder, isIsoStrict)

    builder.end_element("wp:positionH")


def write_position_v(shapePr: ShapePrBag, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    isIsoStrict = writer.compliance == OoxmlComplianceCore.IsoStrict

    # TopPercent is not null, it means Choice was read, so we have to write AlternateContent.
    if shapePr.TopPercent is not None:
        write_position_alternate_content(shapePr, builder, False, isIsoStrict)
    else:
        write_position_v_core(shapePr, builder, True, isIsoStrict)


def write_position_v_core(
    shapePr: ShapePrBag,
    builder: NrxXmlBuilder,
    isFallback: bool,
    isIsoStrict: bool,
) -> None:
    builder.start_element("wp:positionV")
    builder.write_attribute(
        "relativeFrom",
        dmlenum.relative_vertical_position_to_dml(shapePr.RelativeVerticalPosition),
    )

    if (shapePr.VerticalAlignment is not None
            and VerticalAlignment(shapePr.VerticalAlignment) != VerticalAlignment.None_
            and VerticalAlignment(shapePr.VerticalAlignment) != VerticalAlignment.Inline):
        builder.write_element(
            "wp:align",
            dmlenum.vertical_alignment_to_dml(shapePr.VerticalAlignment),
        )
    else:
        if isFallback:
            top = convertutilcore.point_to_emu(float(shapePr.Top)) if shapePr.Top is not None else 0
            builder.write_element("wp:posOffset", formatterpal.int_to_xml(top))
        else:
            write_percentage("wp14:pctPosVOffset", int(shapePr.TopPercent), builder, isIsoStrict)

    builder.end_element("wp:positionV")


def write_size_rel_h(shapePr: ShapePr, writer: DocxDocumentWriterBase) -> None:
    # DD: Todo this can be a good candidate for a complex attr: when two attrs are used together often we can treat them as a complex attr and
    # incapsulate logic (WORDSNET-13478).
    if (shapePr.contains(shapeattr.RelativeWidth)
            and shapePr.contains(shapeattr.WidthPercent)):  # MS Word 2013 raises error if sizeRelH has no pctWidth
        builder = writer.current_builder
        builder.start_element("wp14:sizeRelH")
        builder.write_attribute(
            "relativeFrom",
            dmlenum.relative_width_to_dml(shapePr[shapeattr.RelativeWidth]),
        )

        write_percentage(
            "wp14:pctWidth",
            int(shapePr[shapeattr.WidthPercent]),
            builder,
            writer.compliance == OoxmlComplianceCore.IsoStrict,
        )

        builder.end_element()  # wp14:sizeRelH


def write_size_rel_v(shapePr: ShapePr, writer: DocxDocumentWriterBase) -> None:
    # DD: Todo this can be a good candidate for a complex attr: when two attrs are used together often we can treat them as a complex attr and
    # incapsulate logic (WORDSNET-13478).
    if (shapePr.contains(shapeattr.RelativeHeight)
            and shapePr.contains(shapeattr.HeightPercent)):  # MS Word 2013 raises error if sizeRelV has no pctHeight
        builder = writer.current_builder
        builder.start_element("wp14:sizeRelV")
        builder.write_attribute(
            "relativeFrom",
            dmlenum.relative_height_to_dml(shapePr[shapeattr.RelativeHeight]),
        )

        write_percentage(
            "wp14:pctHeight",
            int(shapePr[shapeattr.HeightPercent]),
            builder,
            writer.compliance == OoxmlComplianceCore.IsoStrict,
        )

        builder.end_element()  # wp14:sizeRelV


def write_start(dml: ShapeBase, writer: DocxDocumentWriterBase) -> None:
    if dml.is_top_level:
        write_drawing_start(dml, writer)

    dmlgraphicwriter.write_start(dml, writer)


def write_wrap(shapePr: ShapePrBag, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    wrapType = WrapType(shapePr.WrapType if shapePr.WrapType is not None else ShapePr.WrapTypeDefault)
    if wrapType == WrapType.Inline:
        # Do nothing.
        pass
    elif wrapType == WrapType.None_:
        builder.write_empty_element("wp:wrapNone")
    elif wrapType == WrapType.Square:
        builder.start_element("wp:wrapSquare")
        # Have not yet seen distL, distT, distR, distB.
        write_wrap_text(shapePr, writer)
        builder.end_element()
    elif wrapType == WrapType.Through:
        builder.start_element("wp:wrapThrough")
        # Have not yet seen distL, distR.
        write_wrap_text(shapePr, writer)
        write_wrap_polygon(shapePr, writer)
        builder.end_element()
    elif wrapType == WrapType.Tight:
        builder.start_element("wp:wrapTight")
        # Have not yet seen distL, distR.
        write_wrap_text(shapePr, writer)
        write_wrap_polygon(shapePr, writer)
        builder.end_element()
    elif wrapType == WrapType.TopBottom:
        builder.start_element("wp:wrapTopAndBottom")
        # Have not yet seen distT, distB.
        builder.end_element()
    else:
        pass


def write_wrap_polygon(shapePr: ShapePrBag, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    builder.start_element("wp:wrapPolygon")
    builder.write_attribute("edited", shapePr.EditedWrap)

    if shapePr.WrapPolygonVertices is not None:
        wrapPolygon = shapePr.WrapPolygonVertices
        write_polygon_start(wrapPolygon[0], builder)
        for i in range(1, len(wrapPolygon)):
            write_polygon_line_to(wrapPolygon[i], builder)
        write_polygon_line_to(wrapPolygon[0], builder)
    else:
        # Wrap polygon does not exist, but we actually have to write it to OOXML,
        # it is required by the schema. Let's just write default.
        dmlbasicswriter.write_xy("wp:start", -389, 0, builder)
        dmlbasicswriter.write_xy("wp:lineTo", -389, 21340, builder)
        dmlbasicswriter.write_xy("wp:lineTo", 21795, 21340, builder)
        dmlbasicswriter.write_xy("wp:lineTo", 21795, 0, builder)
        dmlbasicswriter.write_xy("wp:lineTo", -389, 0, builder)

    builder.end_element()


def write_wrap_text(shapePr: ShapePrBag, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    wrapSide = WrapSide(shapePr.WrapSide) if shapePr.WrapSide is not None else WrapSide.Default
    builder.write_attribute("wrapText", dmlenum.wrap_side_to_dml(wrapSide))
from __future__ import annotations

from typing import overload

from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from aspose.words_foss.model.styles import styleconvertutil
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.common import formatterpal
    from dotnet.encoding import Encoding
    from aspose.words_foss.model.drawing.core.bwmode import BWMode
    from aspose.words_foss.model.drawing.core.connectortype import ConnectorType
    from aspose.words_foss.model.drawing.fliporientation import FlipOrientation
    from aspose.words_foss.model.drawing.horizontalrulealignment import HorizontalRuleAlignment
    from aspose.words_foss.rw.vml.ivmlshapewritercontext import IVmlShapeWriterContext
    from aspose.words_foss.model.drawing.layoutflow import LayoutFlow
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.drawing.relativehorizontalsize import RelativeHorizontalSize
    from aspose.words_foss.model.drawing.relativeverticalsize import RelativeVerticalSize
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.drawing.textboxanchor import TextBoxAnchor
    from aspose.words_foss.model.drawing.textboxwrapmode import TextBoxWrapMode
    from aspose.words_foss.rw.vml.vmlbuilder import VmlBuilder
    from aspose.words_foss.rw.vml.vmlcalloutwriter import VmlCalloutWriter
    from aspose.words_foss.rw.vml.vmlcssstylebuilder import VmlCssStyleBuilder
    from aspose.words_foss.rw.vml.vmldiagramwriter import VmlDiagramWriter
    from aspose.words_foss.rw.vml.vmlextrusionwriter import VmlExtrusionWriter
    from aspose.words_foss.rw.vml.vmlfillwriter import VmlFillWriter
    from aspose.words_foss.rw.vml.vmlgeotextwriter import VmlGeoTextWriter
    from aspose.words_foss.rw.vml.vmlgeowriter import VmlGeoWriter
    from aspose.words_foss.rw.vml.vmlimagedatawriter import VmlImagedataWriter
    from aspose.words_foss.rw.vml.vmllockwriter import VmlLockWriter
    from aspose.words_foss.rw.vml.vmlshadowwriter import VmlShadowWriter
    from aspose.words_foss.rw.vml.vmlsignaturelineswriter import VmlSignatureLinesWriter
    from aspose.words_foss.rw.vml.vmlstrokewriter import VmlStrokeWriter
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing.core import shapeattrcategory
    from aspose.words_foss.model.drawing import shapetypelibrary
    from aspose.words_foss.rw.vml import vmlenum
    from aspose.words_foss.rw.vml import vmlutil
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    BWMode = _lazy_import(globals(), 'BWMode', 'aspose.words_foss.model.drawing.core.bwmode', 'BWMode')
    ConnectorType = _lazy_import(globals(), 'ConnectorType', 'aspose.words_foss.model.drawing.core.connectortype', 'ConnectorType')
    FlipOrientation = _lazy_import(globals(), 'FlipOrientation', 'aspose.words_foss.model.drawing.fliporientation', 'FlipOrientation')
    HorizontalRuleAlignment = _lazy_import(globals(), 'HorizontalRuleAlignment', 'aspose.words_foss.model.drawing.horizontalrulealignment', 'HorizontalRuleAlignment')
    LayoutFlow = _lazy_import(globals(), 'LayoutFlow', 'aspose.words_foss.model.drawing.layoutflow', 'LayoutFlow')
    RelativeHorizontalSize = _lazy_import(globals(), 'RelativeHorizontalSize', 'aspose.words_foss.model.drawing.relativehorizontalsize', 'RelativeHorizontalSize')
    RelativeVerticalSize = _lazy_import(globals(), 'RelativeVerticalSize', 'aspose.words_foss.model.drawing.relativeverticalsize', 'RelativeVerticalSize')
    ShapeBase = _lazy_import(globals(), 'ShapeBase', 'aspose.words_foss.model.drawing.shapebase', 'ShapeBase')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    TextBoxAnchor = _lazy_import(globals(), 'TextBoxAnchor', 'aspose.words_foss.model.drawing.textboxanchor', 'TextBoxAnchor')
    TextBoxWrapMode = _lazy_import(globals(), 'TextBoxWrapMode', 'aspose.words_foss.model.drawing.textboxwrapmode', 'TextBoxWrapMode')
    VmlBuilder = _lazy_import(globals(), 'VmlBuilder', 'aspose.words_foss.rw.vml.vmlbuilder', 'VmlBuilder')
    VmlCalloutWriter = _lazy_import(globals(), 'VmlCalloutWriter', 'aspose.words_foss.rw.vml.vmlcalloutwriter', 'VmlCalloutWriter')
    VmlCssStyleBuilder = _lazy_import(globals(), 'VmlCssStyleBuilder', 'aspose.words_foss.rw.vml.vmlcssstylebuilder', 'VmlCssStyleBuilder')
    VmlDiagramWriter = _lazy_import(globals(), 'VmlDiagramWriter', 'aspose.words_foss.rw.vml.vmldiagramwriter', 'VmlDiagramWriter')
    VmlExtrusionWriter = _lazy_import(globals(), 'VmlExtrusionWriter', 'aspose.words_foss.rw.vml.vmlextrusionwriter', 'VmlExtrusionWriter')
    VmlFillWriter = _lazy_import(globals(), 'VmlFillWriter', 'aspose.words_foss.rw.vml.vmlfillwriter', 'VmlFillWriter')
    VmlGeoTextWriter = _lazy_import(globals(), 'VmlGeoTextWriter', 'aspose.words_foss.rw.vml.vmlgeotextwriter', 'VmlGeoTextWriter')
    VmlGeoWriter = _lazy_import(globals(), 'VmlGeoWriter', 'aspose.words_foss.rw.vml.vmlgeowriter', 'VmlGeoWriter')
    VmlImagedataWriter = _lazy_import(globals(), 'VmlImagedataWriter', 'aspose.words_foss.rw.vml.vmlimagedatawriter', 'VmlImagedataWriter')
    VmlLockWriter = _lazy_import(globals(), 'VmlLockWriter', 'aspose.words_foss.rw.vml.vmllockwriter', 'VmlLockWriter')
    VmlShadowWriter = _lazy_import(globals(), 'VmlShadowWriter', 'aspose.words_foss.rw.vml.vmlshadowwriter', 'VmlShadowWriter')
    VmlSignatureLinesWriter = _lazy_import(globals(), 'VmlSignatureLinesWriter', 'aspose.words_foss.rw.vml.vmlsignaturelineswriter', 'VmlSignatureLinesWriter')
    VmlStrokeWriter = _lazy_import(globals(), 'VmlStrokeWriter', 'aspose.words_foss.rw.vml.vmlstrokewriter', 'VmlStrokeWriter')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    shapeattrcategory = _lazy_import(globals(), 'shapeattrcategory', 'aspose.words_foss.model.drawing.core', 'shapeattrcategory')
    shapetypelibrary = _lazy_import(globals(), 'shapetypelibrary', 'aspose.words_foss.model.drawing', 'shapetypelibrary')
    vmlenum = _lazy_import(globals(), 'vmlenum', 'aspose.words_foss.rw.vml', 'vmlenum')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')


@overload
def write(shape: ShapeBase, builder: NrxXmlBuilder, context: IVmlShapeWriterContext, /) -> None: ...
@overload
def write(shape: ShapeBase, isBackGround: bool, builder: NrxXmlBuilder, context: IVmlShapeWriterContext, /) -> None: ...
def write(shape: ShapeBase, builder: NrxXmlBuilder | bool, context: IVmlShapeWriterContext | NrxXmlBuilder, context_4: IVmlShapeWriterContext = ..., /) -> None:
    from aspose.words_foss.rw.vml import vmlshapewriter

    if context_4 is ...:
        is_back_ground = False
        nrx_builder = builder
        ctx = context
    else:
        is_back_ground = builder
        nrx_builder = context
        ctx = context_4

    shape_element_name = "v:shape"
    shape_type_id = None
    need_shape_type_xml = False

    shape_type = shape.shape_type
    if shape_type == ShapeType.Group:
        shape_element_name = "v:group"
    elif shape_type == ShapeType.NonPrimitive:
        # TODO 3 Sometimes NonPrimitive is output as polyline and sometimes as shape.
        shape_element_name = "v:shape"
    elif shape_type == ShapeType.Rectangle:
        shape_element_name = "v:rect"
    elif shape_type == ShapeType.RoundRectangle:
        shape_element_name = "v:roundrect"
    elif shape_type == ShapeType.Ellipse:
        shape_element_name = "v:oval"
    elif shape_type == ShapeType.Line:
        shape_element_name = "v:line"
    elif shape_type == ShapeType.OleControl:
        # Word exports Forms2OleControls as Image shape type.
        embedded_object = shape.embedded_object
        resolved_type = (
            ShapeType.Image
            if (embedded_object is not None and embedded_object.is_forms_2_ole_control_internal)
            else shape_type
        )
        shape_type_id = "#_x0000_t" + str(int(resolved_type))
        need_shape_type_xml = True
    elif shape_type == ShapeType.OleObject:
        # This shape type in the model uses the Image shape type in the document.
        shape_type_id = "#_x0000_t" + str(int(ShapeType.Image))
        need_shape_type_xml = True
    else:
        shape_type_id = "#_x0000_t" + str(int(shape_type))
        need_shape_type_xml = True

    if is_back_ground:
        shape_element_name = "v:background"

    fill_writer = VmlFillWriter(shape, nrx_builder, ctx)
    stroke_writer = VmlStrokeWriter(nrx_builder, ctx)
    imagedata_writer = VmlImagedataWriter(shape, nrx_builder, ctx)
    shadow_writer = VmlShadowWriter(nrx_builder, ctx)
    extrusion_writer = VmlExtrusionWriter(nrx_builder, ctx)
    geo_writer = VmlGeoWriter(shape, nrx_builder)
    geo_text_writer = VmlGeoTextWriter(nrx_builder)
    lock_writer = VmlLockWriter(nrx_builder)
    diagram_writer = VmlDiagramWriter(ctx, nrx_builder)
    callout_writer = VmlCalloutWriter(nrx_builder)
    sign_writer = VmlSignatureLinesWriter(nrx_builder)

    diagram_layout = None
    diagram_node_kind = None

    # Collect existing attributes.
    props = IntToObjDictionary()

    shape_pr = shape.shape_pr
    for i in range(shape_pr.count):
        key = shape_pr.get_key(i)
        value = shape_pr.get_by_index(i)

        # Perform check what sub-elements of shape should be written.
        category = key & shapeattrcategory.CategoryMask
        if category == shapeattrcategory.Fill:
            fill_writer.add_attribute(key, value)
        elif category == shapeattrcategory.Line:
            if key == shapeattr.LineArrowHeadsOK:
                geo_writer.add_attribute(key, value)
            else:
                stroke_writer.add_attribute(key, value)
        elif category == shapeattrcategory.Blip:
            imagedata_writer.add_attribute(key, value)
        elif category == shapeattrcategory.Shadow:
            shadow_writer.add_attribute(key, value)
        elif category == shapeattrcategory.ThreeDObject or category == shapeattrcategory.ThreeDStyle:
            extrusion_writer.add_attribute(key, value)
        elif category == shapeattrcategory.Geometry:
            geo_writer.add_attribute(key, value)
        elif category == shapeattrcategory.GeoText:
            geo_text_writer.add_attribute(key, value)
        elif category == shapeattrcategory.Protection:
            lock_writer.add_attribute(key, value)
        elif category == shapeattrcategory.Diagram:
            diagram_writer.add_attribute(key, value)
        elif category == shapeattrcategory.Callout:
            callout_writer.add_attribute(key, value)
        else:
            # All other attribute categories are handled to here. Act on the attribute key.
            if key == shapeattr.FillImageBytes:
                fill_writer.add_attribute(key, value)
            elif key == shapeattr.LineImageBytes:
                stroke_writer.add_attribute(key, value)
            elif key in (
                shapeattr.ImageBytes,
                shapeattr.ImageSourceFullName,
                shapeattr.ImageTitle,
            ):
                imagedata_writer.add_attribute(key, value)
            elif key == shapeattr.LockShapeType:
                lock_writer.add_attribute(key, value)
            elif key in (
                shapeattr.BWMode,
                shapeattr.BWNormal,
                shapeattr.BWPure,
            ):
                props[key] = vmlenum.bw_mode_to_vml(BWMode(value))
            elif key == shapeattr.DiagramNodeLayout:
                diagram_layout = formatterpal.int_to_xml(int(value))
            elif key == shapeattr.DiagramNodeKind:
                diagram_node_kind = formatterpal.int_to_xml(int(value))
            elif key in (
                shapeattr.CoordOriginX,
                shapeattr.CoordOriginY,
                shapeattr.CoordSizeWidth,
                shapeattr.CoordSizeHeight,
            ):
                props[key] = value
            elif key == shapeattr.Flip:
                props[key] = vmlenum.flip_orientation_to_vml(FlipOrientation(value))
            elif key == shapeattr.HorizontalAlignment:
                ha = HorizontalAlignment(value)
                if ha != HorizontalAlignment.None_:
                    props[key] = styleconvertutil.horizontal_alignment_to_xml(ha)
            elif key == shapeattr.RelativeHorizontalPosition:
                rhp = RelativeHorizontalPosition(value)
                if rhp != RelativeHorizontalPosition.Column:
                    props[key] = styleconvertutil.relative_horizontal_position_to_xml(rhp)
            elif key == shapeattr.VerticalAlignment:
                va = VerticalAlignment(value)
                if va != VerticalAlignment.None_:
                    props[key] = styleconvertutil.vertical_alignment_to_xml(va)
            elif key == shapeattr.RelativeVerticalPosition:
                rvp = RelativeVerticalPosition(value)
                if rvp != RelativeVerticalPosition.Paragraph:
                    props[key] = styleconvertutil.relative_vertical_position_to_xml(rvp)
            elif key in (
                shapeattr.DistanceBottom,
                shapeattr.DistanceLeft,
                shapeattr.DistanceRight,
                shapeattr.DistanceTop,
            ):
                props[key] = convertutilcore.emu_to_point(int(value))
            elif key == shapeattr.ConnectorType:
                props[key] = vmlenum.connector_type_to_vml(ConnectorType(value))
            elif key == shapeattr.TextboxWrapMode:
                props[key] = vmlenum.textbox_wrap_mode_to_vml(TextBoxWrapMode(value))
            elif key == shapeattr.TextboxAnchor:
                props[key] = vmlenum.textbox_anchor_to_vml(TextBoxAnchor(value))
            elif key == shapeattr.TextboxFitShapeToText:
                if bool(value):
                    props[key] = "t"
            elif key == shapeattr.HRAlign:
                hr_align = HorizontalRuleAlignment(value)
                if hr_align != HorizontalRuleAlignment.Left:
                    props[key] = vmlenum.hr_align_to_vml(hr_align)
            elif key in (
                shapeattr.LeftPercent,
                shapeattr.TopPercent,
                shapeattr.WidthPercent,
                shapeattr.HeightPercent,
            ):
                props[key] = formatterpal.int_to_str(int(value))
            elif key == shapeattr.RelativeWidth:
                props[key] = styleconvertutil.relative_width_to_xml(RelativeHorizontalSize(value))
            elif key == shapeattr.RelativeHeight:
                props[key] = styleconvertutil.relative_height_to_xml(RelativeVerticalSize(value))
            elif key in (
                shapeattr.SigSetupAddlXml,
                shapeattr.SigSetupAllowComments,
                shapeattr.SigSetupId,
                shapeattr.IsSignatureLine,
                shapeattr.SigSetupProvId,
                shapeattr.SigSetupShowSignDate,
                shapeattr.SigSetupSignInst,
                shapeattr.SigSetupProvUrl,
                shapeattr.SigSetupSuggSigner,
                shapeattr.SigSetupSuggSigner2,
                shapeattr.SigSetupSuggSignerEmail,
                shapeattr.SigSetupSignInstSet,
            ):
                sign_writer.add_attribute(key, value)
            else:
                props[key] = value

    # RK Here writing begins.

    script_anchor = props[shapeattr.ScriptAnchor]
    if not ctx.is_docx and (script_anchor is not None) and bool(script_anchor):
        script_language_name_value = props[shapeattr.ScriptLanguageName]
        if script_language_name_value is not None:
            script_language_name = (
                script_language_name_value if isinstance(script_language_name_value, str) else None
            )
        else:
            script_language_name = vmlenum.script_language_to_vml(props[shapeattr.ScriptLanguage])

        nrx_builder.start_element("w:scriptAnchor")
        nrx_builder.write_element("w:language", script_language_name)
        script_type = props[shapeattr.ScriptType]
        nrx_builder.write_element("w:args", script_type if isinstance(script_type, str) else None)
        script_text = props[shapeattr.ScriptText]
        nrx_builder.write_element("w:scriptText", script_text if isinstance(script_text, str) else None)

        # RK Note we exit here.
        return

    # Write shape type definition from Resources\ShapeTypes.txt.
    if need_shape_type_xml and shape_type_id not in ctx.shape_types_written:
        ctx.shape_types_written.append(shape_type_id)
        # shapeTypeId string has format "#_x0000_t{0}"
        shape_type_xml = shapetypelibrary.get_shape_type_xml(shape_type_id)
        if stringutil.has_chars(shape_type_xml):
            nrx_builder.write_raw("\r\n")
            nrx_builder.write_raw(shape_type_xml)
            nrx_builder.write_raw("\r\n")

    if imagedata_writer.image_bytes is not None:
        imagedata_writer.image_name = ctx.write_image_bin_data(imagedata_writer.image_bytes)

        # andrnosk: WORDSNET-6431 If SourceFullName is an empty string or null, the image is not linked.
        if stringutil.has_chars(imagedata_writer.image_source_full_name) and (
            imagedata_writer.image_source_full_name != imagedata_writer.image_name
        ):
            imagedata_writer.image_source_full_name = ctx.write_image_link(
                imagedata_writer.image_source_full_name
            )
    elif stringutil.has_chars(imagedata_writer.image_source_full_name):
        imagedata_writer.image_name = ctx.write_image_link(imagedata_writer.image_source_full_name)

    if fill_writer.image_bytes is not None:
        fill_writer.image_name = ctx.write_image_bin_data(fill_writer.image_bytes)

    if stroke_writer.image_bytes is not None:
        stroke_writer.image_name = ctx.write_image_bin_data(stroke_writer.image_bytes)

    vml_builder = VmlBuilder(nrx_builder)
    nrx_builder.start_element(shape_element_name)

    if shape.shape_type == ShapeType.CustomShape:
        # RK This seems to be what MS Word is writing for custom shapes.
        shape_name = props[shapeattr.ShapeName]
        if stringutil.has_chars(shape_name):
            vml_builder.write_vml_attribute("id", shape_name)
            vml_builder.write_vml_attribute("o:spid", nrxxmlutil.get_shape_id(shape))
        else:
            vml_builder.write_vml_attribute("id", nrxxmlutil.get_shape_id(shape))

        # If the following attributes are null, then we assign some default values to them.
        if stroke_writer.line_join_style is None:
            stroke_writer.line_join_style = "miter"

        # RK Custom shapes seem to always output coord size in MS Word.
        if props[shapeattr.CoordSizeWidth] is None:
            props[shapeattr.CoordSizeWidth] = shape.coord_size_width
        if props[shapeattr.CoordSizeHeight] is None:
            props[shapeattr.CoordSizeHeight] = shape.coord_size_height
    elif stringutil.has_chars(props[shapeattr.ShapeName]) and not ctx.save_info.LinkedShapeNameConflict:
        # RK Shape has name. In this case it is written is VML shape id
        # and the shape id from the model is written as VML shape spid.
        # WORDSNET-11823 If shape is OLE control, despite this shape has name
        # MS Word writes shape id to correctly link shape with OLE control.
        if shape.is_ole_control:
            vml_builder.write_vml_attribute("id", nrxxmlutil.get_shape_id(shape))
        else:
            shape_name = props[shapeattr.ShapeName]
            vml_builder.write_vml_attribute("id", shape_name)
            vml_builder.write_vml_attribute("o:spid", nrxxmlutil.get_shape_id(shape))
        vml_builder.write_vml_attribute("type", shape_type_id)
    else:
        # RK Shape has no name. Shape id is written as VML shape id.
        shape_name = nrxxmlutil.get_shape_id(shape)

        vml_builder.write_vml_attribute("id", shape_name)
        vml_builder.write_vml_attribute("type", shape_type_id)

    # WORDSNET-19028 We need write 'editas' if it present, the same as word.
    if stringutil.has_chars(diagram_writer.edit_as):
        vml_builder.write_vml_attribute("editas", diagram_writer.edit_as)

    # WORDSNET-16036 Write coordsize if only one dimension (width or height) is defined.
    if props[shapeattr.CoordSizeWidth] is None and props[shapeattr.CoordSizeHeight] is not None:
        props[shapeattr.CoordSizeWidth] = shape.coord_size_width
    elif props[shapeattr.CoordSizeWidth] is not None and props[shapeattr.CoordSizeHeight] is None:
        props[shapeattr.CoordSizeHeight] = shape.coord_size_height

    alt_text = ShapeBase.generate_alt_text(
        props[shapeattr.ShapeTitle],
        props[shapeattr.ShapeDescription],
    )

    if not (shape.is_inline and shape.is_image):
        # These attributes are not written for inline pictures.
        # Inline pictures are enclosed in hyperlink field instead.
        vml_builder.write_vml_attribute("href", props[shapeattr.HyperlinkAddress])
        vml_builder.write_vml_attribute("target", props[shapeattr.HyperlinkTarget])
        vml_builder.write_vml_attribute("title", props[shapeattr.ScreenTip])

    # andrnosk: WORDSNET-6836 Preserve shape description.
    if stringutil.has_chars(alt_text):
        vml_builder.write_vml_attribute("alt", alt_text)

    if not is_back_ground:
        style = VmlCssStyleBuilder()

        # Mimic MS Word behavior and write only "width"/"height" for picture bullet shape.
        if shape.is_picture_bullet:
            style.add("width", vmlutil.distance_to_vml(shape.width, shape.is_top_level))
            style.add("height", vmlutil.distance_to_vml(shape.height, shape.is_top_level))
        else:
            if not shape.is_inline:
                style.add("position", "absolute")

            # Top level distances seem to be always written in points.
            # Nested shape distances seem to be always written without measurement units.
            margin_prefix = ""

            if shape.is_top_level:
                margin_prefix = "margin-"

            if shape.shape_type != ShapeType.Line:
                if not shape.is_inline:
                    if shape.is_top_level or shape.left != 0:
                        style.add(margin_prefix + "left", vmlutil.distance_to_vml(shape.left, shape.is_top_level))

                    if shape.is_top_level or shape.top != 0:
                        style.add(margin_prefix + "top", vmlutil.distance_to_vml(shape.top, shape.is_top_level))

                style.add("width", vmlutil.distance_to_vml(shape.width, shape.is_top_level))
                style.add("height", vmlutil.distance_to_vml(shape.height, shape.is_top_level))

            rotation_obj = props[shapeattr.TransformRotation]
            if rotation_obj is not None:
                rotation = int(rotation_obj)
                if rotation != 0:
                    style.add("rotation", vmlutil.fixed_degrees_to_vml(rotation))

            if stringutil.has_chars(props[shapeattr.Flip]):
                style.add("flip", props[shapeattr.Flip])

            if shape.is_top_level and not shape.is_inline:
                style.add("z-index", ctx.save_info.get_shape_z_index(shape))

            if props[shapeattr.Hidden] is not None:
                # Occurs in Demo2007\NewsletterFamily.doc and Demo2007\NewsletterTravel.doc.
                style.add("visibility", "hidden" if bool(props[shapeattr.Hidden]) else "visible")

            if props[shapeattr.EditedWrap] is not None:
                # Only 'false' values are written.
                style.add("mso-wrap-edited", "" if bool(props[shapeattr.EditedWrap]) else "f")

            style.add(
                "mso-wrap-distance-left",
                vmlutil.distance_to_vml(props[shapeattr.DistanceLeft], shape.is_top_level),
            )
            style.add(
                "mso-wrap-distance-top",
                vmlutil.distance_to_vml(props[shapeattr.DistanceTop], shape.is_top_level),
            )
            style.add(
                "mso-wrap-distance-right",
                vmlutil.distance_to_vml(props[shapeattr.DistanceRight], shape.is_top_level),
            )
            style.add(
                "mso-wrap-distance-bottom",
                vmlutil.distance_to_vml(props[shapeattr.DistanceBottom], shape.is_top_level),
            )

            style.add("mso-position-horizontal", props[shapeattr.HorizontalAlignment])
            style.add("mso-position-horizontal-relative", props[shapeattr.RelativeHorizontalPosition])
            style.add("mso-position-vertical", props[shapeattr.VerticalAlignment])
            style.add("mso-position-vertical-relative", props[shapeattr.RelativeVerticalPosition])

            # These are Word 2007 only attributes.
            if ctx.is_docx:
                style.add("mso-left-percent", props[shapeattr.LeftPercent])
                style.add("mso-top-percent", props[shapeattr.TopPercent])
                style.add("mso-width-percent", props[shapeattr.WidthPercent])
                style.add("mso-height-percent", props[shapeattr.HeightPercent])
                style.add("mso-width-relative", props[shapeattr.RelativeWidth])
                style.add("mso-height-relative", props[shapeattr.RelativeHeight])

            style.add("mso-wrap-style", props[shapeattr.TextboxWrapMode])
            style.add("v-text-anchor", props[shapeattr.TextboxAnchor])

        nrx_builder.write_attribute("style", style.to_css())

    if props[shapeattr.EquationXML] is not None:
        nrx_builder.write_attribute(
            "equationxml",
            Encoding.UTF8.get_string(props[shapeattr.EquationXML]),
        )

    nrx_builder.write_attribute("w:themeColor", props[shapeattr.ThemeColor])
    nrx_builder.write_attribute("w:themeShade", props[shapeattr.ThemeShade])
    nrx_builder.write_attribute("w:themeTint", props[shapeattr.ThemeTint])

    nrx_builder.write_attribute("o:bwmode", props[shapeattr.BWMode])
    nrx_builder.write_attribute("o:bwpure", props[shapeattr.BWPure])
    nrx_builder.write_attribute("o:bwnormal", props[shapeattr.BWNormal])

    if not is_back_ground:
        vml_builder.write_vml_attribute("o:oleicon", props[shapeattr.OleIcon])

    if shape.is_inline and shape.is_ole:
        nrx_builder.write_attribute_string("o:ole", "")

    if shape.is_inline:
        nrx_builder.write_attribute(
            "o:bordertopcolor",
            vmlutil.border_to_vml_color(props[shapeattr.BorderTop], ctx),
        )
        nrx_builder.write_attribute(
            "o:borderleftcolor",
            vmlutil.border_to_vml_color(props[shapeattr.BorderLeft], ctx),
        )
        nrx_builder.write_attribute(
            "o:borderbottomcolor",
            vmlutil.border_to_vml_color(props[shapeattr.BorderBottom], ctx),
        )
        nrx_builder.write_attribute(
            "o:borderrightcolor",
            vmlutil.border_to_vml_color(props[shapeattr.BorderRight], ctx),
        )

    # write attributes for predefined shapes
    if shape.shape_type == ShapeType.Line:
        vmlshapewriter.write_line_coordinates(shape, vml_builder)

    if shape.shape_type == ShapeType.RoundRectangle:
        vml_builder.write_vml_attribute(
            "arcsize",
            vmlutil.fixed_to_vml(vmlshapewriter.adj_1_to_arc_size(shape)),
        )

    # RK Is it supposed to be written always?
    vmlshapewriter.write_point(
        nrx_builder, props, shapeattr.CoordOriginX, shapeattr.CoordOriginY, "coordorigin"
    )
    vmlshapewriter.write_point(
        nrx_builder, props, shapeattr.CoordSizeWidth, shapeattr.CoordSizeHeight, "coordsize"
    )

    vml_builder.write_vml_attribute_if_not_default("o:allowincell", props[shapeattr.AllowInCell], True)
    vml_builder.write_vml_attribute_if_not_default("o:allowoverlap", props[shapeattr.AllowOverlap], True)

    if shape.shape_type == ShapeType.CustomShape:
        vml_builder.write_vml_attribute("o:spt", "100")

    if diagram_layout is not None:
        nrx_builder.write_attribute("o:dgmlayout", diagram_layout)

    if diagram_node_kind is not None:
        nrx_builder.write_attribute("o:dgmnodekind", diagram_node_kind)

    vml_builder.write_vml_attribute("o:connectortype", props[shapeattr.ConnectorType])

    geo_writer.write_adj_attribute()

    geo_writer.write_path_attribute()

    vml_builder.write_vml_attribute("o:preferrelative", props[shapeattr.PreferRelativeResize])
    vml_builder.write_vml_attribute("o:button", props[shapeattr.Button])

    # VA: MS Word does not write o:hrheight and o:hrwidth values to WordML. So I won't either.
    # RK: I agree. In fact there HRWidth and HRHeight attributes are no longer in the model.
    vml_builder.write_vml_attribute("o:hrpct", props[shapeattr.HRPct])
    vml_builder.write_vml_attribute("o:hralign", props[shapeattr.HRAlign])
    vml_builder.write_vml_attribute("o:hrstd", props[shapeattr.HRStandard])
    vml_builder.write_vml_attribute("o:hrnoshade", props[shapeattr.HRNoShade])
    vml_builder.write_vml_attribute("o:hr", props[shapeattr.HROn])

    vml_builder.write_vml_attribute("o:bullet", props[shapeattr.PictureBullet])

    vmlshapewriter.write_wrap_polygon(nrx_builder, props[shapeattr.WrapPolygonVertices])

    fill_writer.write_attributes()

    if not is_back_ground:
        stroke_writer.write_attributes()

    # Write 'v:fill' element.
    fill_writer.write()

    # Write 'v:stroke' element.
    stroke_writer.write()

    # Write 'v:imagedata' element.
    imagedata_writer.write()

    # Write 'v:shadow' element.
    shadow_writer.write()

    # Write 'o:extrusion' element.
    extrusion_writer.write()

    # andrnosk: WORDSNET-7738 v:path should be written for v:shape and for v:rect too.
    if shape_element_name == "v:shape" or shape_element_name == "v:rect":
        geo_writer.write_formulas()
        geo_writer.write_path()
        geo_text_writer.write()
        geo_writer.write_handles()

    # Write 'o:lock' element.
    if not is_back_ground:
        lock_writer.write()

    # Write 'o:ink' element.
    if shape.ink_data is not None:
        nrx_builder.start_element("o:ink")
        nrx_builder.write_attribute("i", shape.ink_data)
        vml_builder.write_vml_attribute("annotation", shape.ink_annotation)
        nrx_builder.end_element()

    # Write 'o:signatureline' element.
    sign_writer.write()

    # Write 'o:diagram' element.
    diagram_writer.write_diagram_element()

    # Write 'o:callout' element.
    callout_writer.write()

    vmlshapewriter.write_w_10_border("w10:bordertop", props[shapeattr.BorderTop], nrx_builder)
    vmlshapewriter.write_w_10_border("w10:borderleft", props[shapeattr.BorderLeft], nrx_builder)
    vmlshapewriter.write_w_10_border("w10:borderbottom", props[shapeattr.BorderBottom], nrx_builder)
    vmlshapewriter.write_w_10_border("w10:borderright", props[shapeattr.BorderRight], nrx_builder)

    is_shape_linked = ctx.save_info.LinkedShapeIds.contains(shape.id)

    if not shape.is_group and (shape.has_child_nodes or is_shape_linked):
        nrx_builder.start_element("v:textbox")

        textbox_style = VmlCssStyleBuilder()

        if props.contains_key(shapeattr.TextboxLayoutFlow):
            layout_flow = LayoutFlow(props[shapeattr.TextboxLayoutFlow])
            if layout_flow == LayoutFlow.BottomToTop:
                textbox_style.add("layout-flow", "vertical")
                textbox_style.add("mso-layout-flow-alt", "bottom-to-top")
            else:
                textbox_style.add("layout-flow", vmlenum.layout_flow_to_vml(layout_flow))

        next_shape_id = shape.textbox_next_shape_id
        if next_shape_id != 0:
            next_shape = ctx.save_info.Shapes[next_shape_id]

            if stringutil.has_chars(next_shape.name) and not ctx.save_info.LinkedShapeNameConflict:
                link = "#" + next_shape.name
            else:
                link = "#" + nrxxmlutil.get_shape_id(next_shape)

            textbox_style.add("mso-next-textbox", link)

        textbox_style.add("mso-fit-shape-to-text", props[shapeattr.TextboxFitShapeToText])
        vml_builder.write_vml_attribute("style", textbox_style.to_css())
        vml_builder.write_vml_attribute("inset", vmlutil.get_inset(props))

        nrx_builder.start_element("w:txbxContent")

        if not shape.has_child_nodes and is_shape_linked:
            nrx_builder.end_element("w:txbxContent")
            nrx_builder.end_element("v:textbox")
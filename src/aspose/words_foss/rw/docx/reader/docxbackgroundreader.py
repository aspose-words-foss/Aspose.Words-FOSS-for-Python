from __future__ import annotations
from typing import TYPE_CHECKING



from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.drawing.shape import Shape
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.document.alternatecontent import AlternateContent
    from aspose.words_foss.rw.nrx.reader.nrxrunreaderbase import NrxRunReaderBase
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.rw.vml.vmlcolor import vml_to_color
    from aspose.words_foss.rw.vml.vmlshapereader import VmlShapeReader
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    AlternateContent = _lazy_import(globals(), 'AlternateContent', 'aspose.words_foss.model.document.alternatecontent', 'AlternateContent')
    NrxRunReaderBase = _lazy_import(globals(), 'NrxRunReaderBase', 'aspose.words_foss.rw.nrx.reader.nrxrunreaderbase', 'NrxRunReaderBase')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    vml_to_color = _lazy_import(globals(), 'vml_to_color', 'aspose.words_foss.rw.vml.vmlcolor', 'vml_to_color')
    VmlShapeReader = _lazy_import(globals(), 'VmlShapeReader', 'aspose.words_foss.rw.vml.vmlshapereader', 'VmlShapeReader')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase


def create_default_background_shape(document: "DocumentBase") -> Shape:
    return Shape(document, ShapeType.Rectangle)


def read(reader: "DocxDocumentReaderBase") -> None:
    xml_reader = reader.xml_reader

    color = None
    theme_color = None
    theme_shade = None
    theme_tint = None

    while xml_reader.move_to_next_attribute():
        local_name = xml_reader.local_name
        if local_name == "color":  # w:color
            color = vml_to_color(xml_reader.value)
            # RK Default is white. DOC files do not have this attribute when the color is white.
            # Let's pretend we don't have it too to make gold ExportImport tests pass.
            if color == DrColor.White:
                color = None
        elif local_name == "themeColor":
            theme_color = xml_reader.value
        elif local_name == "themeShade":
            theme_shade = xml_reader.value
        elif local_name == "themeTint":
            theme_tint = xml_reader.value
        else:
            # Do nothing.
            pass
    xml_reader.move_to_element()

    shape = read_shape(reader)
    if shape is None:
        shape = create_default_background_shape(reader.document)

    reader.document.set_background_shape_safe(shape)

    if color is not None:
        shape.set_shape_attr_internal(shapeattr.FillColor, color)
    if theme_color is not None:
        shape.set_shape_attr_internal(shapeattr.ThemeColor, theme_color)
    if theme_shade is not None:
        shape.set_shape_attr_internal(shapeattr.ThemeShade, theme_shade)
    if theme_tint is not None:
        shape.set_shape_attr_internal(shapeattr.ThemeTint, theme_tint)


def read_alternate_content(reader: "DocxDocumentReaderBase") -> Shape:
    shape = None
    fallback_shape = None
    xml_reader = reader.xml_reader

    while xml_reader.read_child("AlternateContent"):
        # Choice and Fallback, are used to provide alternates for specified content.
        local_name = xml_reader.local_name
        if local_name == "Choice":
            shape = read_choice(reader)
        elif local_name == "Fallback":
            fallback_shape = read_shape(reader)
        else:
            xml_reader.ignore_element(
                WarningType.UnexpectedContent, WarningSource.Nrx, xml_reader.local_name
            )

    if fallback_shape is not None:
        if shape is None:
            if fallback_shape.markup_language == ShapeMarkupLanguage.Vml:
                return fallback_shape
            shape = create_default_background_shape(reader.document)
            shape.run_pr.alternate_content = AlternateContent()
        alternate_content = shape.run_pr.alternate_content
        fallback_container = Paragraph(reader.document)
        fallback_container.append_child(fallback_shape)
        alternate_content.fall_back = fallback_container
    else:
        if shape is not None:
            shape.run_pr.remove(fontattr.AlternateContent)

    return shape


def read_choice(reader: "DocxDocumentReaderBase") -> Shape:
    choice_matched = False
    alternate_content = AlternateContent()
    xml_reader = reader.xml_reader

    while xml_reader.move_to_next_attribute():
        local_name = xml_reader.local_name
        if local_name == "Requires":
            # The Requires attribute specifies a set of space-delimited namespaces that must be
            # understood in order to select that choice.
            prefix = xml_reader.value
            if stringutil.has_chars(prefix) and NrxRunReaderBase.is_allowed_choice_requirement(
                xml_reader.lookup_namespace(prefix)
            ):
                choice_matched = True
                alternate_content.requires = prefix
        else:
            xml_reader.warn(
                WarningType.UnexpectedContent, WarningSource.Nrx, xml_reader.local_name
            )
    xml_reader.move_to_element()

    if choice_matched:
        shape = read_shape(reader)
        if shape is None:  # choice may be empty
            shape = create_default_background_shape(reader.document)
        shape.run_pr.alternate_content = alternate_content
        return shape
    else:
        xml_reader.ignore_element()
        return None


def read_shape(reader: "DocxDocumentReaderBase") -> Shape:
    xml_reader = reader.xml_reader
    shape = None
    tag_name = xml_reader.local_name
    while xml_reader.read_child(tag_name):
        local_name = xml_reader.local_name
        if local_name == "background":  # v:background
            shape = create_default_background_shape(reader.document)
            VmlShapeReader.read_shape(reader, shape)
        elif local_name == "AlternateContent":
            shape = read_alternate_content(reader)
        elif local_name == "drawing":
            shape = reader.read_drawing(RunPr())
            reader.document.remove_child(shape)  # shape is inserting into document during reading
        else:
            xml_reader.ignore_element()
    return shape
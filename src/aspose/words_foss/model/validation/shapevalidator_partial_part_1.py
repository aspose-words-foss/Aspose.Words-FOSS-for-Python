from __future__ import annotations
import uuid

from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole import oleutil
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.document import warningstrings
    from dotnet.exceptions import FormatException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.ole.core.htmloptionolecontrol import HtmlOptionOleControl
    from aspose.words_foss.rw.ole.ole2.ocxnamestream import OcxNameStream
    from aspose.words_foss.model.drawing.ole.core.oleobject import OleObject
    from aspose.words_foss.model.drawing.ole.core.oleobjecttype import OleObjectType
    from aspose.words_foss.model.drawing.ole.olecontrol import OleControl
    from aspose.words_foss.rw.ole.oleregistryinfo import OleRegistryInfo
    from aspose.words_foss.model.drawing.ole.core.ooxmlobject import OoxmlObject
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    oleutil = _lazy_import(globals(), 'oleutil', 'aspose.words_foss.rw.ole', 'oleutil')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    FormatException = _lazy_import(globals(), 'FormatException', 'dotnet.exceptions', 'FormatException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    HtmlOptionOleControl = _lazy_import(globals(), 'HtmlOptionOleControl', 'aspose.words_foss.model.drawing.ole.core.htmloptionolecontrol', 'HtmlOptionOleControl')
    OcxNameStream = _lazy_import(globals(), 'OcxNameStream', 'aspose.words_foss.rw.ole.ole2.ocxnamestream', 'OcxNameStream')
    OleObject = _lazy_import(globals(), 'OleObject', 'aspose.words_foss.model.drawing.ole.core.oleobject', 'OleObject')
    OleObjectType = _lazy_import(globals(), 'OleObjectType', 'aspose.words_foss.model.drawing.ole.core.oleobjecttype', 'OleObjectType')
    OleControl = _lazy_import(globals(), 'OleControl', 'aspose.words_foss.model.drawing.ole.olecontrol', 'OleControl')
    OleRegistryInfo = _lazy_import(globals(), 'OleRegistryInfo', 'aspose.words_foss.rw.ole.oleregistryinfo', 'OleRegistryInfo')
    OoxmlObject = _lazy_import(globals(), 'OoxmlObject', 'aspose.words_foss.model.drawing.ole.core.ooxmlobject', 'OoxmlObject')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class ShapeValidator_partial_part_1:
    @staticmethod
    def is_odt_chart(shape: Shape) -> bool:
        return shape.is_ole and (shape.ole_format.prog_id == "opendocument.ChartDocument.1")

    def process_ole_shape(self, oleShape: Shape) -> None:
        if self._ShapeValidator__save_info.SaveOptions.is_test_mode:
            self.update_ocx_name(oleShape)

        # For speed reason do following conversion only for "old" document formats.
        if not self._ShapeValidator__save_info.is_legacy_format:
            return

        embedded_object = oleShape.embedded_object
        if embedded_object is None:
            return

        prog_id = oleShape.ole_format.prog_id
        cls_id = OleRegistryInfo.get_cls_id(prog_id)
        try:
            clsid = str(uuid.UUID(cls_id))
        except ValueError:
            raise FormatException("Unrecognized Guid format.") from None
        if clsid == "00000000-0000-0000-0000-000000000000":
            self.warn(WarningType.UnexpectedContent, WarningSource.Shapes,
                      warningstrings.UnknownProgId.format(prog_id))

        ole_data = None

        ooxml_object = embedded_object if isinstance(embedded_object, OoxmlObject) else None
        if ooxml_object is not None:
            if oleShape.is_ooxml_control:
                self.warn(WarningType.DataLoss, WarningSource.Doc,
                          warningstrings.OoxmlControlNotSupported)
            else:
                # Wrap OOXML package to OLE object (note that original OOXML embed left unchanged):
                ole_data = oleutil.wrap_ooxml_package(
                    oleShape.ole_format.prog_id,
                    ooxml_object,
                    oleShape.ole_format.ole_icon)
        else:
            ole_object = embedded_object.get_ole_object()
            if ole_object is not None:
                ole_data = ole_object.data

                # If original document is DOCX the oleObject might miss Clsid but this is essential to be written to DOC/RTF/WML
                # otherwise Word shows error when object is double-clicked.
                if ole_data.clsid == "00000000-0000-0000-0000-000000000000":
                    ole_data.clsid = clsid

        if ole_data is not None:
            ms_word_id = oleutil.get_ms_word_id(embedded_object)
            self._ShapeValidator__save_info.AllOleObjects[ms_word_id] = ole_data

            ole_object_type = oleShape.ole_object_type
            if ole_object_type == OleObjectType.Control:
                self._ShapeValidator__save_info.HasOleControls = True
            elif ole_object_type == OleObjectType.Embedded:
                self._ShapeValidator__save_info.EmbeddedOleObjects[ms_word_id] = ole_data
            elif ole_object_type == OleObjectType.Linked:
                # Do nothing.
                pass
            else:
                raise InvalidOperationException("Unexpected OLE object type.")

    @staticmethod
    def update_ocx_name(oleShape: Shape) -> None:
        if oleShape.is_ole_control and (oleShape.ole_format.ole_object is not None):
            ole_data = oleShape.ole_format.ole_object.data

            # Update OCXNAMESTREAM.
            old_ocx_name_stream = OcxNameStream.read(ole_data)

            if old_ocx_name_stream is not None:
                new_ocx_name_stream = OcxNameStream(old_ocx_name_stream.value)
                new_ocx_name_stream.write(ole_data)

    @staticmethod
    def update_ole_control_image(shape: Shape) -> None:
        embedded_object = shape.embedded_object
        # Filter out controls other than HtmlOptionControl.
        if embedded_object is None or embedded_object.clsid_internal != OleControl.HtmlOptionClsid:
            return

        html_option_ole_control = (
            embedded_object if isinstance(embedded_object, HtmlOptionOleControl) else None)
        if html_option_ole_control is None:
            ole_object = embedded_object if isinstance(embedded_object, OleObject) else None
            if ole_object is not None and ole_object.data is not None:
                html_option_ole_control = OleControl.create(ole_object.data)

        if html_option_ole_control is None:
            return

        key = "RadioChecked" if html_option_ole_control.checked else "RadioUnchecked"
        image_bytes = oleutil.image_library()[key]
        shape.image_data.image_bytes = image_bytes
        shape.width = 20.25
        shape.height = 18.0

    def validate_text_plain_text_decoration(self, shape: ShapeBase) -> None:
        if ((shape.shape_type == ShapeType.TextPlainText)
                and (shape.markup_language == ShapeMarkupLanguage.Vml)
                and (shape.shape_pr[shapeattr.GeoTextUnderline] is not None)):
            self.warn(WarningType.MajorFormattingLoss, WarningSource.Shapes,
                      warningstrings.TextPlainTextDecorationInVml)
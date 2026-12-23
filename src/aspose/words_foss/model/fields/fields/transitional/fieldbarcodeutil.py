from __future__ import annotations
import typing

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.images import imageutil
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.fields.fields.transitional.barcodeparameters import BarcodeParameters
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.fields.transitional.ibarcodegenerator import IBarcodeGenerator
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')

BarcodeValueArgumentIndex: int = 0
BarcodeTypeArgumentIndex: int = 1
__no_generator_error_message: str = "Error! Bar code generator is not set."
__image_generation_error_message: str = "Error! Image was not generated."
__image_format_error_message: str = "Error! Image format is not recognized. Supported image formats are Bmp, Emf, Gif, Jpeg, Png, Tiff, Wmf, Pict, Ico, WebP, Svg."
SymbolHeightSwitch: str = "\\h"
SymbolRotationSwitch: str = "\\r"
ScalingFactorSwitch: str = "\\s"
DisplayTextSwitch: str = "\\t"
ForegroundColorSwitch: str = "\\f"
BackgroundColorSwitch: str = "\\b"
PosCodeStyleSwitch: str = "\\p"
CaseCodeStyleSwitch: str = "\\c"
AddStartStopCharSwitch: str = "\\d"
FixCheckDigitSwitch: str = "\\x"
ErrorCorrectionLevelSwitch: str = "\\q"


def generate_barcode_image(generator: IBarcodeGenerator, fieldType: FieldType, parameters: BarcodeParameters) -> typing.IO[bytes]:
    if fieldType == FieldType.FieldBarcode:
        return generator.get_old_barcode_image(parameters)
    if fieldType == FieldType.FieldDisplayBarcode:
        return generator.get_barcode_image(parameters)
    return None


def get_fake_result(fieldType: FieldType, document: Document, parameters: BarcodeParameters) -> NodeRange:
    result = get_fake_result_node(fieldType, document, parameters)
    return NodeRange(result, result)


def get_fake_result_node(fieldType: FieldType, document: Document, parameters: BarcodeParameters) -> Node:
    error_run_pr = RunPr()
    error_run_pr.bold = AttrBoolEx.True_

    generator = document.field_options.barcode_generator
    if generator is None:
        return Run(document, __no_generator_error_message, error_run_pr)

    image = generate_barcode_image(generator, fieldType, parameters)
    if image is None:
        return Run(document, __image_generation_error_message, error_run_pr)

    # Check whether the barcode data provided by IBarcodeGenerator is in supported image format.
    image_type = imageutil.get_image_type(image)
    if not imageutil.is_image(image_type):
        return Run(document, __image_format_error_message, error_run_pr)

    shape = Shape(document, ShapeType.Image)
    shape.image_data.set_image(image)

    # WORDSNET-14821 There are two stages of fields update. The common one, after which ShapeValidator is called,
    # and field's update through layout after which ShapeValidator is not called and zero shape size is not fixed.
    # So we have to validate zero shape size here.
    shape.make_size_valid()

    # WORDSNET-17480 Make sure generated image is rendered inline.
    shape.wrap_type = WrapType.Inline

    return shape


def get_switch_type(switchName: str) -> FieldSwitchType:
    if switchName in (DisplayTextSwitch, AddStartStopCharSwitch, FixCheckDigitSwitch):
        return FieldSwitchType.Flag
    if switchName in (SymbolHeightSwitch, SymbolRotationSwitch, ScalingFactorSwitch, ForegroundColorSwitch, BackgroundColorSwitch, PosCodeStyleSwitch, CaseCodeStyleSwitch, ErrorCorrectionLevelSwitch):
        return FieldSwitchType.HasArgument
    return FieldSwitchType.Unknown


def rebuild_field_code(field: Field, fieldTypeName: str) -> str:
    field_code_cache = field.field_code_cache

    is_in_quotes = field.result.startswith('"') and field.result.endswith('"')
    sb = StringBuilder()

    type_text = fieldTypeName if fieldTypeName is not None else field_code_cache.field_type
    if type_text is not None:
        sb.append(type_text)

    sb.append(' ')

    if not is_in_quotes:
        sb.append('"')

    sb.append(field.result)

    if not is_in_quotes:
        sb.append('"')

    for i in range(1, len(field_code_cache.arguments)):
        sb.append(' ')
        sb.append(field_code_cache.get_argument(i).text)

    for field_switch in field_code_cache.switches:
        sb.append(' ')
        sb.append(field_switch.name)
        sb.append(' ')
        sb.append(field_switch.argument.text)

    return sb.to_string()


def replace_merge_barcode(field: Field) -> None:
    # Create new field code from current arguments & switches.
    new_field_code = rebuild_field_code(field, "DISPLAYBARCODE")

    # Modify field type.
    field.set_field_type(FieldType.FieldDisplayBarcode)

    # Set new field code and forcibly invalidate field code cache.
    field.set_field_code(new_field_code)
    field.invalidate_field_code_cache()

    # Remove the result.
    field.remove_field_result()
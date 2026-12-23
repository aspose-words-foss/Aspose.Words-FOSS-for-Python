from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.words_foss.rw.nrx.reader.decodererrorfallback import DecoderErrorFallBack
    from aspose.words_foss.model.nrx.docxenum import docx_to_math_base_justification
    from aspose.words_foss.model.nrx.docxenum import docx_to_math_delimiter_shape
    from aspose.words_foss.model.nrx.docxenum import docx_to_math_limit_location
    from aspose.words_foss.model.nrx.docxenum import docx_to_math_position_type
    from aspose.words_foss.model.nrx.docxenum import docx_to_math_vertical_justification_type
    from aspose.words_foss.rw.nrx.reader.encodererrorfallback import EncoderErrorFallBack
    from aspose.words_foss.model.text.imathrunpr import IMathRunPr
    from aspose.words_foss.rw.nrx.reader.inrxmathreader import INrxMathReader
    from aspose.words_foss.model.math.mathbasejustification import MathBaseJustification
    from aspose.words_foss.model.math.mathmatrixcolumnpr import MathMatrixColumnPr
    from aspose.words_foss.model.math.mathmatrixcolumnprcollection import MathMatrixColumnPrCollection
    from aspose.words_foss.model.math.mathobject import MathObject
    from aspose.words_foss.model.math.mathobjectaccent import MathObjectAccent
    from aspose.words_foss.model.math.mathobjectargumentbase import MathObjectArgumentBase
    from aspose.words_foss.model.math.mathobjectarray import MathObjectArray
    from aspose.words_foss.model.math.mathobjectbar import MathObjectBar
    from aspose.words_foss.model.math.mathobjectdelimiter import MathObjectDelimiter
    from aspose.words_foss.model.math.mathobjectgroupcharacter import MathObjectGroupCharacter
    from aspose.words_foss.model.math.mathobjectmatrix import MathObjectMatrix
    from aspose.words_foss.model.math.mathobjectnary import MathObjectNAry
    from aspose.words_foss.model.math.mathposition import MathPosition
    from aspose.words_foss.model.math.mathspacingrule import MathSpacingRule
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.styles.styleconvertutil import xml_to_horizontal_alignment
else:
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    DecoderErrorFallBack = _lazy_import(globals(), 'DecoderErrorFallBack', 'aspose.words_foss.rw.nrx.reader.decodererrorfallback', 'DecoderErrorFallBack')
    docx_to_math_base_justification = _lazy_import(globals(), 'docx_to_math_base_justification', 'aspose.words_foss.model.nrx.docxenum', 'docx_to_math_base_justification')
    docx_to_math_delimiter_shape = _lazy_import(globals(), 'docx_to_math_delimiter_shape', 'aspose.words_foss.model.nrx.docxenum', 'docx_to_math_delimiter_shape')
    docx_to_math_limit_location = _lazy_import(globals(), 'docx_to_math_limit_location', 'aspose.words_foss.model.nrx.docxenum', 'docx_to_math_limit_location')
    docx_to_math_position_type = _lazy_import(globals(), 'docx_to_math_position_type', 'aspose.words_foss.model.nrx.docxenum', 'docx_to_math_position_type')
    docx_to_math_vertical_justification_type = _lazy_import(globals(), 'docx_to_math_vertical_justification_type', 'aspose.words_foss.model.nrx.docxenum', 'docx_to_math_vertical_justification_type')
    EncoderErrorFallBack = _lazy_import(globals(), 'EncoderErrorFallBack', 'aspose.words_foss.rw.nrx.reader.encodererrorfallback', 'EncoderErrorFallBack')
    MathMatrixColumnPr = _lazy_import(globals(), 'MathMatrixColumnPr', 'aspose.words_foss.model.math.mathmatrixcolumnpr', 'MathMatrixColumnPr')
    MathObject = _lazy_import(globals(), 'MathObject', 'aspose.words_foss.model.math.mathobject', 'MathObject')
    MathObjectAccent = _lazy_import(globals(), 'MathObjectAccent', 'aspose.words_foss.model.math.mathobjectaccent', 'MathObjectAccent')
    MathObjectArgumentBase = _lazy_import(globals(), 'MathObjectArgumentBase', 'aspose.words_foss.model.math.mathobjectargumentbase', 'MathObjectArgumentBase')
    MathSpacingRule = _lazy_import(globals(), 'MathSpacingRule', 'aspose.words_foss.model.math.mathspacingrule', 'MathSpacingRule')
    xml_to_horizontal_alignment = _lazy_import(globals(), 'xml_to_horizontal_alignment', 'aspose.words_foss.model.styles.styleconvertutil', 'xml_to_horizontal_alignment')


def decode_through_ascii(charValue: str, codePage: int) -> str:
    try:
        decoder_error_fallback = DecoderErrorFallBack()
        encoder_error_fallback = EncoderErrorFallBack()
        encoding = Encoding.get_encoding(codePage, encoder_error_fallback, decoder_error_fallback)
        ascii_bytes = encoding.get_bytes(charValue)

        utf8_encoding = Encoding.get_encoding(65001, encoder_error_fallback, decoder_error_fallback)
        result = utf8_encoding.get_string(ascii_bytes)
        if decoder_error_fallback.is_error or encoder_error_fallback.is_error:
            return None
        return result
    except Exception:
        return None


def is_valid_accent(value: str) -> bool:
    if value is None:
        return False
    if len(value) == 0:
        raise IndexOutOfRangeException()
    return MathObjectAccent.is_valid_accent(value[0])


def move_to_first(listOfInt: list[int], value: int) -> None:
    i = listOfInt.index(value) if value in listOfInt else -1
    if i > 0:
        listOfInt.pop(i)
        listOfInt.insert(0, value)


def read_accent_pr(reader: INrxMathReader, acc: MathObjectAccent, rPr: IMathRunPr) -> None:
    xml_reader = reader.xml_reader
    while xml_reader.read_child("accPr"):
        name = xml_reader.local_name
        if name == "chr":
            acc.character = read_char(reader, True)
        elif name == "ctrlPr":
            reader.read_ctrl_pr(rPr)
        else:
            xml_reader.ignore_element()


def read_arg_pr(reader: INrxMathReader, mathParent: MathObject) -> None:
    arg_sz = MathObjectArgumentBase.DefaultArgumentSize

    xml_reader = reader.xml_reader
    while xml_reader.read_child("argPr"):
        name = xml_reader.local_name
        if name == "argSz":
            arg_sz = xml_reader.read_int_val()
        else:
            xml_reader.ignore_element()

    if arg_sz != MathObjectArgumentBase.DefaultArgumentSize and isinstance(mathParent, MathObjectArgumentBase):
        mathParent.argument_size = arg_sz


def read_array_pr(reader: INrxMathReader, array: MathObjectArray, rPr: IMathRunPr) -> None:
    xml_reader = reader.xml_reader
    while xml_reader.read_child("eqArrPr"):
        name = xml_reader.local_name
        if name == "baseJc":
            array.base_justification = read_base_justification(
                xml_reader, reader.document_reader.compliance_info)
        elif name == "maxDist":
            array.is_maximum_distribution = xml_reader.read_bool_val()
        elif name == "objDist":
            array.is_object_distribution = xml_reader.read_bool_val()
        elif name == "rSp":
            array.row_spacing = xml_reader.read_int_val()
        elif name == "rSpRule":
            array.row_spacing_rule = read_gap_spacing_rule(xml_reader)
        elif name == "ctrlPr":
            reader.read_ctrl_pr(rPr)
        else:
            xml_reader.ignore_element()


def read_bar_pr(reader: INrxMathReader, bar: MathObjectBar, rPr: IMathRunPr) -> None:
    xml_reader = reader.xml_reader
    while xml_reader.read_child("barPr"):
        name = xml_reader.local_name
        if name == "pos":
            bar.position = read_position_val(xml_reader)
        elif name == "ctrlPr":
            reader.read_ctrl_pr(rPr)
        else:
            xml_reader.ignore_element()


def read_base_justification(xmlReader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> MathBaseJustification:
    return docx_to_math_base_justification(xmlReader.read_val(), complianceInfo)


@overload
def read_char(reader: INrxMathReader, /) -> str: ...
@overload
def read_char(reader: INrxMathReader, isAccent: bool, /) -> str: ...
def read_char(reader: INrxMathReader, isAccent: bool = ..., /) -> str:
    if isAccent is ...:
        isAccent = False

    result = reader.xml_reader.read_val()

    # C# Length counts UTF-16 code units: more than one unit is 2 or more bytes in UTF-16.
    if len(result.encode("utf-16-le", "surrogatepass")) > 2:
        result = try_decoding_through_ascii(result, isAccent, reader.document_reader)

    if len(result) > 0:
        first = result[0]
        if ord(first) > 0xFFFF:
            # result[0] is the first UTF-16 code unit: the high surrogate of the pair.
            first = chr(0xD800 + ((ord(first) - 0x10000) >> 10))
        return first
    return MathObject.EmptyCharacter


def read_delimiter_pr(reader: INrxMathReader, delimiter: MathObjectDelimiter, rPr: IMathRunPr) -> None:
    xml_reader = reader.xml_reader
    while xml_reader.read_child("dPr"):
        name = xml_reader.local_name
        if name == "begChr":
            delimiter.beginning_character = read_char(reader)
        elif name == "endChr":
            delimiter.ending_character = read_char(reader)
        elif name == "grow":
            delimiter.grow_to_match_operand = xml_reader.read_bool_val()
        elif name == "sepChr":
            delimiter.separator_character = read_char(reader)
        elif name == "shp":
            delimiter.delimiter_shape = docx_to_math_delimiter_shape(xml_reader.read_val())
        elif name == "ctrlPr":
            reader.read_ctrl_pr(rPr)
        else:
            xml_reader.ignore_element()


def read_gap_spacing_rule(xmlReader: NrxXmlReader) -> MathSpacingRule:
    val = xmlReader.read_int_val()
    return MathSpacingRule(0 if val < 0 else 4 if val > 4 else val)


def read_group_chr_pr(reader: INrxMathReader, groupChar: MathObjectGroupCharacter, rPr: IMathRunPr) -> None:
    xml_reader = reader.xml_reader
    while xml_reader.read_child("groupChrPr"):
        name = xml_reader.local_name
        if name == "chr":
            groupChar.character = read_char(reader)
        elif name == "pos":
            groupChar.position = read_position_val(xml_reader)
        elif name == "vertJc":
            groupChar.vertical_justification = docx_to_math_vertical_justification_type(xml_reader.read_val())
        elif name == "ctrlPr":
            reader.read_ctrl_pr(rPr)
        else:
            xml_reader.ignore_element()


def read_int_255(reader: NrxXmlReader) -> int:
    val = reader.read_int_val()
    return 1 if val < 1 else 255 if val > 255 else val


def read_matrix_column(reader: INrxMathReader, columns: MathMatrixColumnPrCollection) -> None:
    xml_reader = reader.xml_reader
    while xml_reader.read_child("mc"):
        name = xml_reader.local_name
        if name == "mcPr":
            read_matrix_column_pr(reader, columns)
        else:
            xml_reader.ignore_element()


def read_matrix_column_pr(reader: INrxMathReader, columns: MathMatrixColumnPrCollection) -> None:
    n_columns = 1
    mc_pr = MathMatrixColumnPr()

    xml_reader = reader.xml_reader
    while xml_reader.read_child("mcPr"):
        name = xml_reader.local_name
        if name == "count":
            n_columns = read_int_255(xml_reader)
        elif name == "mcJc":
            mc_pr.horizontal_alignment = xml_to_horizontal_alignment(xml_reader.read_val())
        else:
            xml_reader.ignore_element()

    columns.add(mc_pr, n_columns)


def read_matrix_columns(reader: INrxMathReader, columns: MathMatrixColumnPrCollection) -> None:
    xml_reader = reader.xml_reader
    while xml_reader.read_child("mcs"):
        name = xml_reader.local_name
        if name == "mc":
            read_matrix_column(reader, columns)
        else:
            xml_reader.ignore_element()


def read_matrix_pr(reader: INrxMathReader, m: MathObjectMatrix, rPr: IMathRunPr) -> None:
    xml_reader = reader.xml_reader
    while xml_reader.read_child("mPr"):
        name = xml_reader.local_name
        if name == "baseJc":
            m.base_justification = read_base_justification(
                xml_reader, reader.document_reader.compliance_info)
        elif name == "cGp":
            m.column_gap = xml_reader.read_int_val()
        elif name == "cGpRule":
            m.column_spacing_rule = read_gap_spacing_rule(xml_reader)
        elif name == "cSp":
            m.minimum_column_width = xml_reader.read_int_val()
        elif name == "mcs":
            read_matrix_columns(reader, m.column_pr_collection)
        elif name == "plcHide":
            m.is_hide_placeholders = xml_reader.read_bool_val()
        elif name == "rSp":
            m.row_spacing = xml_reader.read_int_val()
        elif name == "rSpRule":
            m.row_spacing_rule = read_gap_spacing_rule(xml_reader)
        elif name == "ctrlPr":
            reader.read_ctrl_pr(rPr)
        else:
            xml_reader.ignore_element()


def read_n_ary_pr(reader: INrxMathReader, nary: MathObjectNAry, rPr: IMathRunPr) -> None:
    xml_reader = reader.xml_reader
    while xml_reader.read_child("naryPr"):
        name = xml_reader.local_name
        if name == "chr":
            nary.character = read_char(reader)
        elif name == "grow":
            nary.grow_to_match_operand = xml_reader.read_bool_val()
        elif name == "limLoc":
            nary.limit_location = docx_to_math_limit_location(xml_reader.read_val())
        elif name == "subHide":
            nary.is_hide_subscript = xml_reader.read_bool_val()
        elif name == "supHide":
            nary.is_hide_superscript = xml_reader.read_bool_val()
        elif name == "ctrlPr":
            reader.read_ctrl_pr(rPr)
        else:
            xml_reader.ignore_element()


def read_position_val(xmlReader: NrxXmlReader) -> MathPosition:
    return docx_to_math_position_type(xmlReader.read_val())


def try_decoding_through_ascii(charValue: str, isAccent: bool, docReader: NrxDocumentReaderBase) -> str:
    code_page_order: list[int] = [1252, 1250, 1251, 1253, 1254, 1255, 1256, 1257, 1258, 874]

    # UTF-8 supports every character the framework can handle, so it is tried first,
    # then the detected encoding of the document.
    move_to_first(code_page_order, Encoding.UTF8.code_page)
    if docReader.detected_encoding is not None:
        move_to_first(code_page_order, docReader.detected_encoding.code_page)

    for code_page in code_page_order:
        result = decode_through_ascii(charValue, code_page)
        if result:
            # For an accent the result is checked further, so the encoding is overwritten.
            if docReader.detected_encoding is None or (isAccent and is_valid_accent(result)):
                docReader.detected_encoding = Encoding.get_encoding(code_page)
            return result

    return charValue
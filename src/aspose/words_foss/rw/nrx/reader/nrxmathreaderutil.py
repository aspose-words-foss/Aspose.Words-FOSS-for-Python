from __future__ import annotations
from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_2 import read_o_math, read_o_math_para
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import decode_through_ascii
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import is_valid_accent
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import move_to_first
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_accent_pr
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_arg_pr
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_array_pr
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_bar_pr
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_base_justification
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_char
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_delimiter_pr
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_gap_spacing_rule
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_group_chr_pr
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_int_255
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_matrix_column
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_matrix_column_pr
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_matrix_columns
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_matrix_pr
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_n_ary_pr
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_position_val
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import try_decoding_through_ascii
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_2 import read_argument
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_2 import read_default_argument
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_2 import read_default_pr
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_2 import read_fraction
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_2 import read_fraction_pr
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_2 import read_function
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_2 import read_lim_upp_low
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_2 import read_math_object_default
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_2 import read_math_object_pr
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_2 import read_matrix
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_2 import read_matrix_row
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_2 import read_n_ary
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_2 import read_radical
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_2 import read_sub_sup_objects
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_2 import try_detect_encoding
    from aspose.words_foss.model.nrx import docxenum
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.text.imathrunpr import IMathRunPr
    from aspose.words_foss.rw.nrx.reader.inrxmathreader import INrxMathReader
    from aspose.words_foss.model.math.mathlinebreak import MathLineBreak
    from aspose.words_foss.model.math.mathobjectborderbox import MathObjectBorderBox
    from aspose.words_foss.model.math.mathobjectbox import MathObjectBox
    from aspose.words_foss.model.math.mathobjectomathpara import MathObjectOMathPara
    from aspose.words_foss.model.math.mathobjectphantom import MathObjectPhantom
    from aspose.words_foss.model.math.mathobjectradical import MathObjectRadical
    from aspose.words_foss.model.math.mathobjectsubsuperscript import MathObjectSubSuperscript
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
else:
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    MathLineBreak = _lazy_import(globals(), 'MathLineBreak', 'aspose.words_foss.model.math.mathlinebreak', 'MathLineBreak')


def read_border_box_pr(reader: INrxMathReader, bbox: MathObjectBorderBox, rPr: IMathRunPr) -> None:
    xml_reader = reader.xml_reader
    while xml_reader.read_child("borderBoxPr"):
        local = xml_reader.local_name
        if local == "hideBot":
            bbox.hide_bottom_edge = xml_reader.read_bool_val()
        elif local == "hideLeft":
            bbox.hide_left_edge = xml_reader.read_bool_val()
        elif local == "hideRight":
            bbox.hide_right_edge = xml_reader.read_bool_val()
        elif local == "hideTop":
            bbox.hide_top_edge = xml_reader.read_bool_val()
        elif local == "strikeBLTR":
            bbox.strike_bltr = xml_reader.read_bool_val()
        elif local == "strikeH":
            bbox.strike_h = xml_reader.read_bool_val()
        elif local == "strikeTLBR":
            bbox.strike_tlbr = xml_reader.read_bool_val()
        elif local == "strikeV":
            bbox.strike_v = xml_reader.read_bool_val()
        elif local == "ctrlPr":
            reader.read_ctrl_pr(rPr)
        else:
            xml_reader.ignore_element()


def read_box_pr(reader: INrxMathReader, box: MathObjectBox, rPr: IMathRunPr) -> None:
    xml_reader = reader.xml_reader
    while xml_reader.read_child("boxPr"):
        local = xml_reader.local_name
        if local == "aln":
            box.is_alignment_point = xml_reader.read_bool_val()
        elif local == "brk":
            box.line_break = read_math_line_break(xml_reader)
        elif local == "diff":
            box.is_differential = xml_reader.read_bool_val()
        elif local == "noBreak":
            box.is_unbreakable = xml_reader.read_bool_val()
        elif local == "opEmu":
            box.is_operator_emulation = xml_reader.read_bool_val()
        elif local == "ctrlPr":
            reader.read_ctrl_pr(rPr)
        else:
            xml_reader.ignore_element()


def read_math_line_break(reader: NrxXmlReader) -> MathLineBreak:
    result = MathLineBreak()

    val = reader.read_attribute("alnAt", None)
    result.alignment = formatterpal.xml_to_int(val) if stringutil.has_chars(val) else 0

    return result


def read_o_math_para_pr(xmlReader: NrxXmlReader, oMathPara: MathObjectOMathPara) -> None:
    while xmlReader.read_child("oMathParaPr"):
        local = xmlReader.local_name
        if local == "jc":
            oMathPara.justification = docxenum.docx_to_math_justification(xmlReader.read_val())
        else:
            xmlReader.ignore_element()


def read_phantom_pr(reader: INrxMathReader, phantom: MathObjectPhantom, rPr: IMathRunPr) -> None:
    xml_reader = reader.xml_reader
    while xml_reader.read_child("phantPr"):
        local = xml_reader.local_name
        if local == "show":
            phantom.is_shown = xml_reader.read_bool_val()
        elif local == "transp":
            phantom.is_transparent = xml_reader.read_bool_val()
        elif local == "zeroAsc":
            phantom.is_zero_ascent = xml_reader.read_bool_val()
        elif local == "zeroDesc":
            phantom.is_zero_descent = xml_reader.read_bool_val()
        elif local == "zeroWid":
            phantom.is_zero_width = xml_reader.read_bool_val()
        elif local == "ctrlPr":
            reader.read_ctrl_pr(rPr)
        else:
            xml_reader.ignore_element()


def read_radical_pr(reader: INrxMathReader, rad: MathObjectRadical, rPr: IMathRunPr) -> None:
    xml_reader = reader.xml_reader
    while xml_reader.read_child("radPr"):
        local = xml_reader.local_name
        if local == "degHide":
            rad.is_hide_degree = xml_reader.read_bool_val()
        elif local == "ctrlPr":
            reader.read_ctrl_pr(rPr)
        else:
            xml_reader.ignore_element()


def read_sub_sup_pr(reader: INrxMathReader, subSuperscript: MathObjectSubSuperscript, rPr: IMathRunPr) -> None:
    xml_reader = reader.xml_reader
    while xml_reader.read_child("sSubSupPr"):
        local = xml_reader.local_name
        if local == "alnScr":
            subSuperscript.is_align_scripts = xml_reader.read_bool_val()
        elif local == "ctrlPr":
            reader.read_ctrl_pr(rPr)
        else:
            xml_reader.ignore_element()
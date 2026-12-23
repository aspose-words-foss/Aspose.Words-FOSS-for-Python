from __future__ import annotations
from typing import overload

from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.model.text.imathrunpr import IMathRunPr
    from aspose.words_foss.rw.nrx.reader.inrxmathreader import INrxMathReader
    from aspose.words_foss.model.math.mathobject import MathObject
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
    from aspose.words_foss.model.math.mathobjectaccent import MathObjectAccent
    from aspose.words_foss.model.math.mathobjectarray import MathObjectArray
    from aspose.words_foss.model.math.mathobjectargumentbase import MathObjectArgumentBase
    from aspose.words_foss.model.math.mathobjectbar import MathObjectBar
    from aspose.words_foss.model.math.mathobjectborderbox import MathObjectBorderBox
    from aspose.words_foss.model.math.mathobjectbox import MathObjectBox
    from aspose.words_foss.model.math.mathobjectdelimiter import MathObjectDelimiter
    from aspose.words_foss.model.math.mathobjectfraction import MathObjectFraction
    from aspose.words_foss.model.math.mathobjectfunction import MathObjectFunction
    from aspose.words_foss.model.math.mathobjectgroupcharacter import MathObjectGroupCharacter
    from aspose.words_foss.model.math.mathobjectlowerlimit import MathObjectLowerLimit
    from aspose.words_foss.model.math.mathobjectmatrix import MathObjectMatrix
    from aspose.words_foss.model.math.mathobjectmatrixrow import MathObjectMatrixRow
    from aspose.words_foss.model.math.mathobjectnary import MathObjectNAry
    from aspose.words_foss.model.math.mathobjectomath import MathObjectOMath
    from aspose.words_foss.model.math.mathobjectomathpara import MathObjectOMathPara
    from aspose.words_foss.model.math.mathobjectphantom import MathObjectPhantom
    from aspose.words_foss.model.math.mathobjectpresubsuperscript import MathObjectPreSubSuperscript
    from aspose.words_foss.model.math.mathobjectradical import MathObjectRadical
    from aspose.words_foss.model.math.mathobjectsubscript import MathObjectSubscript
    from aspose.words_foss.model.math.mathobjectsubsuperscript import MathObjectSubSuperscript
    from aspose.words_foss.model.math.mathobjectsuperscript import MathObjectSuperscript
    from aspose.words_foss.model.math.mathobjectupperlimit import MathObjectUpperLimit
    from aspose.words_foss.model.math.mathmatrixcolumnpr import MathMatrixColumnPr
    from aspose.words_foss.model.math.mathmatrixcolumnprcollection import MathMatrixColumnPrCollection
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_accent_pr
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_arg_pr
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_array_pr
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_bar_pr
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_delimiter_pr
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_group_chr_pr
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_matrix_pr
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import read_n_ary_pr
    from aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1 import try_decoding_through_ascii
else:
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')
    MathObjectAccent = _lazy_import(globals(), 'MathObjectAccent', 'aspose.words_foss.model.math.mathobjectaccent', 'MathObjectAccent')
    MathObjectArray = _lazy_import(globals(), 'MathObjectArray', 'aspose.words_foss.model.math.mathobjectarray', 'MathObjectArray')
    MathObjectArgumentBase = _lazy_import(globals(), 'MathObjectArgumentBase', 'aspose.words_foss.model.math.mathobjectargumentbase', 'MathObjectArgumentBase')
    MathObjectBar = _lazy_import(globals(), 'MathObjectBar', 'aspose.words_foss.model.math.mathobjectbar', 'MathObjectBar')
    MathObjectBorderBox = _lazy_import(globals(), 'MathObjectBorderBox', 'aspose.words_foss.model.math.mathobjectborderbox', 'MathObjectBorderBox')
    MathObjectBox = _lazy_import(globals(), 'MathObjectBox', 'aspose.words_foss.model.math.mathobjectbox', 'MathObjectBox')
    MathObjectDelimiter = _lazy_import(globals(), 'MathObjectDelimiter', 'aspose.words_foss.model.math.mathobjectdelimiter', 'MathObjectDelimiter')
    MathObjectFraction = _lazy_import(globals(), 'MathObjectFraction', 'aspose.words_foss.model.math.mathobjectfraction', 'MathObjectFraction')
    MathObjectFunction = _lazy_import(globals(), 'MathObjectFunction', 'aspose.words_foss.model.math.mathobjectfunction', 'MathObjectFunction')
    MathObjectGroupCharacter = _lazy_import(globals(), 'MathObjectGroupCharacter', 'aspose.words_foss.model.math.mathobjectgroupcharacter', 'MathObjectGroupCharacter')
    MathObjectLowerLimit = _lazy_import(globals(), 'MathObjectLowerLimit', 'aspose.words_foss.model.math.mathobjectlowerlimit', 'MathObjectLowerLimit')
    MathObjectMatrix = _lazy_import(globals(), 'MathObjectMatrix', 'aspose.words_foss.model.math.mathobjectmatrix', 'MathObjectMatrix')
    MathObjectMatrixRow = _lazy_import(globals(), 'MathObjectMatrixRow', 'aspose.words_foss.model.math.mathobjectmatrixrow', 'MathObjectMatrixRow')
    MathObjectNAry = _lazy_import(globals(), 'MathObjectNAry', 'aspose.words_foss.model.math.mathobjectnary', 'MathObjectNAry')
    MathObjectOMath = _lazy_import(globals(), 'MathObjectOMath', 'aspose.words_foss.model.math.mathobjectomath', 'MathObjectOMath')
    MathObjectOMathPara = _lazy_import(globals(), 'MathObjectOMathPara', 'aspose.words_foss.model.math.mathobjectomathpara', 'MathObjectOMathPara')
    MathObjectPhantom = _lazy_import(globals(), 'MathObjectPhantom', 'aspose.words_foss.model.math.mathobjectphantom', 'MathObjectPhantom')
    MathObjectPreSubSuperscript = _lazy_import(globals(), 'MathObjectPreSubSuperscript', 'aspose.words_foss.model.math.mathobjectpresubsuperscript', 'MathObjectPreSubSuperscript')
    MathObjectRadical = _lazy_import(globals(), 'MathObjectRadical', 'aspose.words_foss.model.math.mathobjectradical', 'MathObjectRadical')
    MathObjectSubscript = _lazy_import(globals(), 'MathObjectSubscript', 'aspose.words_foss.model.math.mathobjectsubscript', 'MathObjectSubscript')
    MathObjectSubSuperscript = _lazy_import(globals(), 'MathObjectSubSuperscript', 'aspose.words_foss.model.math.mathobjectsubsuperscript', 'MathObjectSubSuperscript')
    MathObjectSuperscript = _lazy_import(globals(), 'MathObjectSuperscript', 'aspose.words_foss.model.math.mathobjectsuperscript', 'MathObjectSuperscript')
    MathObjectUpperLimit = _lazy_import(globals(), 'MathObjectUpperLimit', 'aspose.words_foss.model.math.mathobjectupperlimit', 'MathObjectUpperLimit')
    MathMatrixColumnPr = _lazy_import(globals(), 'MathMatrixColumnPr', 'aspose.words_foss.model.math.mathmatrixcolumnpr', 'MathMatrixColumnPr')
    read_accent_pr = _lazy_import(globals(), 'read_accent_pr', 'aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1', 'read_accent_pr')
    read_arg_pr = _lazy_import(globals(), 'read_arg_pr', 'aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1', 'read_arg_pr')
    read_array_pr = _lazy_import(globals(), 'read_array_pr', 'aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1', 'read_array_pr')
    read_bar_pr = _lazy_import(globals(), 'read_bar_pr', 'aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1', 'read_bar_pr')
    read_delimiter_pr = _lazy_import(globals(), 'read_delimiter_pr', 'aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1', 'read_delimiter_pr')
    read_group_chr_pr = _lazy_import(globals(), 'read_group_chr_pr', 'aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1', 'read_group_chr_pr')
    read_matrix_pr = _lazy_import(globals(), 'read_matrix_pr', 'aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1', 'read_matrix_pr')
    read_n_ary_pr = _lazy_import(globals(), 'read_n_ary_pr', 'aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1', 'read_n_ary_pr')
    try_decoding_through_ascii = _lazy_import(globals(), 'try_decoding_through_ascii', 'aspose.words_foss.rw.nrx.reader.nrxmathreaderutil_partial_part_1', 'try_decoding_through_ascii')


@overload
def read_argument(reader: INrxMathReader, mathParent: MathObject, tagName: str, /) -> None: ...
@overload
def read_argument(reader: INrxMathReader, mathParent: MathObject, tagName: str, createParent: bool, /) -> None: ...
def read_argument(reader: INrxMathReader, mathParent: MathObject, tagName: str, createParent: bool = ..., /) -> None:
    if createParent is ...:
        createParent = True
    r_pr = reader.create_run_pr()
    if createParent:
        reader.add_and_push_math_container(mathParent, r_pr)

    xml_reader = reader.xml_reader
    while xml_reader.read_child(tagName):
        local = xml_reader.local_name
        if local == "acc":
            read_math_object_default(reader, MathObjectAccent(), "acc")
        elif local == "bar":
            read_math_object_default(reader, MathObjectBar(), "bar")
        elif local == "borderBox":
            read_math_object_default(reader, MathObjectBorderBox(), "borderBox")
        elif local == "box":
            read_math_object_default(reader, MathObjectBox(), "box")
        elif local == "d":
            read_math_object_default(reader, MathObjectDelimiter(), "d")
        elif local == "eqArr":
            read_math_object_default(reader, MathObjectArray(), "eqArr")
        elif local == "f":
            read_fraction(reader)
        elif local == "func":
            read_function(reader)
        elif local == "groupChr":
            read_math_object_default(reader, MathObjectGroupCharacter(), "groupChr")
        elif local == "limLow":
            read_lim_upp_low(reader, MathObjectLowerLimit(), "limLow")
        elif local == "limUpp":
            read_lim_upp_low(reader, MathObjectUpperLimit(), "limUpp")
        elif local == "m":
            read_matrix(reader)
        elif local == "nary":
            read_n_ary(reader)
        elif local in ("oMath", "oMathPara"):
            # resiliency: Word fails on these inside a math object argument
            read_argument(reader, mathParent, tagName, False)
        elif local == "phant":
            read_math_object_default(reader, MathObjectPhantom(), "phant")
        elif local == "rad":
            read_radical(reader)
        elif local == "sPre":
            read_sub_sup_objects(reader, MathObjectPreSubSuperscript(), "sPre")
        elif local == "sSub":
            read_sub_sup_objects(reader, MathObjectSubscript(), "sSub")
        elif local == "sSubSup":
            read_sub_sup_objects(reader, MathObjectSubSuperscript(), "sSubSup")
        elif local == "sSup":
            read_sub_sup_objects(reader, MathObjectSuperscript(), "sSup")
        elif local == "argPr":
            read_arg_pr(reader, mathParent)
        elif local == "ctrlPr":
            reader.read_ctrl_pr(r_pr)
        else:
            # inline level elements can appear inside math, so we delegate reading for all unknown tags.
            reader.read_inline_children()

            # WORDSNET-13720 Try decoding text of recently read run.
            run = reader.document_reader.cur_container.last_child
            if isinstance(run, Run):
                try_detect_encoding(run.text, reader.document_reader)

    if createParent:
        reader.pop_math_container()


def read_default_argument(reader: INrxMathReader) -> None:
    read_argument(reader, MathObjectArgumentBase(MathObjectType.Argument), "e")


def read_default_pr(reader: INrxMathReader, rPr: IMathRunPr, prTag: str) -> None:
    xml_reader = reader.xml_reader
    while xml_reader.read_child(prTag):
        if xml_reader.local_name == "ctrlPr":
            reader.read_ctrl_pr(rPr)
        else:
            xml_reader.ignore_element()


def read_fraction(reader: INrxMathReader) -> None:
    fraction = MathObjectFraction()

    r_pr = reader.create_run_pr()
    reader.add_and_push_math_container(fraction, r_pr)

    xml_reader = reader.xml_reader
    while xml_reader.read_child("f"):
        local = xml_reader.local_name
        if local == "fPr":
            read_fraction_pr(reader, fraction, r_pr)
        elif local == "den":
            read_argument(reader, MathObjectArgumentBase(MathObjectType.Denominator), "den")
        elif local == "num":
            read_argument(reader, MathObjectArgumentBase(MathObjectType.Numerator), "num")
        else:
            xml_reader.ignore_element()

    reader.pop_math_container()


def read_fraction_pr(reader: INrxMathReader, f: MathObjectFraction, rPr: IMathRunPr) -> None:
    xml_reader = reader.xml_reader
    while xml_reader.read_child("fPr"):
        local = xml_reader.local_name
        if local == "type":
            f.fraction_type = docxenum.docx_to_math_fraction_type(xml_reader.read_val())
        elif local == "ctrlPr":
            reader.read_ctrl_pr(rPr)
        else:
            xml_reader.ignore_element()


def read_function(reader: INrxMathReader) -> None:
    function = MathObjectFunction()
    r_pr = reader.create_run_pr()
    reader.add_and_push_math_container(function, r_pr)

    xml_reader = reader.xml_reader
    while xml_reader.read_child("func"):
        local = xml_reader.local_name
        if local == "funcPr":
            read_default_pr(reader, r_pr, "funcPr")
        elif local == "fName":
            read_argument(reader, MathObjectArgumentBase(MathObjectType.FunctionName), "fName")
        elif local == "e":
            read_default_argument(reader)
        else:
            xml_reader.ignore_element()

    reader.pop_math_container()


def read_lim_upp_low(reader: INrxMathReader, obj: MathObject, objTag: str) -> None:
    r_pr = reader.create_run_pr()
    reader.add_and_push_math_container(obj, r_pr)

    xml_reader = reader.xml_reader
    while xml_reader.read_child(objTag):
        local = xml_reader.local_name
        if local == "lim":
            read_argument(reader, MathObjectArgumentBase(MathObjectType.Limit), "lim")
        elif local == "e":
            read_default_argument(reader)
        elif local == "limUppPr":
            read_default_pr(reader, r_pr, "limUppPr")
        elif local == "limLowPr":
            read_default_pr(reader, r_pr, "limLowPr")
        else:
            xml_reader.ignore_element()

    reader.pop_math_container()


def read_math_object_default(reader: INrxMathReader, obj: MathObject, tagName: str) -> None:
    r_pr = reader.create_run_pr()
    reader.add_and_push_math_container(obj, r_pr)

    xml_reader = reader.xml_reader
    while xml_reader.read_child(tagName):
        if xml_reader.local_name == "e":
            read_default_argument(reader)
        else:
            read_math_object_pr(reader, obj, r_pr)

    reader.pop_math_container()


def read_math_object_pr(reader: INrxMathReader, obj: MathObject, rPr: IMathRunPr) -> None:
    from aspose.words_foss.rw.nrx.reader import nrxmathreaderutil

    xml_reader = reader.xml_reader
    local = xml_reader.local_name
    object_type = obj.math_object_type
    if object_type == MathObjectType.Accent and local == "accPr":
        read_accent_pr(reader, obj, rPr)
    elif object_type == MathObjectType.Bar and local == "barPr":
        read_bar_pr(reader, obj, rPr)
    elif object_type == MathObjectType.BorderBox and local == "borderBoxPr":
        nrxmathreaderutil.read_border_box_pr(reader, obj, rPr)
    elif object_type == MathObjectType.Box and local == "boxPr":
        nrxmathreaderutil.read_box_pr(reader, obj, rPr)
    elif object_type == MathObjectType.Delimiter and local == "dPr":
        read_delimiter_pr(reader, obj, rPr)
    elif object_type == MathObjectType.Array and local == "eqArrPr":
        read_array_pr(reader, obj, rPr)
    elif object_type == MathObjectType.GroupCharacter and local == "groupChrPr":
        read_group_chr_pr(reader, obj, rPr)
    elif object_type == MathObjectType.Phantom and local == "phantPr":
        nrxmathreaderutil.read_phantom_pr(reader, obj, rPr)
    else:
        # objPr tag does not correspond to obj type, so skip this objPr tag for resiliency
        xml_reader.ignore_element()


def read_matrix(reader: INrxMathReader) -> None:
    m = MathObjectMatrix()
    r_pr = reader.create_run_pr()
    reader.add_and_push_math_container(m, r_pr)

    xml_reader = reader.xml_reader
    while xml_reader.read_child("m"):
        local = xml_reader.local_name
        if local == "mr":
            read_matrix_row(reader, m.column_pr_collection)
        elif local == "mPr":
            read_matrix_pr(reader, m, r_pr)
        else:
            xml_reader.ignore_element()

    reader.pop_math_container()


def read_matrix_row(reader: INrxMathReader, columns: MathMatrixColumnPrCollection) -> None:
    reader.add_and_push_math_container(MathObjectMatrixRow())
    xml_reader = reader.xml_reader
    actual_column_count = 0
    while xml_reader.read_child("mr"):
        actual_column_count += 1
        if xml_reader.local_name == "e":
            read_default_argument(reader)
        else:
            xml_reader.ignore_element()
    # WORDSNET-17185 Correct number of columns in case it is specified incorrectly in matrix properties
    # (or is not specified at all).
    if actual_column_count > columns.count:
        columns.add(MathMatrixColumnPr(), actual_column_count - columns.count)

    reader.pop_math_container()


def read_n_ary(reader: INrxMathReader) -> None:
    nary = MathObjectNAry()
    r_pr = reader.create_run_pr()
    reader.add_and_push_math_container(nary, r_pr)

    xml_reader = reader.xml_reader
    while xml_reader.read_child("nary"):
        local = xml_reader.local_name
        if local == "e":
            read_default_argument(reader)
        elif local == "naryPr":
            read_n_ary_pr(reader, nary, r_pr)
        elif local == "sub":
            read_argument(reader, MathObjectArgumentBase(MathObjectType.SubscriptPart), "sub")
        elif local == "sup":
            read_argument(reader, MathObjectArgumentBase(MathObjectType.SuperscriptPart), "sup")
        else:
            xml_reader.ignore_element()

    reader.pop_math_container()


def read_o_math(reader: INrxMathReader) -> None:
    read_argument(reader, MathObjectOMath(), "oMath")


def read_o_math_para(reader: INrxMathReader) -> None:
    from aspose.words_foss.rw.nrx.reader import nrxmathreaderutil

    math_parent = MathObjectOMathPara()
    reader.add_and_push_math_container(math_parent)

    # Read elements.
    xml_reader = reader.xml_reader
    xml_reader.move_to_element()
    while xml_reader.read_child("oMathPara"):
        local = xml_reader.local_name
        if local == "oMath":
            read_o_math(reader)
        elif local == "oMathParaPr":
            nrxmathreaderutil.read_o_math_para_pr(xml_reader, math_parent)
        else:
            xml_reader.ignore_element()

    reader.pop_math_container()


def read_radical(reader: INrxMathReader) -> None:
    from aspose.words_foss.rw.nrx.reader import nrxmathreaderutil

    rad = MathObjectRadical()
    r_pr = reader.create_run_pr()
    reader.add_and_push_math_container(rad, r_pr)

    xml_reader = reader.xml_reader
    while xml_reader.read_child("rad"):
        local = xml_reader.local_name
        if local == "e":
            read_default_argument(reader)
        elif local == "deg":
            read_argument(reader, MathObjectArgumentBase(MathObjectType.Degree), "deg")
        elif local == "radPr":
            nrxmathreaderutil.read_radical_pr(reader, rad, r_pr)
        else:
            xml_reader.ignore_element()

    reader.pop_math_container()


def read_sub_sup_objects(reader: INrxMathReader, obj: MathObject, objTag: str) -> None:
    from aspose.words_foss.rw.nrx.reader import nrxmathreaderutil

    r_pr = reader.create_run_pr()
    reader.add_and_push_math_container(obj, r_pr)

    xml_reader = reader.xml_reader
    while xml_reader.read_child(objTag):
        local = xml_reader.local_name
        if local == "e":
            read_default_argument(reader)
        elif local == "sup":
            # subscripts shouldn't have "sup" objTag inside
            if obj.math_object_type == MathObjectType.Subscript:
                xml_reader.ignore_element()
            else:
                read_argument(reader, MathObjectArgumentBase(MathObjectType.SuperscriptPart), "sup")
        elif local == "sub":
            # superscripts shouldn't have "sub" objTag inside
            if obj.math_object_type == MathObjectType.Superscript:
                xml_reader.ignore_element()
            else:
                read_argument(reader, MathObjectArgumentBase(MathObjectType.SubscriptPart), "sub")
        elif local == "sPrePr":
            read_default_pr(reader, r_pr, "sPrePr")
        elif local == "sSubPr":
            read_default_pr(reader, r_pr, "sSubPr")
        elif local == "sSubSupPr":
            # SubSuperscript is the only obj that has non-default pr.
            if obj.math_object_type == MathObjectType.SubSuperscript:
                nrxmathreaderutil.read_sub_sup_pr(reader, obj, r_pr)
            else:
                xml_reader.ignore_element()
        elif local == "sSupPr":
            read_default_pr(reader, r_pr, "sSupPr")
        else:
            xml_reader.ignore_element()

    reader.pop_math_container()


def try_detect_encoding(val: str, docReader: NrxDocumentReaderBase) -> None:
    # WORDSNET-14155 Currently process only the first two characters from the string.
    # It is not good fix, see comment for OfficeMathToShapeConverter.EquationXmlToOfficeMath method.
    # C# Length counts UTF-16 code units, so a character outside the BMP counts twice.
    units = sum(2 if ord(c) > 0xFFFF else 1 for c in val)
    if units < 2:
        return

    try_decoding_through_ascii(val, False, docReader)
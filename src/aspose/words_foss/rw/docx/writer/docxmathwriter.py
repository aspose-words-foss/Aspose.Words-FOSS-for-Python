from __future__ import annotations
from aspose.words_foss.model.styles import styleconvertutil
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import mathattr
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.text.imathrunpr import IMathRunPr
    from aspose.words_foss.rw.docx.writer.imathwritercontext import IMathWriterContext
    from aspose.words_foss.model.math.mathobject import MathObject
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
    from aspose.words_foss.model.math.mathobjectargumentbase import MathObjectArgumentBase
    from aspose.words_foss.model.math.mathlinebreak import MathLineBreak
    from aspose.words_foss.model.math.mathmatrixcolumnpr import MathMatrixColumnPr
    from aspose.words_foss.model.math.mathmatrixcolumnprcollection import MathMatrixColumnPrCollection
    from aspose.words_foss.model.math.mathverticaljustification import MathVerticalJustification
    from aspose.words_foss.model.math.mathposition import MathPosition
    from aspose.words_foss.model.math.mathbasejustification import MathBaseJustification
    from aspose.words_foss.model.math.mathdelimitershape import MathDelimiterShape
    from aspose.words_foss.model.math.mathfractiontype import MathFractionType
    from aspose.words_foss.model.math.mathlimitlocation import MathLimitLocation
    from aspose.words_foss.model.math.officemathjustification import OfficeMathJustification
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from dotnet.exceptions import InvalidOperationException
else:
    mathattr = _lazy_import(globals(), 'mathattr', 'aspose.words_foss.model.formatting', 'mathattr')
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    MathObject = _lazy_import(globals(), 'MathObject', 'aspose.words_foss.model.math.mathobject', 'MathObject')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')
    MathObjectArgumentBase = _lazy_import(globals(), 'MathObjectArgumentBase', 'aspose.words_foss.model.math.mathobjectargumentbase', 'MathObjectArgumentBase')
    MathVerticalJustification = _lazy_import(globals(), 'MathVerticalJustification', 'aspose.words_foss.model.math.mathverticaljustification', 'MathVerticalJustification')
    MathPosition = _lazy_import(globals(), 'MathPosition', 'aspose.words_foss.model.math.mathposition', 'MathPosition')
    MathBaseJustification = _lazy_import(globals(), 'MathBaseJustification', 'aspose.words_foss.model.math.mathbasejustification', 'MathBaseJustification')
    MathDelimiterShape = _lazy_import(globals(), 'MathDelimiterShape', 'aspose.words_foss.model.math.mathdelimitershape', 'MathDelimiterShape')
    MathFractionType = _lazy_import(globals(), 'MathFractionType', 'aspose.words_foss.model.math.mathfractiontype', 'MathFractionType')
    MathLimitLocation = _lazy_import(globals(), 'MathLimitLocation', 'aspose.words_foss.model.math.mathlimitlocation', 'MathLimitLocation')
    OfficeMathJustification = _lazy_import(globals(), 'OfficeMathJustification', 'aspose.words_foss.model.math.officemathjustification', 'OfficeMathJustification')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')

__max_count_allowed_by_word: int = 64


def is_non_empty_matrix(m: MathObject) -> bool:
    if m.math_object_type == MathObjectType.Matrix:
        return m.column_pr_collection.count != 0

    return False


def need_to_write_ctrl_pr(rPr: IMathRunPr) -> bool:
    return rPr.count != 0


def process_attr(key: int, value: object, writer: IMathWriterContext) -> None:
    builder = writer.builder
    if key == mathattr.Justification:
        builder.write_val("m:jc", docxenum.math_justification_to_docx(OfficeMathJustification(value)))
    elif key in (mathattr.GroupChar, mathattr.AccentCharacter, mathattr.NaryChar):
        write_char(builder, "m:chr", value)
    elif key in (mathattr.Position, mathattr.GroupCharPosition):
        builder.write_val("m:pos", docxenum.math_position_type_to_docx(MathPosition(value)))
    elif key == mathattr.HideBottom:
        builder.write_val("m:hideBot", value)
    elif key == mathattr.HideLeft:
        builder.write_val("m:hideLeft", value)
    elif key == mathattr.HideRight:
        builder.write_val("m:hideRight", value)
    elif key == mathattr.HideTop:
        builder.write_val("m:hideTop", value)
    elif key == mathattr.StrikeBLTR:
        builder.write_val("m:strikeBLTR", value)
    elif key == mathattr.StrikeH:
        builder.write_val("m:strikeH", value)
    elif key == mathattr.StrikeTLBR:
        builder.write_val("m:strikeTLBR", value)
    elif key == mathattr.StrikeV:
        builder.write_val("m:strikeV", value)
    elif key == mathattr.IsAlignmentPoint:
        builder.write_val("m:aln", value)
    elif key == mathattr.LineBreak:
        write_line_break(value, builder)
    elif key == mathattr.IsDifferential:
        builder.write_val("m:diff", value)
    elif key == mathattr.NoBreaks:
        builder.write_val("m:noBreak", value)
    elif key == mathattr.IsOpEmu:
        builder.write_val("m:opEmu", value)
    elif key == mathattr.BeginChar:
        write_char(builder, "m:begChr", value)
    elif key == mathattr.EndChar:
        write_char(builder, "m:endChr", value)
    elif key == mathattr.SeparatorChar:
        write_char(builder, "m:sepChr", value)
    elif key == mathattr.GrowOperand:
        builder.write_val("m:grow", value)
    elif key == mathattr.DelimiterShape:
        builder.write_val("m:shp", docxenum.math_delimiter_shape_to_docx(MathDelimiterShape(value)))
    elif key == mathattr.RowSpacingRule:
        builder.write_val("m:rSpRule", value)
    elif key == mathattr.RowSpacing:
        builder.write_val("m:rSp", value)
    elif key == mathattr.BaseJustification:
        ooxml_compliance = (not writer.is_docx) or (writer.compliance != OoxmlComplianceCore.Ecma376)
        builder.write_val(
            "m:baseJc",
            docxenum.math_base_justification_to_docx(MathBaseJustification(value), ooxml_compliance),
        )
    elif key == mathattr.MaxDist:
        builder.write_val("m:maxDist", value)
    elif key == mathattr.ObjDist:
        builder.write_val("m:objDist", value)
    elif key == mathattr.VerticalJustification:
        vj = MathVerticalJustification(value)
        if vj != MathVerticalJustification.Bottom:
            builder.write_val("m:vertJc", docxenum.math_vertical_justification_type_to_docx(vj))
        else:
            builder.write_empty_element("m:vertJc")
    elif key == mathattr.IsShown:
        builder.write_val("m:show", value)
    elif key == mathattr.IsTransparent:
        builder.write_val("m:transp", value)
    elif key == mathattr.IsZeroAscent:
        builder.write_val("m:zeroAsc", value)
    elif key == mathattr.IsZeroDescent:
        builder.write_val("m:zeroDesc", value)
    elif key == mathattr.IsZeroWidth:
        builder.write_val("m:zeroWid", value)
    elif key == mathattr.FractionType:
        builder.write_val("m:type", docxenum.math_fraction_type_to_docx(MathFractionType(value)))
    elif key == mathattr.ColumnGapRule:
        builder.write_val("m:cGpRule", value)
    elif key == mathattr.ColumnGap:
        builder.write_val("m:cGp", value)
    elif key == mathattr.IsHidePlaceholders:
        builder.write_val("m:plcHide", value)
    elif key == mathattr.MinColumnWidth:
        builder.write_val("m:cSp", value)
    elif key == mathattr.LimitLocation:
        builder.write_val("m:limLoc", docxenum.math_limit_location_to_docx(MathLimitLocation(value)))
    elif key == mathattr.IsHideSubscript:
        builder.write_val("m:subHide", value)
    elif key == mathattr.IsHideSuperscript:
        builder.write_val("m:supHide", value)
    elif key == mathattr.DegreeHide:
        builder.write_val("m:degHide", value)
    elif key == mathattr.IsAlignScripts:
        builder.write_val("m:alnScr", value)
    else:
        pass


def write_char(builder: NrxXmlBuilder, elementName: str, elementValue: str) -> None:
    value = elementValue if elementValue != MathObject.EmptyCharacter else ""
    builder.start_element(elementName)
    builder.write_attribute_string("m:val", value)
    builder.end_element(elementName)


def write_column_pr(columnPr: MathMatrixColumnPr, count: int, builder: NrxXmlBuilder) -> None:
    builder.start_element("m:mc")
    builder.start_element("m:mcPr")

    builder.write_val("m:count", count)

    builder.write_val("m:mcJc", styleconvertutil.horizontal_alignment_to_xml(columnPr.horizontal_alignment))

    builder.end_element()
    builder.end_element()


def write_control_pr(rPr: IMathRunPr, writer: IMathWriterContext) -> None:
    if not need_to_write_ctrl_pr(rPr):
        return

    builder = writer.builder
    builder.start_element("m:ctrlPr")

    if rPr.is_dml:
        from aspose.words_foss.rw.dml.writer import dmltextshapewriter

        dmltextshapewriter.write_dml_run_properties("a:rPr", rPr, writer)
    else:
        run_pr = rPr
        if run_pr.has_insert_revision or run_pr.has_delete_revision:
            if run_pr.has_insert_revision:
                builder.write_revision_start(run_pr.insert_revision, writer.get_next_annotation_id())
                writer.write_run_pr(run_pr)
                builder.write_revision_end()

            if run_pr.has_delete_revision:
                builder.write_revision_start(run_pr.delete_revision, writer.get_next_annotation_id())
                writer.write_run_pr(run_pr)
                builder.write_revision_end()
        else:
            writer.write_run_pr(run_pr)

    builder.end_element("m:ctrlPr")


def write_end(builder: NrxXmlBuilder) -> None:
    builder.end_element()
    builder.end_math()


def write_line_break(lineBreak: MathLineBreak, builder: NrxXmlBuilder) -> None:
    if lineBreak.is_default_alignment:
        builder.write_empty_element("m:brk")
    else:
        builder.write_element_with_attributes("m:brk", "m:alnAt", str(lineBreak.alignment))


def write_math_attrs(attrs: AttrCollection, writer: IMathWriterContext) -> None:
    i_attr = 0
    while i_attr < attrs.count:
        process_attr(attrs.get_key(i_attr), attrs.get_by_index(i_attr), writer)
        i_attr += 1


def write_math_object_with_arg_pr(
    mathObject: MathObject,
    runPr: IMathRunPr,
    writer: IMathWriterContext,
    tagName: str,
) -> None:
    builder = writer.builder
    builder.start_element(tagName)

    write_control_pr(runPr, writer)

    arg_size = mathObject.argument_size
    if arg_size != MathObjectArgumentBase.DefaultArgumentSize:
        builder.start_element("m:argPr")
        builder.write_val("m:argSz", arg_size)
        builder.end_element()


def write_math_object_with_obj_pr(
    mathObject: MathObject,
    runPr: IMathRunPr,
    writer: IMathWriterContext,
    tagName: str,
) -> None:
    builder = writer.builder
    builder.start_element(tagName)

    if (mathObject.count > 0) or need_to_write_ctrl_pr(runPr) or is_non_empty_matrix(mathObject):
        builder.start_element(tagName + "Pr")
        write_math_attrs(mathObject, writer)

        if is_non_empty_matrix(mathObject):
            write_mcs(mathObject.column_pr_collection, builder)

        write_control_pr(runPr, writer)

        builder.end_element()


def write_mcs(columns: MathMatrixColumnPrCollection, builder: NrxXmlBuilder) -> None:
    builder.start_element("m:mcs")

    counter = 1
    i = 0
    while i < columns.count:
        cur = columns[i]
        nxt = columns[i + 1] if (i + 1 < columns.count) else None
        if (nxt is None) or (cur.horizontal_alignment != nxt.horizontal_alignment) or (
            counter > __max_count_allowed_by_word
        ):
            write_column_pr(cur, counter, builder)
            counter = 1
        elif cur.horizontal_alignment == nxt.horizontal_alignment:
            counter += 1
        i += 1

    builder.end_element()


def write_o_math_para(mathObject: MathObject, writer: IMathWriterContext) -> None:
    builder = writer.builder
    builder.start_element("m:oMathPara")
    if mathObject.count > 0:
        builder.start_element("m:oMathParaPr")
        write_math_attrs(mathObject, writer)
        builder.end_element()


def write_start(mathObject: MathObject, runPr: IMathRunPr, writer: IMathWriterContext) -> None:
    builder = writer.builder
    builder.start_math()
    kind = mathObject.math_object_type
    if kind == MathObjectType.OMath:
        builder.start_element("m:oMath")
    elif kind == MathObjectType.OMathPara:
        write_o_math_para(mathObject, writer)
    elif kind == MathObjectType.Accent:
        write_math_object_with_obj_pr(mathObject, runPr, writer, "m:acc")
    elif kind == MathObjectType.Bar:
        write_math_object_with_obj_pr(mathObject, runPr, writer, "m:bar")
    elif kind == MathObjectType.BorderBox:
        write_math_object_with_obj_pr(mathObject, runPr, writer, "m:borderBox")
    elif kind == MathObjectType.Box:
        write_math_object_with_obj_pr(mathObject, runPr, writer, "m:box")
    elif kind == MathObjectType.Delimiter:
        write_math_object_with_obj_pr(mathObject, runPr, writer, "m:d")
    elif kind == MathObjectType.Array:
        write_math_object_with_obj_pr(mathObject, runPr, writer, "m:eqArr")
    elif kind == MathObjectType.GroupCharacter:
        write_math_object_with_obj_pr(mathObject, runPr, writer, "m:groupChr")
    elif kind == MathObjectType.Phantom:
        write_math_object_with_obj_pr(mathObject, runPr, writer, "m:phant")
    elif kind == MathObjectType.Degree:
        write_math_object_with_arg_pr(mathObject, runPr, writer, "m:deg")
    elif kind == MathObjectType.Argument:
        write_math_object_with_arg_pr(mathObject, runPr, writer, "m:e")
    elif kind == MathObjectType.Fraction:
        write_math_object_with_obj_pr(mathObject, runPr, writer, "m:f")
    elif kind == MathObjectType.Denominator:
        write_math_object_with_arg_pr(mathObject, runPr, writer, "m:den")
    elif kind == MathObjectType.Numerator:
        write_math_object_with_arg_pr(mathObject, runPr, writer, "m:num")
    elif kind == MathObjectType.Function:
        write_math_object_with_obj_pr(mathObject, runPr, writer, "m:func")
    elif kind == MathObjectType.FunctionName:
        write_math_object_with_arg_pr(mathObject, runPr, writer, "m:fName")
    elif kind == MathObjectType.Limit:
        write_math_object_with_arg_pr(mathObject, runPr, writer, "m:lim")
    elif kind == MathObjectType.LowerLimit:
        write_math_object_with_obj_pr(mathObject, runPr, writer, "m:limLow")
    elif kind == MathObjectType.UpperLimit:
        write_math_object_with_obj_pr(mathObject, runPr, writer, "m:limUpp")
    elif kind == MathObjectType.Matrix:
        write_math_object_with_obj_pr(mathObject, runPr, writer, "m:m")
    elif kind == MathObjectType.MatrixRow:
        builder.start_element("m:mr")
    elif kind == MathObjectType.NAry:
        write_math_object_with_obj_pr(mathObject, runPr, writer, "m:nary")
    elif kind == MathObjectType.Radical:
        write_math_object_with_obj_pr(mathObject, runPr, writer, "m:rad")
    elif kind == MathObjectType.SubscriptPart:
        write_math_object_with_arg_pr(mathObject, runPr, writer, "m:sub")
    elif kind == MathObjectType.SuperscriptPart:
        write_math_object_with_arg_pr(mathObject, runPr, writer, "m:sup")
    elif kind == MathObjectType.PreSubSuperscript:
        write_math_object_with_obj_pr(mathObject, runPr, writer, "m:sPre")
    elif kind == MathObjectType.Subscript:
        write_math_object_with_obj_pr(mathObject, runPr, writer, "m:sSub")
    elif kind == MathObjectType.SubSuperscript:
        write_math_object_with_obj_pr(mathObject, runPr, writer, "m:sSubSup")
    elif kind == MathObjectType.Superscript:
        write_math_object_with_obj_pr(mathObject, runPr, writer, "m:sSup")
    else:
        raise InvalidOperationException("Please report exception.")
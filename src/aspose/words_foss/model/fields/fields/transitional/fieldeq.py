from __future__ import annotations

import re
from typing import overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.tables.table import Table
from aspose.words_foss.model.text.underline import Underline
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.nodeenumerator import NodeEnumerator
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition
    from aspose.words_foss.model.fields.fieldcharcounter import FieldCharCounter
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.fields.fieldcode.strings.richchar import RichChar
    from aspose.words_foss.model.fields.fieldcode.strings.richstring import RichString
    from aspose.words_foss.model.fields.fieldcode.strings.richstringbuilder import RichStringBuilder
    from aspose.words_foss.model.math.officemath import OfficeMath
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.math.mathbasejustification import MathBaseJustification
    from aspose.words_foss.model.math.mathlimitlocation import MathLimitLocation
    from aspose.words_foss.model.math.mathspacingrule import MathSpacingRule
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
    from aspose.words_foss.model.math.mathobjectmatrix import MathObjectMatrix
    from aspose.words_foss.model.math.mathobjectmatrixrow import MathObjectMatrixRow
    from aspose.words_foss.model.math.mathobjectdelimiter import MathObjectDelimiter
    from aspose.words_foss.model.math.mathobjectborderbox import MathObjectBorderBox
    from aspose.words_foss.model.math.mathobjectnary import MathObjectNAry
    from aspose.words_foss.model.math.mathobjectradical import MathObjectRadical
    from aspose.words_foss.model.math.mathobjectfraction import MathObjectFraction
    from aspose.words_foss.model.math.mathobjectphantom import MathObjectPhantom
    from aspose.words_foss.model.math.mathobjectomath import MathObjectOMath
    from aspose.words_foss.model.math.mathobjectomathpara import MathObjectOMathPara
    from aspose.words_foss.model.math.mathobjectargumentbase import MathObjectArgumentBase
    from aspose.words_foss.model.math.mathmatrixcolumnpr import MathMatrixColumnPr
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    NodeEnumerator = _lazy_import(globals(), 'NodeEnumerator', 'aspose.words_foss.model.nodes.navigation.nodeenumerator', 'NodeEnumerator')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    FieldCharCounter = _lazy_import(globals(), 'FieldCharCounter', 'aspose.words_foss.model.fields.fieldcharcounter', 'FieldCharCounter')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    RichString = _lazy_import(globals(), 'RichString', 'aspose.words_foss.model.fields.fieldcode.strings.richstring', 'RichString')
    RichStringBuilder = _lazy_import(globals(), 'RichStringBuilder', 'aspose.words_foss.model.fields.fieldcode.strings.richstringbuilder', 'RichStringBuilder')
    OfficeMath = _lazy_import(globals(), 'OfficeMath', 'aspose.words_foss.model.math.officemath', 'OfficeMath')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    MathBaseJustification = _lazy_import(globals(), 'MathBaseJustification', 'aspose.words_foss.model.math.mathbasejustification', 'MathBaseJustification')
    MathLimitLocation = _lazy_import(globals(), 'MathLimitLocation', 'aspose.words_foss.model.math.mathlimitlocation', 'MathLimitLocation')
    MathSpacingRule = _lazy_import(globals(), 'MathSpacingRule', 'aspose.words_foss.model.math.mathspacingrule', 'MathSpacingRule')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')
    MathObjectMatrix = _lazy_import(globals(), 'MathObjectMatrix', 'aspose.words_foss.model.math.mathobjectmatrix', 'MathObjectMatrix')
    MathObjectMatrixRow = _lazy_import(globals(), 'MathObjectMatrixRow', 'aspose.words_foss.model.math.mathobjectmatrixrow', 'MathObjectMatrixRow')
    MathObjectDelimiter = _lazy_import(globals(), 'MathObjectDelimiter', 'aspose.words_foss.model.math.mathobjectdelimiter', 'MathObjectDelimiter')
    MathObjectBorderBox = _lazy_import(globals(), 'MathObjectBorderBox', 'aspose.words_foss.model.math.mathobjectborderbox', 'MathObjectBorderBox')
    MathObjectNAry = _lazy_import(globals(), 'MathObjectNAry', 'aspose.words_foss.model.math.mathobjectnary', 'MathObjectNAry')
    MathObjectRadical = _lazy_import(globals(), 'MathObjectRadical', 'aspose.words_foss.model.math.mathobjectradical', 'MathObjectRadical')
    MathObjectFraction = _lazy_import(globals(), 'MathObjectFraction', 'aspose.words_foss.model.math.mathobjectfraction', 'MathObjectFraction')
    MathObjectPhantom = _lazy_import(globals(), 'MathObjectPhantom', 'aspose.words_foss.model.math.mathobjectphantom', 'MathObjectPhantom')
    MathObjectOMath = _lazy_import(globals(), 'MathObjectOMath', 'aspose.words_foss.model.math.mathobjectomath', 'MathObjectOMath')
    MathObjectOMathPara = _lazy_import(globals(), 'MathObjectOMathPara', 'aspose.words_foss.model.math.mathobjectomathpara', 'MathObjectOMathPara')
    MathObjectArgumentBase = _lazy_import(globals(), 'MathObjectArgumentBase', 'aspose.words_foss.model.math.mathobjectargumentbase', 'MathObjectArgumentBase')
    MathMatrixColumnPr = _lazy_import(globals(), 'MathMatrixColumnPr', 'aspose.words_foss.model.math.mathmatrixcolumnpr', 'MathMatrixColumnPr')


def _at(items, index):
    if not 0 <= index < len(items):
        raise ArgumentOutOfRangeException("index")
    return items[index]


def _char_at(text, index):
    if not 0 <= index < len(text):
        raise IndexOutOfRangeException()
    return text[index]


def _group(match, index):
    if match is None:
        return ""
    value = match.group(index)
    return "" if value is None else value


class FieldEQ(Field):
    __left_displacement: str = "\\ba"
    __right_displacement: str = "\\fo"
    __underline_space_up: str = "\\li"
    __token_regex: re.Pattern[str] = re.compile(r"(\\[^\d-]+)(-?\d+)?")

    @staticmethod
    def add_children(parent: CompositeNode, children: list[Node]) -> None:
        for child in children:
            parent.append_child(child)

    def add_script_elements(self, arg0: OfficeMath, arg1: OfficeMath, nodes: list[Node]) -> None:
        FieldEQ.add_children(arg0, nodes)
        run = FieldEQ.get_argument_run_pr(arg0)
        dummy_string = RichString.create_from_string(controlchar.Space, run)
        dummy_nodes = self.read_math_nodes(dummy_string)
        FieldEQ.add_children(arg1, dummy_nodes)

    @overload
    def add_text(self, c: RichChar, mathNodes: list[Node], /) -> None: ...
    @overload
    def add_text(self, openBracket: RichChar, text: RichString, closeBracket: RichChar, mathNodes: list[Node], /) -> None: ...
    def add_text(self, c: RichChar, mathNodes: list[Node] | RichString, closeBracket: RichChar = ..., mathNodes_4: list[Node] = ..., /) -> None:
        if closeBracket is ...:
            run = Run(self.document, c.character)
            run.run_pr = c.run_pr
            mathNodes.append(run)
        else:
            text = mathNodes
            nodes = mathNodes_4
            self.add_text(c, nodes)
            for i in range(text.length):
                self.add_text(text.get_internal(i), nodes)
            self.add_text(closeBracket, nodes)

    def array_to_office_math(self, tokens: list[str], data: list[RichString]) -> OfficeMath:
        matrix_object = MathObjectMatrix()
        matrix_object.is_eq_array = True
        matrix = OfficeMath(self.document, matrix_object, self.__run_pr)

        column_pr = MathMatrixColumnPr()
        columns_count = 1

        for token in tokens:
            match = FieldEQ.__token_regex.search(token)
            token_name = _group(match, 1).strip()
            value = _group(match, 2)
            token_value = formatterpal.parse_int(value) if stringutil.has_chars(value) else 0

            if token_name == "\\al":
                column_pr.horizontal_alignment = HorizontalAlignment.Left
            elif token_name == "\\ac":
                column_pr.horizontal_alignment = HorizontalAlignment.Center
            elif token_name == "\\ar":
                column_pr.horizontal_alignment = HorizontalAlignment.Right
            elif token_name == "\\co":
                columns_count = max(columns_count, token_value)
            elif token_name == "\\vs":
                matrix_object.row_spacing_rule = MathSpacingRule.Exactly
                matrix_object.row_spacing = convertutilcore.point_to_twip(token_value)
            elif token_name == "\\hs":
                matrix_object.column_spacing_rule = MathSpacingRule.Exactly
                matrix_object.column_gap = convertutilcore.point_to_twip(token_value)

        for _ in range(columns_count):
            matrix_object.column_pr_collection.add(column_pr.clone())
        matrix_object.minimum_column_width = 25

        current_column = 0
        row_count = 0
        current_row = None

        for item in data:
            if current_row is None or current_column == columns_count:
                current_row = FieldEQ.create_matrix_row(matrix, self.__run_pr, False)
                current_column = 0
                row_count += 1

            arg_base = MathObjectArgumentBase(MathObjectType.Argument)
            argument = OfficeMath(self.document, arg_base, self.__run_pr)
            FieldEQ.add_children(argument, self.read_math_nodes(item))
            current_row.append_child(argument)
            current_column += 1

        if matrix_object.row_spacing_rule == MathSpacingRule.Default and row_count > 2:
            matrix_object.row_spacing_rule = MathSpacingRule.Exactly
            matrix_object.row_spacing = convertutilcore.point_to_twip(2.5)

        return matrix

    def as_office_math(self) -> OfficeMath:
        node = self.eq_field_code_to_office_math()
        return node if isinstance(node, OfficeMath) else None

    def box_to_office_math(self, tokens: list[str], data: list[RichString]) -> OfficeMath:
        border_box_object = MathObjectBorderBox()
        border_box_object.hide_bottom_edge = True
        border_box_object.hide_left_edge = True
        border_box_object.hide_right_edge = True
        border_box_object.hide_top_edge = True

        for token in tokens:
            if token == "\\to":
                border_box_object.hide_top_edge = False
            elif token == "\\bo":
                border_box_object.hide_bottom_edge = False
            elif token == "\\le":
                border_box_object.hide_left_edge = False
            elif token == "\\ri":
                border_box_object.hide_right_edge = False

        border_box = OfficeMath(self.document, border_box_object, self.__run_pr)
        argument = OfficeMath(self.document, MathObjectArgumentBase(MathObjectType.Argument), self.__run_pr)
        FieldEQ.add_children(argument, self.read_math_nodes(_at(data, 0)))
        border_box.append_child(argument)
        return border_box

    def bracket_to_office_math(self, tokens: list[str], data: list[RichString]) -> OfficeMath:
        brackets_object = MathObjectDelimiter()
        prev_token = ""

        for token in tokens:
            if token == "\\b":
                prev_token = token
            elif token in ("\\rc", "\\lc", "\\bc"):
                if prev_token == "\\b":
                    empty_char = "\0"
                    brackets_object.beginning_character = empty_char
                    brackets_object.ending_character = empty_char
                prev_token = token
            else:
                c = _char_at(token, 1) if len(token) > 1 else " "
                if prev_token == "\\rc":
                    brackets_object.ending_character = c
                elif prev_token == "\\lc":
                    brackets_object.beginning_character = c
                elif prev_token == "\\bc":
                    brackets_object.beginning_character = c
                    brackets_object.ending_character = self.get_closing_bracket(c)

        brackets = OfficeMath(self.document, brackets_object, self.__run_pr)
        argument = OfficeMath(self.document, MathObjectArgumentBase(MathObjectType.Argument), self.__run_pr)
        FieldEQ.add_children(argument, self.read_math_nodes(_at(data, 0)))
        brackets.append_child(argument)
        return brackets

    @staticmethod
    def create_matrix_row(parentMatrix: OfficeMath, runPr: RunPr, isOverstrikeRow: bool) -> OfficeMath:
        matrix_row = MathObjectMatrixRow()
        matrix_row.is_overstrike_row = isOverstrikeRow
        row = OfficeMath(parentMatrix.document, matrix_row, runPr)
        parentMatrix.append_child(row)
        return row

    @staticmethod
    def data_separator() -> str:
        return ";" if formatterpal.get_decimal_separator_current() == "," else ","

    def displace_to_office_math(self, tokens: list[str], data: list[RichString]) -> OfficeMath:
        displacement = OfficeMath(self.document, MathObjectPhantom(), self.__run_pr)
        argument = OfficeMath(self.document, MathObjectArgumentBase(MathObjectType.Argument), self.__run_pr)
        displacement.append_child(argument)
        for token in tokens:
            match = FieldEQ.__token_regex.search(token)
            token_name = _group(match, 1).strip().lower()
            value_string = _group(match, 2)
            token_value = formatterpal.parse_int(value_string) if stringutil.has_chars(value_string) else 0

            if token_name == FieldEQ.__left_displacement:
                argument.displacement = -token_value
            elif token_name == FieldEQ.__right_displacement:
                argument.displacement = token_value

        if len(data) > 0:
            FieldEQ.add_children(argument, self.read_math_nodes(_at(data, 0)))

        return displacement

    def eq_field_code_to_office_math(self) -> Node:
        field_code = FieldEQ.FieldEQCodeParser.parse(self)

        try:
            field_code = field_code.trim()
            if field_code.length <= 0:
                return Run(self.document)

            self.__run_pr = attrcollectionextension.clone(self.start.run_pr)

            para = OfficeMath(self.document, MathObjectOMathPara(), self.__run_pr)
            o_math = OfficeMath(self.document, MathObjectOMath(), self.__run_pr)
            para.is_converted_from_eq = True
            para.append_child(o_math)
            FieldEQ.add_children(o_math, self.read_math_nodes(field_code))

            return para
        except Exception:
            error_run = Run(self.document, "Error!")
            error_run.run_pr = attrcollectionextension.clone(self.start.run_pr)
            error_run.font.bold = True
            return error_run

    def eq_to_office_math(self, tokens: list[str], data: list[RichString]) -> OfficeMath:
        key_token = _at(tokens, 0)
        key = key_token.lower()

        if key == "\\a":
            return self.array_to_office_math(tokens, data)
        if key == "\\b":
            return self.bracket_to_office_math(tokens, data)
        if key == "\\d":
            return self.displace_to_office_math(tokens, data)
        if key == "\\f":
            return self.fraction_to_office_math(data)
        if key == "\\i":
            return self.integral_to_office_math(tokens, data)
        if key == "\\l":
            return self.list_to_office_math(data)
        if key == "\\o":
            return self.overstrike_to_office_math(tokens, data)
        if key == "\\r":
            return self.radical_to_office_math(data)
        if key == "\\s":
            return self.script_to_office_math(tokens, data)
        if key == "\\x":
            return self.box_to_office_math(tokens, data)
        raise ArgumentException("Unexpected token.")

    def fraction_to_office_math(self, data: list[RichString]) -> OfficeMath:
        fraction = OfficeMath(self.document, MathObjectFraction(), self.__run_pr)

        numerator = OfficeMath(self.document, MathObjectArgumentBase(MathObjectType.Numerator), self.__run_pr)
        denominator = OfficeMath(self.document, MathObjectArgumentBase(MathObjectType.Denominator), self.__run_pr)

        fraction.append_child(numerator)
        fraction.append_child(denominator)

        FieldEQ.add_children(numerator, self.read_math_nodes(_at(data, 0)))
        FieldEQ.add_children(denominator, self.read_math_nodes(_at(data, 1)))

        return fraction

    @staticmethod
    def get_argument_run_pr(math: OfficeMath) -> RunPr:
        run = math.get_child(NodeType.Run, 0, True)
        return run.run_pr if run is not None else math.run_pr

    @staticmethod
    def get_closing_bracket(openBracket: str) -> str:
        return {"{": "}", "[": "]", "(": ")", "<": ">"}.get(openBracket, openBracket)

    def get_fake_para(self) -> Paragraph:
        paragraph = Paragraph(
            self.document,
            attrcollectionextension.clone(self.start.parent_paragraph.para_pr),
            RunPr(),
        )

        parent_cell = self.start.parent_paragraph.parent_cell
        if parent_cell is not None:
            table = Table(self.document)
            row = Row(self.document)
            table.append_child(row)
            cell = Cell(self.document, parent_cell.cell_pr)
            cell.append_child(paragraph)
            row.append_child(cell)

        return paragraph

    def get_fake_result(self) -> NodeRange:
        eq = self.eq_field_code_to_office_math()
        paragraph = self.get_fake_para()
        paragraph.append_child(eq)
        return NodeRange(eq, eq)

    def integral_to_office_math(self, tokens: list[str], data: list[RichString]) -> OfficeMath:
        nary_object = MathObjectNAry()
        nary_object.limit_location = MathLimitLocation.UnderOver
        prev_token = ""
        nary_object.grow_to_match_operand = True

        for token in tokens:
            if token == "\\su":
                nary_object.character = "\u2211"
            elif token == "\\pr":
                nary_object.character = "\u220F"
            elif token == "\\in":
                nary_object.limit_location = MathLimitLocation.SubscriptSuperscript
            elif token in ("\\fc", "\\vc"):
                prev_token = token
            else:
                if prev_token == "\\fc":
                    nary_object.character = _char_at(token, 1)
                    nary_object.grow_to_match_operand = False
                elif prev_token == "\\vc":
                    nary_object.character = _char_at(token, 1)
                    nary_object.grow_to_match_operand = True

        nary = OfficeMath(self.document, nary_object, self.__run_pr)

        subscript_part = OfficeMath(self.document, MathObjectArgumentBase(MathObjectType.SubscriptPart), self.__run_pr)
        superscript_part = OfficeMath(self.document, MathObjectArgumentBase(MathObjectType.SuperscriptPart), self.__run_pr)
        argument = OfficeMath(self.document, MathObjectArgumentBase(MathObjectType.Argument), self.__run_pr)

        nary.append_child(subscript_part)
        nary.append_child(superscript_part)
        nary.append_child(argument)

        FieldEQ.add_children(subscript_part, self.read_math_nodes(_at(data, 0)))
        FieldEQ.add_children(superscript_part, self.read_math_nodes(_at(data, 1)))
        FieldEQ.add_children(argument, self.read_math_nodes(_at(data, 2)))

        return nary

    @staticmethod
    def is_data_end(c: str) -> bool:
        return c == ")"

    @staticmethod
    def is_data_separator(c: str) -> bool:
        return c == FieldEQ.data_separator()

    @staticmethod
    def is_data_start(c: str) -> bool:
        return c == "("

    @staticmethod
    def is_displacement_token(token: str) -> bool:
        return token.startswith(FieldEQ.__left_displacement) or token.startswith(FieldEQ.__right_displacement)

    @staticmethod
    def is_token_start(c: str) -> bool:
        return c == "\\"

    def list_to_office_math(self, data: list[RichString]) -> OfficeMath:
        delimiter_object = MathObjectDelimiter()
        delimiter_object.beginning_character = "\0"
        delimiter_object.ending_character = "\0"
        delimiter_object.separator_character = self.data_separator()

        delimiter = OfficeMath(self.document, delimiter_object, self.__run_pr)

        for val in data:
            argument = OfficeMath(self.document, MathObjectArgumentBase(MathObjectType.Argument), self.__run_pr)
            delimiter.append_child(argument)
            FieldEQ.add_children(argument, self.read_math_nodes(val))

        return delimiter

    def overstrike_to_office_math(self, tokens: list[str], data: list[RichString]) -> OfficeMath:
        matrix_object = MathObjectMatrix()
        matrix_object.base_justification = MathBaseJustification.Top
        matrix = OfficeMath(self.document, matrix_object, self.__run_pr)
        row = FieldEQ.create_matrix_row(matrix, self.__run_pr, True)

        column_pr = MathMatrixColumnPr()
        for token in tokens:
            if token == "\\al":
                column_pr.horizontal_alignment = HorizontalAlignment.Left
            elif token == "\\ac":
                column_pr.horizontal_alignment = HorizontalAlignment.Center
            elif token == "\\ar":
                column_pr.horizontal_alignment = HorizontalAlignment.Right

        for val in data:
            argument = OfficeMath(self.document, MathObjectArgumentBase(MathObjectType.Argument), self.__run_pr)
            row.append_child(argument)
            matrix_object.column_pr_collection.add(column_pr.clone())
            FieldEQ.add_children(argument, self.read_math_nodes(val))

        return matrix

    def radical_to_office_math(self, data: list[RichString]) -> OfficeMath:
        radical_object = MathObjectRadical()
        radical = OfficeMath(self.document, radical_object, self.__run_pr)

        if len(data) == 1:
            degree = OfficeMath(self.document, MathObjectArgumentBase(MathObjectType.Degree), self.__run_pr)
            radical.append_child(degree)

            argument = OfficeMath(self.document, MathObjectArgumentBase(MathObjectType.Argument), self.__run_pr)
            FieldEQ.add_children(argument, self.read_math_nodes(_at(data, 0)))
            radical.append_child(argument)

            radical_object.is_hide_degree = True
        else:
            degree = OfficeMath(self.document, MathObjectArgumentBase(MathObjectType.Degree), self.__run_pr)
            FieldEQ.add_children(degree, self.read_math_nodes(_at(data, 0)))
            radical.append_child(degree)

            argument = OfficeMath(self.document, MathObjectArgumentBase(MathObjectType.Argument), self.__run_pr)
            FieldEQ.add_children(argument, self.read_math_nodes(_at(data, 1)))
            radical.append_child(argument)

        return radical

    def read_data_end(self, c: RichChar, currentToken: StringBuilder, tokens: list[str], openBrackets: list[RichChar], currentData: RichStringBuilder, data: list[RichString], mathNodes: list[Node]) -> None:
        if currentToken.length == 1:
            currentToken.append(c.character)
            return

        if len(openBrackets) == 1:
            data.append(currentData.to_rich_string())
            currentData.clear()
            currentToken.length = 0

            if len(tokens) != 0:
                mathNodes.append(self.eq_to_office_math(tokens, data))
            else:
                self.add_text(openBrackets[0], _at(data, 0), c, mathNodes)

            tokens.clear()
            data.clear()

        if len(openBrackets) == 0:
            raise ArgumentOutOfRangeException("index")
        openBrackets.pop()

        if len(openBrackets) > 0:
            currentData.append_internal(c)

    @staticmethod
    def read_data_separator(c: RichChar, openBrackets: list[RichChar], currentData: RichStringBuilder, data: list[RichString]) -> None:
        if len(openBrackets) == 1:
            data.append(currentData.to_rich_string())
            currentData.clear()
        else:
            currentData.append_internal(c)

    @staticmethod
    def read_data_start(c: RichChar, currentToken: StringBuilder, tokens: list[str], openBrackets: list[RichChar], currentData: RichStringBuilder) -> None:
        if currentToken.length == 1:
            currentToken.append(c.character)
            return

        if currentToken.length != 0 and len(openBrackets) == 0:
            tokens.append(currentToken.to_string().strip())
            currentToken.length = 0

        if len(openBrackets) > 0:
            currentData.append_internal(c)

        openBrackets.append(c)

    def read_math_nodes(self, fieldCode: RichString) -> list[Node]:
        math_nodes: list[Node] = []

        if fieldCode is None or fieldCode.length == 0:
            return math_nodes

        current_token = StringBuilder()
        current_data = RichStringBuilder()
        tokens: list[str] = []
        data: list[RichString] = []
        open_brackets: list[RichChar] = []

        i = 0
        while i < fieldCode.length:
            c = fieldCode.get_internal(i)

            self.set_underline_settings(c)

            if self.is_token_start(c.character) and len(open_brackets) == 0:
                self.read_token_start(c, current_token, tokens)
            elif self.is_data_start(c.character):
                self.read_data_start(c, current_token, tokens, open_brackets, current_data)
            elif self.is_data_end(c.character):
                if (len(tokens) > 0 and self.is_displacement_token(tokens[len(tokens) - 1])
                        and len(open_brackets) == 1 and i < fieldCode.length - 1):
                    data.append(fieldCode.get_internal(i + 1).to_rich_string())
                    i += 1

                self.read_data_end(c, current_token, tokens, open_brackets, current_data, data, math_nodes)
            elif self.is_data_separator(c.character):
                self.read_data_separator(c, open_brackets, current_data, data)
            else:
                self.read_text(c, current_token, open_brackets, current_data, math_nodes)

            i += 1

        return math_nodes

    def read_text(self, c: RichChar, currentToken: StringBuilder, openBrackets: list[RichChar], currentData: RichStringBuilder, mathNodes: list[Node]) -> None:
        if len(openBrackets) > 0:
            currentData.append_internal(c)
        elif currentToken.length != 0:
            currentToken.append(c.character)
        else:
            self.add_text(c, mathNodes)

    @staticmethod
    def read_token_start(c: RichChar, currentToken: StringBuilder, tokens: list[str]) -> None:
        if currentToken.length != 0:
            tokens.append(currentToken.to_string().strip())
            currentToken.length = 0

        currentToken.append(c.character)

    def script_to_office_math(self, tokens: list[str], data: list[RichString]) -> OfficeMath:
        matrix_object = MathObjectMatrix()
        matrix_object.row_spacing_rule = MathSpacingRule.Exactly
        matrix_object.column_pr_collection.add(MathMatrixColumnPr())
        matrix = OfficeMath(self.document, matrix_object, self.__run_pr)

        row0 = FieldEQ.create_matrix_row(matrix, self.__run_pr, False)
        argument0 = OfficeMath(self.document, MathObjectArgumentBase(MathObjectType.Argument), self.__run_pr)
        row0.append_child(argument0)

        row1 = FieldEQ.create_matrix_row(matrix, self.__run_pr, False)
        argument1 = OfficeMath(self.document, MathObjectArgumentBase(MathObjectType.Argument), self.__run_pr)
        row1.append_child(argument1)

        for token in tokens:
            match = FieldEQ.__token_regex.search(token)
            token_name = _group(match, 1).strip()
            value_string = _group(match, 2)

            if token_name != "\\up" and token_name != "\\do":
                continue

            token_value = formatterpal.parse_int(value_string) if stringutil.has_chars(value_string) else 2
            nodes = self.read_math_nodes(_at(data, 0))
            swap_arguments = (token_name == "\\up" and token_value < 0) or (token_name == "\\do" and token_value >= 0)
            up_arg = argument1 if swap_arguments else argument0
            down_arg = argument0 if swap_arguments else argument1
            self.add_script_elements(up_arg, down_arg, nodes)
            matrix_object.row_spacing = convertutilcore.point_to_twip(abs(token_value))
            matrix_object.base_justification = MathBaseJustification.Top if swap_arguments else MathBaseJustification.Bottom

        return matrix

    def set_underline_settings(self, c: RichChar) -> None:
        if c.run_pr.underline == Underline.None_:
            return

        self.__run_pr.underline = c.run_pr.underline
        self.__run_pr.underline_color = c.run_pr.underline_color

    class FieldEQCodeParser:
        def __init__(self, range: NodeRange) -> None:
            self.__node_enumerator: NodeEnumerator = NodeEnumerator(range)
            self.__field_char_counter: FieldCharCounter = FieldCharCounter()

        @property
        def current_node(self) -> Node:
            return self.__node_enumerator.current_node

        @property
        def current_node_offset(self) -> int:
            return self.__node_enumerator.current_position.offset

        @property
        def current_node_position(self) -> DocumentPosition:
            return self.__node_enumerator.current_position

        def dispose(self) -> None:
            self.__node_enumerator.dispose()

        @overload
        @staticmethod
        def parse(field: Field, /) -> RichString: ...
        @overload
        @staticmethod
        def parse(self) -> RichString: ...
        @staticmethod
        def parse(field: Field = ..., /) -> RichString:
            argument = field.field_code_cache.get_argument(0)
            if argument is None:
                return RichString.Empty

            parser = FieldEQ.FieldEQCodeParser(argument.range)
            try:
                return parser.__parse()
            finally:
                parser.dispose()

        def __parse(self) -> RichString:
            builder = RichStringBuilder()

            while True:
                if not self.__node_enumerator.move_to_next_node(True, False):
                    break

                self.__field_char_counter.visit_node(self.current_node)

                self.process_node(builder)

            return builder.to_rich_string()

        def process_field(self, builder: RichStringBuilder) -> None:
            field_start: FieldStart = self.current_node

            if self.__field_char_counter.fields_depth != 1:
                return

            field_type = field_start.field_type

            if field_type in (
                FieldType.FieldSymbol,
                FieldType.FieldAutoNum,
                FieldType.FieldAutoNumLegal,
                FieldType.FieldAutoNumOutline,
                FieldType.FieldGoToButton,
                FieldType.FieldMacroButton,
            ):
                fake_result = field_start.get_field().get_fake_result()
                self.process_node_range(builder, fake_result)
            elif field_type == FieldType.FieldEquation:
                builder.append_internal(self.parse(field_start.get_field()))

        def process_node(self, builder: RichStringBuilder) -> None:
            node_type = self.current_node.node_type

            if node_type == NodeType.FieldStart:
                self.process_field(builder)
            elif node_type == NodeType.Run:
                if not self.__field_char_counter.is_in_field_code:
                    self.process_run(builder)

        @staticmethod
        def process_node_range(builder: RichStringBuilder, range: NodeRange) -> None:
            if range is None:
                return

            for node in range:
                run = node if isinstance(node, Run) else None
                if run is not None:
                    builder.append(run.text, run.run_pr)

        def process_run(self, builder: RichStringBuilder) -> None:
            if self.current_node_position.is_end:
                return

            run = self.current_node
            builder.append(_char_at(run.text, self.current_node_offset), run.run_pr)

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            self.dispose()

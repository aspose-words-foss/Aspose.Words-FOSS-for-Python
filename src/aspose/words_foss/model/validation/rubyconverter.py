from __future__ import annotations
import re
from typing import TYPE_CHECKING, overload

from aspose.foundation.base.language import Language
from aspose.words_foss.model.formatting.attrcollectionextension import clone
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.text.inlinehelper import fetch_attr
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.document.saveformat import SaveFormat
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.nodes.fieldbundle import FieldBundle
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.math.mathbasejustification import MathBaseJustification
    from aspose.words_foss.model.math.mathmatrixcolumnpr import MathMatrixColumnPr
    from aspose.words_foss.model.math.mathobjectargumentbase import MathObjectArgumentBase
    from aspose.words_foss.model.math.mathobjectmatrix import MathObjectMatrix
    from aspose.words_foss.model.math.mathobjectmatrixrow import MathObjectMatrixRow
    from aspose.words_foss.model.math.mathobjectomath import MathObjectOMath
    from aspose.words_foss.model.math.mathobjectomathpara import MathObjectOMathPara
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
    from aspose.words_foss.model.math.mathspacingrule import MathSpacingRule
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.manipulation.nodejoinmode import NodeJoinMode
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.nodes.manipulation.noderemover import NodeRemover
    from aspose.words_foss.model.math.officemath import OfficeMath
    from aspose.words_foss.model.text.ruby import Ruby
    from aspose.words_foss.model.text.rubyalignment import RubyAlignment
    from aspose.words_foss.model.text.rubychunk import RubyChunk
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.document.saveinfo import SaveInfo
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    FieldBundle = _lazy_import(globals(), 'FieldBundle', 'aspose.words_foss.model.fields.nodes.fieldbundle', 'FieldBundle')
    FieldEnd = _lazy_import(globals(), 'FieldEnd', 'aspose.words_foss.model.fields.nodes.fieldend', 'FieldEnd')
    FieldSeparator = _lazy_import(globals(), 'FieldSeparator', 'aspose.words_foss.model.fields.nodes.fieldseparator', 'FieldSeparator')
    FieldStart = _lazy_import(globals(), 'FieldStart', 'aspose.words_foss.model.fields.nodes.fieldstart', 'FieldStart')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    MathBaseJustification = _lazy_import(globals(), 'MathBaseJustification', 'aspose.words_foss.model.math.mathbasejustification', 'MathBaseJustification')
    MathMatrixColumnPr = _lazy_import(globals(), 'MathMatrixColumnPr', 'aspose.words_foss.model.math.mathmatrixcolumnpr', 'MathMatrixColumnPr')
    MathObjectArgumentBase = _lazy_import(globals(), 'MathObjectArgumentBase', 'aspose.words_foss.model.math.mathobjectargumentbase', 'MathObjectArgumentBase')
    MathObjectMatrix = _lazy_import(globals(), 'MathObjectMatrix', 'aspose.words_foss.model.math.mathobjectmatrix', 'MathObjectMatrix')
    MathObjectMatrixRow = _lazy_import(globals(), 'MathObjectMatrixRow', 'aspose.words_foss.model.math.mathobjectmatrixrow', 'MathObjectMatrixRow')
    MathObjectOMath = _lazy_import(globals(), 'MathObjectOMath', 'aspose.words_foss.model.math.mathobjectomath', 'MathObjectOMath')
    MathObjectOMathPara = _lazy_import(globals(), 'MathObjectOMathPara', 'aspose.words_foss.model.math.mathobjectomathpara', 'MathObjectOMathPara')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')
    MathSpacingRule = _lazy_import(globals(), 'MathSpacingRule', 'aspose.words_foss.model.math.mathspacingrule', 'MathSpacingRule')
    NodeJoinMode = _lazy_import(globals(), 'NodeJoinMode', 'aspose.words_foss.model.nodes.manipulation.nodejoinmode', 'NodeJoinMode')
    NodeRemover = _lazy_import(globals(), 'NodeRemover', 'aspose.words_foss.model.nodes.manipulation.noderemover', 'NodeRemover')
    OfficeMath = _lazy_import(globals(), 'OfficeMath', 'aspose.words_foss.model.math.officemath', 'OfficeMath')
    Ruby = _lazy_import(globals(), 'Ruby', 'aspose.words_foss.model.text.ruby', 'Ruby')
    RubyAlignment = _lazy_import(globals(), 'RubyAlignment', 'aspose.words_foss.model.text.rubyalignment', 'RubyAlignment')
    RubyChunk = _lazy_import(globals(), 'RubyChunk', 'aspose.words_foss.model.text.rubychunk', 'RubyChunk')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')

if TYPE_CHECKING:
    from aspose.words_foss.model.validation.documentvalidator import DocumentValidator
    from aspose.words_foss.model.text.rubychunkcollection import RubyChunkCollection


class RubyConverter:
    __eq_field_regex: re.Pattern[str] = re.compile(
        r"EQ\s*"
        r"(?:\\\*\s*jc([0-5]{1}))?\s*"
        r"(?:\\\*\s*\x22Font\:(.*)\x22)?\s*"
        r"(?:\\\*\s*hps([0-9]+))?\s*"
        r"\\o\s*(\\a[ldr]{1}\s*)?\(\\s\s*\\up\s*([0-9]+)\s*\((.*)\)\s*,\s*(.*)\)"
    )
    __subscript_regex: re.Pattern[str] = re.compile(r"\\\\s\\\\do\s*(\d+)")

    def __init__(self, validator: 'DocumentValidator', saveInfo: SaveInfo) -> None:
        self.__temp_nodes: list[Node] = []
        self.__save_info: SaveInfo = saveInfo
        self.__validator: 'DocumentValidator' = validator

    @staticmethod
    def add_column_pr(objMatrix: MathObjectMatrix, alignment: RubyAlignment) -> None:
        column_pr = MathMatrixColumnPr()
        column_pr.horizontal_alignment = RubyConverter.get_horizontal_alignment(alignment)
        objMatrix.column_pr_collection.add(column_pr)

    @staticmethod
    def add_row_argument(doc: DocumentBase, ruby: Ruby, row: OfficeMath, top: bool) -> None:
        # WORDSNET-21509 ruby.Top ('w:rt' tag - Phonetic Guide Text) can be empty, just exit.
        # WORDSNET-25876 rubyBase can be empty as well
        if (top and ruby.top.count == 0) or (not top and ruby.base.count == 0):
            return

        if top:
            run_pr = clone(ruby.top[0].RunPr)
            run_pr.size = ruby.TopSize
            text = ruby.top.text
        else:
            run_pr = clone(ruby.base[0].RunPr)
            run_pr.size = ruby.BaseSize
            text = ruby.base.text

        if ruby.Alignment == RubyAlignment.DistributeLetter or ruby.Alignment == RubyAlignment.DistributeSpace:
            RubyConverter.add_text_to_row_if_alignment_is_distribute(doc, ruby, row, top, text, run_pr)
        else:
            RubyConverter.add_text_to_row(text, doc, run_pr, row)

    @staticmethod
    def add_ruby_chunks(text: str, index: int, range: NodeRange, chunks: 'RubyChunkCollection') -> None:
        pos = 0
        remains = len(text)

        while remains > 0:
            run = RubyConverter.get_run_at(range, index + pos)

            # Run position.
            run_start = RubyConverter.get_run_start(range, run)

            # Local position in run.
            local_pos = index + pos - run_start

            chunk = RubyChunk()

            len_from_this_run = min(len(run.text) - local_pos, remains)
            chunk.Text = run.text[local_pos:local_pos + len_from_this_run]
            chunk.RunPr = clone(run.run_pr)
            chunks.add(chunk)

            pos += len_from_this_run
            remains -= len_from_this_run

    @staticmethod
    def add_text_to_row(text: str, doc: DocumentBase, runPr: RunPr, row: OfficeMath) -> None:
        arg_run = Run(doc, text, runPr)
        arg = OfficeMath(doc, MathObjectArgumentBase(MathObjectType.Argument))
        row.append_child(arg)
        arg.append_child(arg_run)

    @staticmethod
    def add_text_to_row_if_alignment_is_distribute(doc: DocumentBase, ruby: Ruby, row: OfficeMath, top: bool, text: str, runPr: RunPr) -> None:
        if len(ruby.top.text) == len(ruby.base.text):
            # Add each letter in a separate column.
            for i in range(len(text)):
                # Add columnPr for the additional column.
                if i > 0 and top:
                    office_math = row.parent_node
                    RubyConverter.add_column_pr(office_math.math_object, ruby.Alignment)

                RubyConverter.add_text_to_row(text[i], doc, runPr, row)
        else:
            runPr.spacing = RubyConverter.get_spacing(ruby, top)
            RubyConverter.add_text_to_row(text, doc, runPr, row)

    def convert(self, rubyRun: Run) -> None:
        save_format = self.__save_info.save_format
        if save_format in (SaveFormat.Doc, SaveFormat.Dot, SaveFormat.Rtf):
            self.insert_temp_nodes(RubyConverter.convert_to_field_nodes(rubyRun), rubyRun)
        elif save_format in (
            SaveFormat.Docx,
            SaveFormat.Dotx,
            SaveFormat.Dotm,
            SaveFormat.Docm,
            SaveFormat.FlatOpc,
            SaveFormat.FlatOpcMacroEnabled,
            SaveFormat.FlatOpcTemplate,
            SaveFormat.FlatOpcTemplateMacroEnabled,
            SaveFormat.WordML,
            SaveFormat.Text,
            SaveFormat.Html,
            SaveFormat.Mhtml,
        ):
            # Do nothing.
            pass
        else:
            # WORDSNET-26731 Ruby run with EQ superscript should be treated as EQField.
            ruby = rubyRun.run_pr[fontattr.Ruby]
            if RubyConverter.__subscript_regex.search(ruby.base.text) is not None:
                nodes = RubyConverter.convert_to_field_nodes(rubyRun)
            else:
                nodes = [RubyConverter.convert_to_office_math(rubyRun)]

            self.insert_temp_nodes(nodes, rubyRun)

    @staticmethod
    def convert_to_field_nodes(rubyRun: Run) -> list[Node]:
        ruby = rubyRun.run_pr[fontattr.Ruby]
        doc = rubyRun.document

        # 1 - field start
        # 2 - field code start
        #     top runs
        # 3 - field code middle
        #     base runs
        # 4 - field code end
        # 5 - field separator
        # 6 - field end
        field_nodes: list[Node] = []

        base_run_pr = RunPr()
        base_run_pr.set_attr(fontattr.Size, ruby.BaseSize)

        field_nodes.append(FieldStart(doc, clone(base_run_pr), FieldType.FieldEquation))

        font_name = rubyRun.font.name_ascii
        distance = ruby.Distance
        half_distance = distance // 2 if distance >= 0 else -((-distance) // 2)

        field_code_start = "EQ \\* jc{0} \\* \"Font:{1}\" \\* hps{2} \\o\\ad(\\s\\up {3}(".format(
            int(ruby.Alignment),
            '' if font_name is None else font_name,
            ruby.TopSize,
            half_distance,
        )
        field_nodes.append(Run(doc, field_code_start, clone(base_run_pr)))

        for i in range(ruby.top.count):
            chunk = ruby.top[i]
            field_nodes.append(Run(doc, chunk.Text, clone(chunk.RunPr)))

        field_nodes.append(Run(doc, "),", clone(base_run_pr)))

        for i in range(ruby.base.count):
            chunk = ruby.base[i]
            field_nodes.append(Run(doc, chunk.Text, clone(chunk.RunPr)))

        field_nodes.append(Run(doc, ")", clone(base_run_pr)))
        field_nodes.append(FieldSeparator(doc, clone(base_run_pr), FieldType.FieldEquation))
        field_nodes.append(FieldEnd(doc, clone(base_run_pr), FieldType.FieldEquation, True))

        return field_nodes

    @staticmethod
    def convert_to_office_math(rubyRun: Run) -> OfficeMath:
        ruby = rubyRun.run_pr[fontattr.Ruby]
        doc = rubyRun.document

        math_para = OfficeMath(doc, MathObjectOMathPara(), rubyRun.run_pr)
        math_node = OfficeMath(doc, MathObjectOMath(), rubyRun.run_pr)

        obj_matrix = MathObjectMatrix()
        # WORDSNET-17442 The vertical justification of the matrix representing Ruby, should be "bottom".
        obj_matrix.base_justification = MathBaseJustification.Bottom
        obj_matrix.column_spacing_rule = MathSpacingRule.Exactly
        obj_matrix.column_gap = 0

        RubyConverter.add_column_pr(obj_matrix, ruby.Alignment)

        office_math_matrix = OfficeMath(doc, obj_matrix, rubyRun.run_pr)
        row_top = OfficeMath(doc, MathObjectMatrixRow(), rubyRun.run_pr)
        row_base = OfficeMath(doc, MathObjectMatrixRow(), rubyRun.run_pr)
        office_math_matrix.append_child(row_top)
        office_math_matrix.append_child(row_base)

        math_node.append_child(office_math_matrix)
        math_para.append_child(math_node)
        math_para.is_converted_from_ruby = True

        # Add the top text.
        RubyConverter.add_row_argument(doc, ruby, row_top, True)
        # Add the base text.
        RubyConverter.add_row_argument(doc, ruby, row_base, False)

        return math_para

    @overload
    @staticmethod
    def convert_to_ruby(fieldBundle: FieldBundle, /) -> Ruby: ...
    @overload
    @staticmethod
    def convert_to_ruby(field: Field, /) -> Ruby: ...
    @staticmethod
    def convert_to_ruby(fieldBundle: FieldBundle | Field, /) -> Ruby:
        if isinstance(fieldBundle, FieldBundle):
            field = fieldBundle.get_field()
        else:
            field = fieldBundle

        jc_group = 1
        hps_group = 3
        dist_group = 5
        r1_group = 6
        r2_group = 7

        field_code = field.get_field_code()

        matches = list(RubyConverter.__eq_field_regex.finditer(field_code))

        # We need exactly one match.
        if len(matches) != 1:
            return None

        groups = matches[0]

        # WORDSNET-25920 There should not be '\do' subscript switch in base of Ruby.
        if RubyConverter.__subscript_regex.search(groups.group(r2_group) or '') is not None:
            return None

        ruby = Ruby()

        # Fill general properties.
        if groups.group(jc_group) is not None:
            ruby.Alignment = RubyAlignment(formatterpal.parse_int(groups.group(jc_group)))

        if groups.group(hps_group) is not None:
            ruby.TopSize = formatterpal.parse_int(groups.group(hps_group))

        ruby.Distance = formatterpal.parse_int(groups.group(dist_group)) * 2

        ruby.BaseSize = int(fetch_attr(field.start, fontattr.Size))
        ruby.Language = Language(fetch_attr(field.start, fontattr.LocaleIdFarEast))

        field_code_range = field.get_field_code_range()

        # Make copy for top run in ruby.
        RubyConverter.add_ruby_chunks(groups.group(r1_group) or '', groups.start(r1_group), field_code_range, ruby.top)

        # Make copy for base run in ruby.
        RubyConverter.add_ruby_chunks(groups.group(r2_group) or '', groups.start(r2_group), field_code_range, ruby.base)

        return ruby

    @staticmethod
    def get_horizontal_alignment(alignment: RubyAlignment) -> HorizontalAlignment:
        if alignment == RubyAlignment.Left:
            return HorizontalAlignment.Left
        if alignment == RubyAlignment.Right or alignment == RubyAlignment.RightVertical:
            return HorizontalAlignment.Right
        return HorizontalAlignment.Center

    @staticmethod
    def get_run_at(range: NodeRange, index: int) -> Run:
        pos = 0
        for node in range:
            length = node.get_text_length()
            if pos + length > index and node.node_type == NodeType.Run:
                return node
            pos += length

        end_node = range.end.node
        return end_node if isinstance(end_node, Run) else None

    @staticmethod
    def get_run_start(range: NodeRange, run: Run) -> int:
        pos = 0
        for node in range:
            if node is run:
                return pos
            pos += node.get_text_length()

        return 0

    @staticmethod
    def get_spacing(ruby: Ruby, top: bool) -> int:
        width_base = len(ruby.base.text) * ruby.BaseSize
        width_top = len(ruby.top.text) * ruby.TopSize
        delta = width_base - width_top
        step = 5 if ruby.Alignment == RubyAlignment.DistributeLetter else 4
        length = len(ruby.top.text) if top else len(ruby.base.text)

        # (int) cast of the absolute difference: truncates and saturates.
        spacing = (min(abs(delta), 2147483647) // length) * step

        if (delta > 0 and top) or (delta < 0 and not top):
            return spacing

        return 0

    def insert_temp_node(self, node: Node, refNode: Node) -> None:
        refNode.insert_next(node)
        self.__temp_nodes.append(node)
        node.accept(self.__validator)

    def insert_temp_nodes(self, nodes: list[Node], refNode: Node) -> None:
        for node in nodes:
            self.insert_temp_node(node, refNode)
            refNode = node

    def revert(self) -> None:
        for node in self.__temp_nodes:
            node.remove()

    @staticmethod
    def transform_equation(fieldBundle: FieldBundle) -> None:
        ruby = RubyConverter.convert_to_ruby(fieldBundle)
        if ruby is None:
            return

        # Make holder run for Ruby.
        doc = fieldBundle.start.document
        ruby_run = Run(doc, "", clone(fieldBundle.start.run_pr))
        ruby_run.run_pr.set_attr(fontattr.Ruby, ruby)

        fieldBundle.start.insert_previous(ruby_run)

        NodeRemover.remove(fieldBundle.start, True, fieldBundle.end, True, NodeJoinMode.DontJoin)
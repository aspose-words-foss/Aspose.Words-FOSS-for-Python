from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.formatting.attrcollectionextension import clone
from aspose.words_foss.model.text.controlchar import LineBreak, LineBreakChar, Space, SpaceChar
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.drawing.core.shapeattr import EquationXML
from aspose.words_foss.model.document.warningstrings import InvalidOfficeMathXml
from aspose.words_foss.model.warnings.warningutil import warn
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.math.mathobjectomathpara import MathObjectOMathPara
    from aspose.words_foss.model.math.mathobjecttype import MathObjectType
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodeutil import is_drawing_object
    from aspose.words_foss.model.math.officemath import OfficeMath
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    MathObjectOMathPara = _lazy_import(globals(), 'MathObjectOMathPara', 'aspose.words_foss.model.math.mathobjectomathpara', 'MathObjectOMathPara')
    MathObjectType = _lazy_import(globals(), 'MathObjectType', 'aspose.words_foss.model.math.mathobjecttype', 'MathObjectType')
    is_drawing_object = _lazy_import(globals(), 'is_drawing_object', 'aspose.words_foss.model.nodes.nodeutil', 'is_drawing_object')
    OfficeMath = _lazy_import(globals(), 'OfficeMath', 'aspose.words_foss.model.math.officemath', 'OfficeMath')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.shape import Shape


class OfficeMathUtil:
    def __init__(self, srcOMath: OfficeMath) -> None:
        self.__src_o_math: OfficeMath = srcOMath

    @staticmethod
    def change_to_display(srcOMath: OfficeMath) -> None:
        office_math_util = OfficeMathUtil(srcOMath)
        office_math_util.change_to_display_core()

    def change_to_display_core(self) -> None:
        # Display format type has effect for top level Office Math only.
        if self.__src_o_math.is_top_level:
            math_object = self.__src_o_math.math_object

            # Current OMath have to be wrapped into MathObjectOMathPara.
            if math_object.math_object_type != MathObjectType.OMathPara:
                # Create new office math paragraph.
                o_math_para = MathObjectOMathPara()

                # Create OfficeMath using current MathObject.
                dst_o_math = OfficeMath(self.__src_o_math.document, math_object)

                # Set OfficeMath paragraph to current MathObject.
                self.__src_o_math.math_object = o_math_para

                # Copy child nodes.
                while self.__src_o_math.has_child_nodes:
                    dst_o_math.append_child(self.__src_o_math.first_child)

                # Append office math to the office math paragraph.
                self.__src_o_math.append_child(dst_o_math)

                self.process_display_o_math_siblings(dst_o_math, True)
                self.process_display_o_math_siblings(dst_o_math, False)

    @staticmethod
    def change_to_inline(srcOMath: OfficeMath) -> None:
        office_math_util = OfficeMathUtil(srcOMath)
        office_math_util.change_to_inline_core()

    def change_to_inline_core(self) -> None:
        # Display format type has effect for top level Office Math only.
        if self.__src_o_math.is_top_level:
            # Parent MathObjectOMathPara have to be removed and all child nodes preserved.
            if self.__src_o_math.math_object.math_object_type == MathObjectType.OMathPara:
                first_child = self.__src_o_math.first_child
                self.__src_o_math.math_object = first_child.math_object

                # Copy child nodes to current Office Math.
                while first_child.has_child_nodes:
                    self.__src_o_math.append_child(first_child.first_child)

                first_child.remove()

                self.process_inline_o_math_siblings()

    @staticmethod
    def convert_shape_to_office_math(shape: 'Shape', warningCallback: IWarningCallback) -> None:
        equation_xml_val = OfficeMathUtil.retrieve_equation_xml(shape)
        if not shape.is_top_level or equation_xml_val is None:
            return

        # Inform customer that shape was not converted to OfficeMath object.
        warn(warningCallback, WarningType.DataLoss, WarningSource.Validator, InvalidOfficeMathXml)

    @staticmethod
    def does_node_start_or_end_with_line_break(node: Node, fromBeginning: bool) -> bool:
        if node is None:
            return False

        is_line_break_found = False

        node_type = node.node_type
        if node_type == NodeType.OfficeMath:
            office_math = node
            if office_math.has_child_nodes:
                office_node = office_math.first_child if fromBeginning else office_math.last_child
                is_line_break_found = OfficeMathUtil.does_node_start_or_end_with_line_break(
                    office_node, fromBeginning)
        # WORDSNET-16567 If a parent paragraph has a run with text inside,
        # then OfficeMath objects must be displayed in inline mode.
        elif node_type == NodeType.Run:
            is_line_break_found = OfficeMathUtil.does_run_start_or_end_with_line_break(node, fromBeginning)

        return is_line_break_found

    @staticmethod
    def does_run_start_or_end_with_line_break(node: Node, startsWith: bool) -> bool:
        run = node if isinstance(node, Run) else None
        if startsWith:
            return OfficeMathUtil.starts_with_line_break(run)
        return OfficeMathUtil.ends_with_line_break(run)

    @staticmethod
    def ends_with_line_break(run: Run) -> bool:
        return run is not None and len(run.text) > 0 and run.text[len(run.text) - 1] == LineBreakChar

    @staticmethod
    def ends_with_space(run: Run) -> bool:
        return run is not None and len(run.text) > 0 and run.text[len(run.text) - 1] == SpaceChar

    @staticmethod
    def get_index_for_office_math_check(officeMath: OfficeMath, isStartIndex: bool) -> int:
        index_math = officeMath.parent_paragraph.get_child_nodes(NodeType.Any, False).index_of(officeMath)
        if isStartIndex:
            index = 0
        else:
            index = officeMath.parent_paragraph.get_child_nodes(NodeType.Any, False).count
        checked_index = index_math + 1 if isStartIndex else index_math

        # Check, if the first (or last) child of the office math starts (or ends) with the line break char.
        if OfficeMathUtil.does_node_start_or_end_with_line_break(officeMath, isStartIndex):
            return checked_index

        if isStartIndex:
            neighbor_node = officeMath.previous_sibling
        else:
            neighbor_node = officeMath.next_sibling

        # Check, if the neighboring children of the paragraph contains the line break char.
        if OfficeMathUtil.does_node_start_or_end_with_line_break(neighbor_node, not isStartIndex):
            return checked_index

        return index

    def get_next_run(self) -> Run:
        sibling = self.__src_o_math.next_sibling
        return sibling if isinstance(sibling, Run) else None

    def get_previous_run(self) -> Run:
        sibling = self.__src_o_math.previous_sibling
        return sibling if isinstance(sibling, Run) else None

    def insert_line_break_run(self, dstOMath: OfficeMath, lineBreakRun: Run, isNextSibling: bool) -> None:
        if isNextSibling:
            dstOMath.append_child(lineBreakRun)
        else:
            self.__src_o_math.insert_previous(lineBreakRun)

    @staticmethod
    def is_inline(officeMath: OfficeMath) -> bool:
        top_level_math = officeMath.get_top_level_office_math()
        math_type = top_level_math.math_object_type
        # WORDSNET-16567 If a parent paragraph has a run with text inside,
        # then MathPara objects must be displayed in inline mode.
        # WORDSNET-19216 OMath object may be "not inline".
        if math_type == MathObjectType.OMathPara or math_type == MathObjectType.OMath:
            return OfficeMathUtil.is_office_math_in_line(top_level_math)
        return False

    @staticmethod
    def is_office_math_in_line(topLevelMath: OfficeMath) -> bool:
        if topLevelMath.is_converted_from_ruby or topLevelMath.parent_paragraph is None:
            return False

        # WORDSNET-26665 Formula in structured document tag should be rendered as "Inline".
        para = topLevelMath.get_ancestor(NodeType.Paragraph)

        if para is not None and para.parent_node is not None and \
                para.parent_node.node_type == NodeType.StructuredDocumentTag:
            return True

        # All elements before of after the line break char should be ignored.
        start_check = OfficeMathUtil.get_index_for_office_math_check(topLevelMath, True)
        end_check = OfficeMathUtil.get_index_for_office_math_check(topLevelMath, False)

        children = topLevelMath.parent_paragraph.get_child_nodes(NodeType.Any, False)
        for i in range(start_check, end_check):
            current_node = children[i]

            # If paragraph contains Shape, OfficeMath object is "inline".
            if is_drawing_object(current_node):
                return True

            run = current_node if isinstance(current_node, Run) else None

            # If paragraph contains Run, OfficeMath object is "inline".
            if run is not None and stringutil.has_chars(run.text):
                return True

        return False

    def process_display_o_math_siblings(self, dstOMath: OfficeMath, isNextSibling: bool) -> None:
        if isNextSibling:
            sibling_node = self.__src_o_math.next_sibling
        else:
            sibling_node = self.__src_o_math.previous_sibling

        if sibling_node is not None:
            sibling_node_type = sibling_node.node_type

            # MSW inserts line break only before nodes of these types.
            if (sibling_node_type == NodeType.Run or
                    sibling_node_type == NodeType.Shape or
                    sibling_node_type == NodeType.GroupShape):
                line_break_run = Run(self.__src_o_math.document, LineBreak)

                if sibling_node_type == NodeType.Run:
                    run = sibling_node

                    line_break_run = run.clone(False)
                    line_break_run.text = LineBreak

                    # Cut the first/last char (SpaceChar).
                    if OfficeMathUtil.starts_with_space(run) and isNextSibling:
                        OfficeMathUtil.trim_first_char(run)

                    if OfficeMathUtil.ends_with_space(run) and not isNextSibling:
                        OfficeMathUtil.trim_last_char(run)

                self.insert_line_break_run(dstOMath, line_break_run, isNextSibling)

    def process_inline_o_math_siblings(self) -> None:
        next_run = self.get_next_run()
        previous_run = self.get_previous_run()

        # If last child of the office math is run which ends with line break,
        # its line break has to be removed.
        last_child = self.__src_o_math.last_child
        if last_child.node_type == NodeType.Run:
            last_run = last_child

            if OfficeMathUtil.ends_with_line_break(last_run):
                OfficeMathUtil.trim_last_char(last_run)  # Remove line break.

            # MSW considers Office Math as inline when parent paragraph contains at least one run.
            # Create and add new empty run if required.
            new_run = Run(self.__src_o_math.document, Space)
            new_run.run_pr = clone(last_run.run_pr)

            if next_run is None or not OfficeMathUtil.starts_with_space(next_run):
                self.__src_o_math.insert_next(new_run)

        if previous_run is not None and OfficeMathUtil.ends_with_line_break(previous_run):
            OfficeMathUtil.trim_last_char(previous_run)  # Remove line break.

            if len(previous_run.text) == 0 and previous_run.previous_sibling.node_type == NodeType.Run:
                pre_previous_run = previous_run.previous_sibling

                # White space has to be added to the end of the last run
                # if previous run hasn't a white space at the end.
                if not OfficeMathUtil.ends_with_space(pre_previous_run):
                    previous_run.text = previous_run.text + Space  # Add white space.
            else:
                previous_run.text = previous_run.text + Space  # Add white space.

    @staticmethod
    def retrieve_equation_xml(shape: 'Shape') -> list[int]:

        # Note: for RTF format "EquationXML" attribute uses as flag (value type is string), not as XML container.
        # Additionally check "TestSaveWarningsForShapePr".
        value = shape.shape_pr[EquationXML]
        return value if isinstance(value, list) else None

    @staticmethod
    def starts_with_line_break(run: Run) -> bool:
        return run is not None and len(run.text) > 0 and run.text[0] == LineBreakChar

    @staticmethod
    def starts_with_space(run: Run) -> bool:
        return run is not None and len(run.text) > 0 and run.text[0] == SpaceChar

    @staticmethod
    def trim_first_char(run: Run) -> None:
        if run is not None and len(run.text) > 0:
            # C# drops one UTF-16 code unit; work on the units so that a surrogate pair is split as C# splits it.
            units = run.text.encode("utf-16-le", "surrogatepass")
            run.text = units[2:].decode("utf-16-le", "surrogatepass")

    @staticmethod
    def trim_last_char(run: Run) -> None:
        if run is not None and len(run.text) > 0:
            # C# drops one UTF-16 code unit; work on the units so that a surrogate pair is split as C# splits it.
            units = run.text.encode("utf-16-le", "surrogatepass")
            run.text = units[:-2].decode("utf-16-le", "surrogatepass")
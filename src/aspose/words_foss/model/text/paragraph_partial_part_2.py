from __future__ import annotations
from typing import overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.run import Run
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.drawing.hslcolor import HSLColor
    from aspose.words_foss.model.formatting.charactercategory import CharacterCategory
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text.joinrunsoptions import JoinRunsOptions
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    HSLColor = _lazy_import(globals(), 'HSLColor', 'aspose.foundation.drawing.hslcolor', 'HSLColor')
    CharacterCategory = _lazy_import(globals(), 'CharacterCategory', 'aspose.words_foss.model.formatting.charactercategory', 'CharacterCategory')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')


class Paragraph_partial_part_2:
    @overload
    def append_field(self, fieldType: FieldType, updateField: bool, /) -> 'Field': ...
    @overload
    def append_field(self, fieldCode: str, /) -> 'Field': ...
    @overload
    def append_field(self, fieldCode: str, fieldValue: str, /) -> 'Field': ...
    def append_field(self, fieldType: FieldType | str, updateField: bool | str = ..., /) -> 'Field':
        if updateField is ...:
            return self.insert_field(fieldType, None, True)
        return self.insert_field(fieldType, updateField, None, True)

    @property
    def first_run(self) -> Run:
        return self.get_child(NodeType.Run, 0, False)

    @staticmethod
    def flush_joined_runs_text(run: Run, sb: StringBuilder) -> None:
        if run is not None and sb.length != 0:
            run.text = sb.to_string()
            sb.length = 0

    @property
    def has_list_label(self) -> bool:
        return self.is_list_item_original and self.list_label.has_chars

    @property
    def has_list_label_final(self) -> bool:
        return self.is_list_item_final and self.list_label.has_chars_final

    @property
    def has_non_whitespace_children(self) -> bool:
        child_node = self.first_child
        while child_node is not None:
            if nodeutil.is_non_whitespace(child_node):
                return True
            child_node = child_node.next_sibling
        return False

    @staticmethod
    def ignore_in_ignore_insignificant(attr: int, containsOnlyWhitespaces: bool, valA: object, valB: object, val1: str, val2: str) -> bool:
        if containsOnlyWhitespaces and arrayutil.contains(Run.KeysToIgnoreInComparisonOnJoinInsignificantSpacing, attr):
            return True

        if attr == fontattr.Size or attr == fontattr.SizeBi:
            size_a = int(valA)
            size_b = int(valB)
            return abs(size_b - size_a) < 4

        if attr == fontattr.Color or attr == fontattr.HighlightColor or attr == fontattr.UnderlineColor:
            color_a = valA
            color_b = valB
            if (color_a.is_empty and not color_b.is_empty) or (not color_a.is_empty and color_b.is_empty):
                return False
            return HSLColor.color_diff(color_a.to_argb(), color_b.to_argb()) < 0.04

        if attr == fontattr.Spacing:
            spacing_a = int(valA)
            spacing_b = int(valB)
            return abs(spacing_b - spacing_a) < 12

        if attr == fontattr.NoProofing:
            return True

        return False

    @staticmethod
    def ignore_in_ignore_redundant(attr: int, charCategory: CharacterCategory, runContainsOnlyWhitespaces: bool) -> bool:
        if runContainsOnlyWhitespaces and arrayutil.contains(Run.KeysToIgnoreInComparisonOnJoinIgnoreRedundantSpacing, attr):
            return True

        if not arrayutil.contains(Run.KeysToIgnoreInComparisonOnJoinIgnoreRedundant, attr):
            return False

        if charCategory == CharacterCategory.Other:
            return not arrayutil.contains(Run.KeysToConsiderOnJoinIgnoreRedundantOther, attr)
        if charCategory == CharacterCategory.FarEast:
            return not arrayutil.contains(Run.KeysToConsiderOnJoinIgnoreRedundantFarEast, attr)
        if charCategory == CharacterCategory.ComplexScript:
            return not arrayutil.contains(Run.KeysToConsiderOnJoinIgnoreRedundantComplexScript, attr)

        return not arrayutil.contains(Run.KeysToConsiderOnJoinIgnoreRedundantAscii, attr)

    @staticmethod
    def ignore_in_ignore_spacing(attr: int, containsOnlyWhitespaces: bool) -> bool:
        if containsOnlyWhitespaces:
            return arrayutil.contains(Run.KeysToIgnoreInComparisonOnJoinIgnoreSpacing, attr)
        return attr == fontattr.Spacing

    @overload
    def insert_field(self, fieldType: FieldType, updateField: bool, refNode: Node, isAfter: bool, /) -> 'Field': ...
    @overload
    def insert_field(self, fieldCode: str, refNode: Node, isAfter: bool, /) -> 'Field': ...
    @overload
    def insert_field(self, fieldCode: str, fieldValue: str, refNode: Node, isAfter: bool, /) -> 'Field': ...
    def insert_field(self, fieldType: FieldType | str, updateField: bool | Node | str, refNode: Node | bool, isAfter: bool = ..., /) -> 'Field':
        from aspose.words_foss.model.fields import fieldappender

        if isAfter is ...:
            # InsertField(fieldCode, refNode, isAfter)
            return fieldappender.insert_field(fieldType, self.get_run_pr(updateField), self, updateField, refNode)
        # InsertField(fieldType, updateField, refNode, isAfter) or
        # InsertField(fieldCode, fieldValue, refNode, isAfter)
        return fieldappender.insert_field(fieldType, updateField, self.get_run_pr(refNode), self, refNode, isAfter)

    @property
    def is_empty_or_contains_only_cross_annotation(self) -> bool:
        for node in self.get_child_nodes(NodeType.Any, False):
            if not nodeutil.is_cross_structure_annotation(node):
                return False
        return True

    @property
    def is_list_item(self) -> bool:
        return self.is_list_item_original

    @staticmethod
    def join_runs_specific_parent(parent: CompositeNode, sb: StringBuilder, options: JoinRunsOptions) -> int:

        join_count = 0
        prev_run = None

        expand_flags = RunPrExpandFlags.DocumentDefaults | RunPrExpandFlags.GlobalDefaults
        prev_run_pr_exp = None

        cur_node = parent.first_child
        while cur_node is not None:
            if cur_node.node_type == NodeType.Run:
                cur_run = cur_node

                if prev_run is not None:
                    cur_run_pr_exp = cur_run.get_expanded_run_pr(expand_flags)
                    if prev_run_pr_exp is None:
                        prev_run_pr_exp = prev_run.get_expanded_run_pr(expand_flags)

                    join_run = Paragraph_partial_part_2.peek_join_run(cur_run, prev_run, cur_run_pr_exp, prev_run_pr_exp, options)
                    if join_run is not None:
                        if sb.length == 0:
                            sb.append(prev_run.text)
                        sb.append(cur_run.text)

                        if join_run is prev_run:
                            prev_run = cur_run
                            cur_run = join_run
                            cur_node = join_run

                        join_count += 1

                        parent.remove_child(prev_run)
                    else:
                        Paragraph_partial_part_2.flush_joined_runs_text(prev_run, sb)
                        prev_run_pr_exp = None

                prev_run = cur_run
            else:
                Paragraph_partial_part_2.flush_joined_runs_text(prev_run, sb)
                prev_run = None
                prev_run_pr_exp = None

            # WORDSNET-20358 Join runs within StructuredDocumentTag.
            if cur_node.node_type == NodeType.StructuredDocumentTag:
                Paragraph_partial_part_2.join_runs_specific_parent(cur_node, sb, options)

            cur_node = cur_node.next_sibling

        Paragraph_partial_part_2.flush_joined_runs_text(prev_run, sb)

        return join_count

    @overload
    def join_runs_with_same_formatting(self) -> int: ...
    @overload
    def join_runs_with_same_formatting(self, options: JoinRunsOptions, /) -> int: ...
    @overload
    def join_runs_with_same_formatting(self, sb: StringBuilder, options: JoinRunsOptions, /) -> int: ...
    def join_runs_with_same_formatting(self, options: JoinRunsOptions | StringBuilder = ..., options_2: JoinRunsOptions = ..., /) -> int:
        if options is ...:
            return Paragraph_partial_part_2.join_runs_specific_parent(self, StringBuilder(), None)
        if options_2 is ...:
            return Paragraph_partial_part_2.join_runs_specific_parent(self, StringBuilder(), options)
        return Paragraph_partial_part_2.join_runs_specific_parent(self, options, options_2)

    @property
    def list_label(self) -> 'ListLabel':
        from aspose.words_foss.model.lists.listlabel import ListLabel

        if self._Paragraph__list_label is None:
            self._Paragraph__list_label = ListLabel(self)
        return self._Paragraph__list_label

    @staticmethod
    def peek_join_run(runA: Run, runB: Run, runPrExpA: RunPr, runPrExpB: RunPr, options: JoinRunsOptions) -> Run:
        result = None

        if RunPr.is_same_formatting(runPrExpA, runPrExpB):
            return runA

        if options is None:
            return None

        run_a_contains_only_whitespaces = stringutil.contains_only_whitespaces(runA.text)
        run_b_contains_only_whitespaces = stringutil.contains_only_whitespaces(runB.text)
        char_category_a = runA.font.get_character_category()
        char_category_b = runB.font.get_character_category()

        keys_to_ignore = []

        for attr in Run.KeysToIgnoreInComparisonOnJoinAll:
            if options.ignore_spacing:
                if Paragraph_partial_part_2.ignore_in_ignore_spacing(attr, run_a_contains_only_whitespaces or run_b_contains_only_whitespaces):
                    keys_to_ignore.append(attr)
                    continue

            if options.ignore_redundant:
                if (Paragraph_partial_part_2.ignore_in_ignore_redundant(attr, char_category_a, run_a_contains_only_whitespaces)
                        and Paragraph_partial_part_2.ignore_in_ignore_redundant(attr, char_category_b, run_b_contains_only_whitespaces)):
                    keys_to_ignore.append(attr)
                    continue

            if options.ignore_insignificant:
                if Paragraph_partial_part_2.ignore_in_ignore_insignificant(
                        attr,
                        run_a_contains_only_whitespaces or run_b_contains_only_whitespaces,
                        runA.run_pr.fetch_attr(attr),
                        runB.run_pr.fetch_attr(attr),
                        runA.text,
                        runB.text):
                    keys_to_ignore.append(attr)
                    continue

        if RunPr.is_same_formatting(runPrExpA, runPrExpB, keys_to_ignore):
            result = runA if not stringutil.contains_only_whitespaces(runA.text) else runB

        return result

    @property
    def is_list_item_final_placeholder(self) -> bool:
        return self.is_list_item_final


from inspect import getattr_static as _static

Paragraph_partial_part_2.append_field = _api.keywords(_static(Paragraph_partial_part_2, 'append_field'), False, [['fieldType', 'updateField'], ['fieldCode'], ['fieldCode', 'fieldValue']])
Paragraph_partial_part_2.insert_field = _api.keywords(_static(Paragraph_partial_part_2, 'insert_field'), False, [['fieldType', 'updateField', 'refNode', 'isAfter'], ['fieldCode', 'refNode', 'isAfter'], ['fieldCode', 'fieldValue', 'refNode', 'isAfter']])
Paragraph_partial_part_2.join_runs_with_same_formatting = _api.keywords(_static(Paragraph_partial_part_2, 'join_runs_with_same_formatting'), False, [[], ['options'], ['sb', 'options']])

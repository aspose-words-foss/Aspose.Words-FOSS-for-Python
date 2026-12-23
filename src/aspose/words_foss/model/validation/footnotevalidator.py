from __future__ import annotations
import collections

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import controlchar
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
    from aspose.words_foss.model.sections.storytype import StoryType
    from aspose.words_foss.model.sections.storytypestack import StoryTypeStack
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    FootnoteType = _lazy_import(globals(), 'FootnoteType', 'aspose.words_foss.model.footnotes.footnotetype', 'FootnoteType')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')
    StoryType = _lazy_import(globals(), 'StoryType', 'aspose.words_foss.model.sections.storytype', 'StoryType')


class FootnoteValidator:
    def __init__(self) -> None:
        self.__missed_custom_mark_footnotes: collections.deque['Footnote'] = collections.deque()

    @staticmethod
    def collect_run_text_with_same_formatting(run: Run) -> str:
        expand_flags = RunPrExpandFlags.DocumentDefaults | RunPrExpandFlags.GlobalDefaults

        cur_node = run.next_sibling
        run_pr_exp = None
        sb = None

        while cur_node is not None:
            if cur_node.node_type != NodeType.Run:
                break

            cur_run = cur_node

            cur_run_pr_exp = cur_run.get_expanded_run_pr(expand_flags)
            if run_pr_exp is None:
                run_pr_exp = run.get_expanded_run_pr(expand_flags)

            if not RunPr.is_same_formatting(cur_run_pr_exp, run_pr_exp):
                break

            if sb is None:
                sb = StringBuilder(run.text)

            sb.append(cur_run.text)

            cur_node = cur_node.next_sibling

            cur_run.remove()

        run.remove()

        return sb.to_string() if sb is not None else run.text

    @staticmethod
    def is_auto_footnote(footnote: 'Footnote') -> bool:
        if footnote.footnote_type == FootnoteType.Endnote:
            return False

        for special_char in footnote.get_child_nodes(NodeType.SpecialChar, True):
            if special_char.char == controlchar.FootnoteRefChar:
                return True

        return False

    def move_and_join_footnotes(self, run: Run) -> 'Footnote':
        result = None

        while True:
            if len(self.__missed_custom_mark_footnotes) == 0:
                return result

            footnote = self.__missed_custom_mark_footnotes[0]

            if footnote.parent_node is run.parent_node:
                return result

            if result is not None:
                result.is_auto = False
                result.insert_after(footnote.first_child, None, None)
                footnote.remove()
            else:
                run.insert_previous(footnote)
                footnote.is_auto = self.is_auto_footnote(footnote)
                footnote.run_pr = attrcollectionextension.clone(run.run_pr)
                result = footnote

            self.__missed_custom_mark_footnotes.popleft()

    def visit_footnote(self, footnote: 'Footnote') -> None:
        if footnote.reference_mark or footnote.is_auto:
            return

        self.__missed_custom_mark_footnotes.append(footnote)

    def visit_run(self, run: Run, storyTypeStack: StoryTypeStack) -> None:
        if run.is_removed:
            return

        if storyTypeStack.current != StoryType.MainText:
            return

        footnote = self.move_and_join_footnotes(run)
        if footnote is None:
            return

        if not footnote.is_auto:
            footnote.reference_mark = self.collect_run_text_with_same_formatting(run)
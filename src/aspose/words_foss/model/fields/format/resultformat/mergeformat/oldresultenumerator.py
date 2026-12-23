from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.fields.format.resultformat.mergeformat.resultenumerator import ResultEnumerator

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.text.runpr import RunPr


class OldResultEnumerator(ResultEnumerator):
    def __init__(self, resultNodes: list[Node], startParagraph: Paragraph) -> None:
        self.__run_pr: RunPr = None
        self.__next_run_pr: RunPr = None
        self.__is_suspended: bool = False
        super().__init__(resultNodes, startParagraph)

    def apply_next(self) -> None:
        self.run_pr = self.__next_run_pr
        self.__next_run_pr = None

    @property
    def is_suspended(self) -> bool:
        return self.__is_suspended

    def move_next(self) -> bool:
        if self.__is_suspended:
            self.run_pr = None
            return True
        return super().move_next()

    def on_char(self, c: str) -> None:
        if self.run_pr is None:
            self.run_pr = self.next_run.run_pr

    def on_next_char(self, c: str) -> None:
        self.__next_run_pr = self.next_run.run_pr

    def on_next_node(self) -> None:
        if self.is_next_node_paragraph or self.is_next_node_table:
            self.__next_run_pr = (
                self.current_paragraph.paragraph_break_run_pr
                if self.current_paragraph is not None
                else None
            )

    @property
    def run_pr(self) -> RunPr:
        return self.__run_pr

    @run_pr.setter
    def run_pr(self, value: RunPr) -> None:
        self.__run_pr = value

    def suspend(self) -> None:
        self.__is_suspended = True

    def unsuspend(self) -> None:
        self.__is_suspended = False
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition
else:
    DocumentPosition = _lazy_import(globals(), 'DocumentPosition', 'aspose.words_foss.model.nodes.navigation.documentposition', 'DocumentPosition')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.paragraph import Paragraph


class FieldParagraphFinder(ABC):
    @abstractmethod
    def confirm_paragraph(self, candidateParagraph: Paragraph) -> Paragraph:
        raise NotImplementedError

    def confirm_paragraph_node(self, candidateNode: Node) -> Paragraph:
        if candidateNode is None or candidateNode.node_type != NodeType.Paragraph:
            return None

        return self.confirm_paragraph(candidateNode)

    def find_paragraph(self, startNode: Node, isForward: bool, includeStart: bool) -> Paragraph:
        position = (
            DocumentPosition.create_position_after(startNode)
            if (bool(isForward) ^ bool(includeStart))
            else DocumentPosition.create_position_before(startNode)
        )

        # We should skip the first move if the start node should be included to the search.
        skipMove = includeStart

        while skipMove or position.move(None, isForward, True, True, False, True):
            paragraph = self.confirm_paragraph_node(position.node)
            if paragraph is not None:
                return paragraph

            skipMove = False

        return None

    def find_paragraph_header_footer(self, field: Field) -> Paragraph:
        # Ensure that the field's update is initiated by layout. Otherwise, we could not use the display context.

        # 1. Scan pages backward from the field's page to the first page.
        paragraph = field.updater.display_context.find_paragraph(field.start, self)

        if paragraph is None:
            self.on_all_pages_scanned()

            # 2. Nothing has been found before the field, so we need to search for a paragraph after it.
            #    Scan the document forward starting from the field's section not to bother layout once again.
            parentSection = field.start.get_ancestor(NodeType.Section)
            paragraph = self.find_paragraph(parentSection, True, True)

        return paragraph

    @property
    @abstractmethod
    def is_forward_page_scan(self) -> bool:
        raise NotImplementedError

    def need_cache_page_scan_result(self, paragraph: Paragraph) -> bool:
        return False

    def notify_page_scanned(self) -> None:
        self.on_page_scanned()

    def on_all_pages_scanned(self) -> None:
        # Do nothing.
        pass

    def on_page_scanned(self) -> None:
        # Do nothing.
        pass
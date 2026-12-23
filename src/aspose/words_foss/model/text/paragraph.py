from __future__ import annotations

from typing import overload

from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.nodes.compositenode import CompositeNode
from aspose.words_foss.model.formatting.iparaattrsource import IParaAttrSource
from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
from aspose.words_foss.model.revisions.itrackablenode import ITrackableNode
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph_partial_part_1 import Paragraph_partial_part_1
from aspose.words_foss.model.text.paragraph_partial_part_2 import Paragraph_partial_part_2
from aspose.words_foss.model.text.paragraph_partial_part_3 import Paragraph_partial_part_3
from aspose.words_foss.model.text.paragraph_partial_part_4 import Paragraph_partial_part_4
from aspose.words_foss.model.text.paragraph_partial_part_5 import Paragraph_partial_part_5
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.sections.story import Story
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.text.frameformat import FrameFormat
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.paragraphformat import ParagraphFormat
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runcollection import RunCollection
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.drawing.shapetype import ShapeType
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FrameFormat = _lazy_import(globals(), 'FrameFormat', 'aspose.words_foss.model.text.frameformat', 'FrameFormat')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    ParagraphFormat = _lazy_import(globals(), 'ParagraphFormat', 'aspose.words_foss.model.text.paragraphformat', 'ParagraphFormat')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')
    RunCollection = _lazy_import(globals(), 'RunCollection', 'aspose.words_foss.model.text.runcollection', 'RunCollection')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')


class Paragraph(
    Paragraph_partial_part_1,
    Paragraph_partial_part_2,
    Paragraph_partial_part_3,
    Paragraph_partial_part_4,
    Paragraph_partial_part_5,
    CompositeNode,
    IParaAttrSource,
    IRunAttrSource,
    ITrackableNode,
):

    @overload
    def __init__(self, doc: DocumentBase, /) -> None: ...
    @overload
    def __init__(self, doc: DocumentBase, paraPr: ParaPr, runPr: RunPr, /) -> None: ...
    def __init__(self, doc: DocumentBase, paraPr: ParaPr = ..., runPr: RunPr = ..., /) -> None:
        if paraPr is ...:
            paraPr = ParaPr()
        if runPr is ...:
            runPr = RunPr()
        self.__para_pr: ParaPr = None
        self.__paragraph_break_run_pr: RunPr = None
        self.__paragraph_format: ParagraphFormat = None
        self.__frame_format: FrameFormat = None
        self.__list_format: 'ListFormat' = None
        self.__list_label: 'ListLabel' = None
        self.__runs: RunCollection = None
        self.__para_id: int = 0
        self.__text_id: int = 0
        CompositeNode.__init__(self, doc)
        # RK I had nasty problems with importers creating paragraphs with null properties
        # and forgetting to initialize them when reading some corrupted documents.
        # Now it is disallowed to create paragraphs with null properties.
        self.__para_pr = paraPr
        self.__paragraph_break_run_pr = runPr

    def can_insert(self, newChild: Node) -> bool:
        from aspose.words_foss.model.drawing.shape import Shape

        # WORDSNET-22783, 23418. Not allowing textboxes and line shapes to be child to textboxes.
        child_shape = newChild if isinstance(newChild, Shape) else None
        if child_shape is not None and (child_shape.is_text_box or child_shape.shape_type == ShapeType.Line):
            parent_shape = self.get_ancestor(NodeType.Shape)
            if parent_shape is not None and parent_shape.is_text_box:
                return False

        return nodeutil.is_inline_level_node(newChild)

    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener = ..., /) -> Node:
        if cloningListener is ...:
            return Node.clone(self, isCloneChildren)

        lhs = CompositeNode.clone(self, isCloneChildren, cloningListener)

        para_pr = attrcollectionextension.clone(self.__para_pr)
        lhs.__para_pr = para_pr

        paragraph_break_run_pr = attrcollectionextension.clone(self.__paragraph_break_run_pr)
        lhs.__paragraph_break_run_pr = paragraph_break_run_pr

        # Don't clone these because created on demand.
        lhs.__paragraph_format = None
        lhs.__frame_format = None
        lhs.__list_format = None
        lhs.__list_label = None
        lhs.__runs = None

        return lhs

    @property
    def frame_format(self) -> FrameFormat:
        if self.__frame_format is None:
            self.__frame_format = FrameFormat(self)
        return self.__frame_format

    def get_run_pr(self, refNode: Node) -> RunPr:
        if refNode is None:
            if self.runs.count > 0:
                return self.runs[self.runs.count - 1].run_pr
        else:
            if isinstance(refNode, Run) and refNode.parent_node is self:
                return refNode.run_pr

        return self.paragraph_break_run_pr

    def get_text(self) -> str:
        # RK Although resharper says this is redundant method override, I want to keep it here
        # by design. It has customized API documentation comment that applies to paragraph's GetText.
        return CompositeNode.get_text(self)

    @property
    def is_section_break_paragraph(self) -> bool:
        if self.next_non_annotation_sibling is not None:
            return False

        if self.parent_node.node_type != NodeType.Body:
            return False

        if self.parent_section.is_last_child:
            return False

        return True

    @property
    def para_id(self) -> int:
        return self.__para_id

    @para_id.setter
    def para_id(self, value: int) -> None:
        self.__para_id = value

    @property
    def para_pr(self) -> ParaPr:
        return self.__para_pr

    @para_pr.setter
    def para_pr(self, value: ParaPr) -> None:
        self.__para_pr = value

    @property
    def paragraph_break_run_pr(self) -> RunPr:
        return self.__paragraph_break_run_pr

    @paragraph_break_run_pr.setter
    def paragraph_break_run_pr(self, value: RunPr) -> None:
        self.__paragraph_break_run_pr = value

    @property
    def paragraph_format(self) -> ParagraphFormat:
        if self.__paragraph_format is None:
            self.__paragraph_format = ParagraphFormat(self, self.document.styles)
        return self.__paragraph_format

    @property
    def parent_cell(self) -> Cell:
        cell = self.first_non_markup_parent_node
        return cell if isinstance(cell, Cell) else None

    @property
    def parent_row(self) -> 'Row':
        # WORDSNET-11447 IsInCell is true, but ParentCell is null when its child is cloned.
        cell = self.parent_cell
        return cell.parent_row if cell is not None else None

    @property
    def parent_section(self) -> 'Section':
        return self.get_ancestor(NodeType.Section)

    @property
    def parent_story(self) -> Story:
        return self.get_ancestor(Story)

    @property
    def parent_table(self) -> 'Table':
        # WORDSNET-11447 IsInCell is true, but ParentRow is null when its child is cloned.
        row = self.parent_row
        return row.parent_table if row is not None else None

    @property
    def runs(self) -> RunCollection:
        if self.__runs is None:
            self.__runs = RunCollection(self)
        return self.__runs

    @property
    def text_id(self) -> int:
        return self.__text_id

    @text_id.setter
    def text_id(self, value: int) -> None:
        self.__text_id = value

    @overload
    def to_string(self) -> str: ...
    @overload
    def to_string(self, saveFormat: SaveFormat, /) -> str: ...
    @overload
    def to_string(self, saveOptions: SaveOptions, /) -> str: ...
    def to_string(self, saveFormat: SaveFormat | SaveOptions = ..., /) -> str:
        if saveFormat is not ...:
            return Node.to_string(self, saveFormat)
        return "{} {}".format(
            Node.to_string(self),
            stringutil.ellipsisize(self.get_text().rstrip(controlchar.ParagraphBreakChar), 50),
        )

    def __str__(self) -> str:
        return self.to_string()

    def update_from_units(self) -> None:
        from aspose.words_foss.model.validation.unitconverter import UnitConverter

        # Do not update if paragraph outside document section.
        if self.document is None or self.parent_section is None or self.document.node_type != NodeType.Document:
            return

        converter = UnitConverter()
        converter.visit_document_start(self.document)
        # WORDSNET-26551 Update from units depending on story type.
        if self.parent_story.node_type == NodeType.Body:
            converter.visit_body_start(self.parent_story)
        else:
            converter.visit_header_footer_start(self.parent_story)
        converter.visit_paragraph_start(self)


from inspect import getattr_static as _static

Paragraph.__init__ = _api.keywords(_static(Paragraph, '__init__'), False, [['doc'], ['doc', 'paraPr', 'runPr']])
Paragraph.clone = _api.keywords(_static(Paragraph, 'clone'), False, [['isCloneChildren', 'cloningListener'], ['isCloneChildren']])
Paragraph.to_string = _api.keywords(_static(Paragraph, 'to_string'), False, [[], ['saveFormat'], ['saveOptions']])

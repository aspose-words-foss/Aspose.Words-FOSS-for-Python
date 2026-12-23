from __future__ import annotations

from typing import overload


from aspose.words_foss.model.formatting.attrcollectionextension import clone
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.document.documentbuilder_partial_part_1 import DocumentBuilder_partial_part_1
from aspose.words_foss.model.document.documentbuilder_partial_part_2 import DocumentBuilder_partial_part_2
from aspose.words_foss.model.document.documentbuilder_partial_part_3 import DocumentBuilder_partial_part_3
from aspose.words_foss.model.document.documentbuilder_partial_part_4 import DocumentBuilder_partial_part_4
from aspose.words_foss.model.document.documentbuilder_partial_part_5 import DocumentBuilder_partial_part_5
from aspose.words_foss.model.document.documentbuilder_partial_part_6 import DocumentBuilder_partial_part_6
from aspose.words_foss.model.document.documentbuilder_partial_part_7 import DocumentBuilder_partial_part_7
from aspose.words_foss.model.document.documentbuilder_partial_part_8 import DocumentBuilder_partial_part_8
from aspose.words_foss.model.document.documentbuilder_partial_part_9 import DocumentBuilder_partial_part_9
from aspose.words_foss.model.document.documentbuilder_partial_part_10 import DocumentBuilder_partial_part_10
from aspose.words_foss.model.document.documentbuilder_partial_part_11 import DocumentBuilder_partial_part_11
from aspose.words_foss.model.document.documentbuilder_partial_part_12 import DocumentBuilder_partial_part_12
from aspose.words_foss.model.formatting.iparaattrsource import IParaAttrSource
from aspose.words_foss.model.formatting.icellattrsource import ICellAttrSource
from aspose.words_foss.model.formatting.irowattrsource import IRowAttrSource
from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.tables.cellpr import CellPr
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.document.documentbuilderoptions import DocumentBuilderOptions
    from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition
    from aspose.words_foss.model.sections.headerfooter import HeaderFooter
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.nodes.nodeutil import find_next_paragraph
    from aspose.words_foss.model.nodes.nodeutil import is_cross_structure_annotation
    from aspose.words_foss.model.document.paragraphbreakcharreplacement import ParagraphBreakCharReplacement
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.sections.story import Story
    from aspose.words_foss.model.sections.storytype import StoryType
    from aspose.words_foss.model.tables.tablepr import TablePr
    from aspose.words_foss.model.document.wordutil import story_type_to_header_footer_type
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    CellPr = _lazy_import(globals(), 'CellPr', 'aspose.words_foss.model.tables.cellpr', 'CellPr')
    DocumentBuilderOptions = _lazy_import(globals(), 'DocumentBuilderOptions', 'aspose.words_foss.model.document.documentbuilderoptions', 'DocumentBuilderOptions')
    DocumentPosition = _lazy_import(globals(), 'DocumentPosition', 'aspose.words_foss.model.nodes.navigation.documentposition', 'DocumentPosition')
    HeaderFooter = _lazy_import(globals(), 'HeaderFooter', 'aspose.words_foss.model.sections.headerfooter', 'HeaderFooter')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')
    find_next_paragraph = _lazy_import(globals(), 'find_next_paragraph', 'aspose.words_foss.model.nodes.nodeutil', 'find_next_paragraph')
    is_cross_structure_annotation = _lazy_import(globals(), 'is_cross_structure_annotation', 'aspose.words_foss.model.nodes.nodeutil', 'is_cross_structure_annotation')
    ParagraphBreakCharReplacement = _lazy_import(globals(), 'ParagraphBreakCharReplacement', 'aspose.words_foss.model.document.paragraphbreakcharreplacement', 'ParagraphBreakCharReplacement')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    Story = _lazy_import(globals(), 'Story', 'aspose.words_foss.model.sections.story', 'Story')
    StoryType = _lazy_import(globals(), 'StoryType', 'aspose.words_foss.model.sections.storytype', 'StoryType')
    TablePr = _lazy_import(globals(), 'TablePr', 'aspose.words_foss.model.tables.tablepr', 'TablePr')
    story_type_to_header_footer_type = _lazy_import(globals(), 'story_type_to_header_footer_type', 'aspose.words_foss.model.document.wordutil', 'story_type_to_header_footer_type')


class DocumentBuilder(DocumentBuilder_partial_part_1, DocumentBuilder_partial_part_2, DocumentBuilder_partial_part_3, DocumentBuilder_partial_part_4, DocumentBuilder_partial_part_5, DocumentBuilder_partial_part_6, DocumentBuilder_partial_part_7, DocumentBuilder_partial_part_8, DocumentBuilder_partial_part_9, DocumentBuilder_partial_part_10, DocumentBuilder_partial_part_11, DocumentBuilder_partial_part_12, IRunAttrSource, IParaAttrSource, IRowAttrSource, ICellAttrSource):
    __uninitialized: int = -1

    class FontPr:
        def __init__(self, runPr: RunPr, paraBreakRunPr: RunPr) -> None:
            self.__run_pr = runPr
            self.__para_break_run_pr = paraBreakRunPr

        @property
        def para_break_run_pr(self) -> RunPr:
            return self.__para_break_run_pr

        @property
        def run_pr(self) -> RunPr:
            return self.__run_pr

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, options: DocumentBuilderOptions, /) -> None: ...
    @overload
    def __init__(self, doc: Document, /) -> None: ...
    @overload
    def __init__(self, doc: Document, options: DocumentBuilderOptions, /) -> None: ...
    def __init__(self, options: DocumentBuilderOptions | Document = ..., options_2: DocumentBuilderOptions = ..., /) -> None:
        if isinstance(options, Document):
            document = options
            builder_options = DocumentBuilderOptions() if options_2 is ... else options_2
        else:
            document = Document()
            builder_options = DocumentBuilderOptions() if options is ... else options
        self.__doc = None
        self.__cursor = None
        self.__cursor_parent_backup = None
        self.__run_pr = None
        self.__font = None
        self.__run_pr_stack = None
        self.__para_pr_stack = None
        self.__font_prs = None
        self.__table_pr = TablePr.create_ms_word_looking()
        self.__cell_pr = CellPr()
        self.__para_pr = None
        self.__row_format = None
        self.__cell_format = None
        self.__paragraph_format = None
        self.__table_builders = None
        self.__paragraph_break_char_replacement = ParagraphBreakCharReplacement.Paragraph
        self.__last_editable_range_id = self.__uninitialized
        self.__char_offset = 0
        self.__is_at_end_of_structured_document_tag = False
        self.document = document
        self.__document_builder_options = builder_options

    def attach_font_to_inline(self) -> bool:
        cur_node = self.cursor
        if not isinstance(cur_node, Inline):
            while cur_node is not None and not isinstance(cur_node, Inline):
                cur_node = cur_node.previous_sibling
            if cur_node is None and self.cursor.parent_node.node_type == NodeType.StructuredDocumentTag:
                self.set_font(self.cursor.parent_node.contents_run_pr, True)
                return True
        if cur_node is None:
            cur_node = self.cursor
            while cur_node is not None and not isinstance(cur_node, Inline):
                cur_node = cur_node.next_sibling
        if cur_node is not None:
            inline_node = cur_node
            self.set_font(inline_node.run_pr, True)
            return True
        return False

    def attach_font_to_paragraph(self) -> None:
        self.set_font(self.current_paragraph.paragraph_break_run_pr, True)

    @property
    def current_paragraph(self) -> Paragraph:
        if self.is_at_end_of_paragraph:
            return self.cursor
        return self.cursor.get_ancestor(NodeType.Paragraph)

    @property
    def cursor(self) -> Node:
        if self.__cursor is not None and self.__cursor.parent_node is None:
            cursor = self.__cursor_parent_backup
        else:
            cursor = self.__cursor
        if cursor is not None and cursor.node_level == NodeLevel.SectionStory:
            paragraph = cursor.first_paragraph
            if paragraph is None:
                cursor = cursor.get_ancestor(NodeType.Section).body.first_paragraph
            else:
                cursor = paragraph
        if cursor is None:
            cursor = self.document.first_section.body.first_paragraph
        self.__is_at_end_of_structured_document_tag = (
            self.__is_at_end_of_structured_document_tag
            and cursor is not None
            and cursor.node_type == NodeType.StructuredDocumentTag
        )
        return cursor

    @cursor.setter
    def cursor(self, value: Node) -> None:
        self.__cursor = value
        if self.__cursor is not None:
            self.__cursor_parent_backup = self.__cursor.parent_node
        self.__is_at_end_of_structured_document_tag = False

    @property
    def document(self) -> Document:
        return self.__doc

    @document.setter
    def document(self, value: Document) -> None:
        if value is None:
            raise ArgumentNullException()
        if value is self.__doc:
            return
        self.__doc = value
        self.cursor = None
        self.__run_pr = RunPr()
        self.__run_pr_stack = None
        self.__para_pr_stack = None
        self.__font = None
        self.__table_builders = []
        self.move_to_document_start()

    @property
    def is_at_end_of_paragraph(self) -> bool:
        return self.cursor.node_type == NodeType.Paragraph

    @overload
    def move_to(self, sectionIdx: int, storyType: StoryType, paraIdx: int, charIdx: int, /) -> None: ...
    @overload
    def move_to(self, section: Section, storyType: StoryType, paraIdx: int, charIdx: int, /) -> None: ...
    @overload
    def move_to(self, story: Story, paraIdx: int, charIdx: int, /) -> None: ...
    @overload
    def move_to(self, para: Paragraph, charIdx: int, /) -> None: ...
    @overload
    def move_to(self, node: Node, /) -> None: ...
    @overload
    def move_to(self, compositeNode: CompositeNode, inline: Node, /) -> None: ...
    def move_to(self, sectionIdx: int | Section | Story | Paragraph | Node | CompositeNode, storyType: StoryType | int | Node = ..., paraIdx: int = ..., charIdx: int = ..., /) -> None:
        if storyType is ... or storyType is None or isinstance(storyType, Node):
            node = storyType if isinstance(storyType, Node) else sectionIdx
            if node is None:
                raise ArgumentNullException("node")
            if node.document is not self.document:
                raise ArgumentException("The node belongs to a different document.")
            if node.parent_node is None:
                raise ArgumentException("Parent cannot be null.")
            if node.node_type == NodeType.Paragraph or node.node_level == NodeLevel.Inline:
                self.cursor = node
            elif is_cross_structure_annotation(node):
                paragraph = find_next_paragraph(node)
                if paragraph is None:
                    raise InvalidOperationException("There is no paragraph next to the specified node.")
                self.cursor = paragraph.first_child if paragraph.has_child_nodes else paragraph
            elif node.is_composite and (node.node_level == NodeLevel.Block or node.node_level == NodeLevel.Cell):
                block_paragraph = node.get_child(NodeType.Paragraph, 0, True)
                if block_paragraph is None:
                    raise InvalidOperationException("The block level node doesn't contain paragraph.")
                self.cursor = block_paragraph
            else:
                raise InvalidOperationException("The node must be a block or an inline.")
            self.__char_offset = 0
            if self.is_at_end_of_paragraph:
                self.attach_font_to_paragraph()
            else:
                if not self.attach_font_to_inline():
                    self.attach_font_to_paragraph()
        elif isinstance(sectionIdx, int):
            self.__doc.ensure_minimum()
            section = self.__doc.get_child(NodeType.Section, sectionIdx, False)
            if section is None:
                raise ArgumentOutOfRangeException("sectionIdx")
            self.move_to(section, storyType, paraIdx, charIdx)
        elif isinstance(sectionIdx, Section):
            sectionIdx.ensure_minimum()
            if storyType == StoryType.MainText:
                story = sectionIdx.body
            else:
                header_footer_type = story_type_to_header_footer_type(storyType)
                story = sectionIdx.headers_footers[header_footer_type]
                if story is None:
                    story = sectionIdx.append_child(HeaderFooter(self.__doc, header_footer_type))
                if story.first_paragraph is None:
                    story.append_child(Paragraph(self.__doc))
            self.move_to(story, paraIdx, charIdx)
        elif isinstance(sectionIdx, Story):
            para = sectionIdx.get_child(NodeType.Paragraph, storyType, True)
            if para is None:
                raise ArgumentOutOfRangeException("paraIdx")
            self.move_to(para, paraIdx)
        elif isinstance(sectionIdx, Paragraph):
            self.move_to_char_index(sectionIdx, storyType)

    def move_to_char_index(self, node: CompositeNode, charIdx: int) -> None:
        if charIdx >= 0:
            self.move_to_char_index_forward(node, charIdx)
        else:
            self.move_to_char_index_backward(node, charIdx)

    def move_to_char_index_backward(self, node: CompositeNode, charIdx: int) -> None:
        position = DocumentPosition.create_position_after(node)
        while position.node is not node or not position.is_start:
            current_node = position.node
            if current_node.is_composite:
                text_length = len(current_node.get_end_text().encode("utf-16-le", "surrogatepass")) // 2
            else:
                text_length = current_node.get_text_length()
            charIdx += text_length
            if charIdx >= 0:
                self.move_to(current_node)
                self.__char_offset = charIdx
                return
            while position.move(None, False, True, True, False, True) and position.is_start and (position.node is not node):
                pass
        raise InvalidOperationException("The character index is too small.")

    def move_to_char_index_forward(self, node: CompositeNode, charIdx: int) -> None:
        position = DocumentPosition.create_position_before(node)
        current_node = None
        while current_node is not node:
            position.move(None, True, True, True, False, True)
            current_node = position.node
            if position.is_start and not (current_node.is_composite and current_node.node_level == NodeLevel.Inline and charIdx == 0):
                continue
            if current_node.is_composite:
                text_length = len(current_node.get_end_text().encode("utf-16-le", "surrogatepass")) // 2
            else:
                text_length = current_node.get_text_length()
            if not position.is_start and text_length == 0 and current_node.is_composite and current_node is not node:
                continue
            old_char_idx = charIdx
            charIdx -= text_length
            if old_char_idx == 0 or charIdx < 0:
                if not position.is_start and current_node is node and node.node_type == NodeType.StructuredDocumentTag:
                    self.move_to_structured_document_tag_end(node)
                else:
                    self.move_to(current_node)
                    self.__char_offset = old_char_idx
                return
        raise InvalidOperationException("The character index is too large.")

    def move_to_document_start(self) -> None:
        self.move_to(0, StoryType.MainText, 0, 0)

    def move_to_structured_document_tag_end(self, structuredDocumentTag: StructuredDocumentTag) -> None:
        self.cursor = structuredDocumentTag
        self.__is_at_end_of_structured_document_tag = True
        self.__char_offset = 0
        run_pr = structuredDocumentTag.contents_run_pr
        node_level = structuredDocumentTag.node_level
        if node_level == NodeLevel.Inline:
            inline_level_node = structuredDocumentTag.last_non_annotation_child
            while inline_level_node is not None and not isinstance(inline_level_node, Inline):
                inline_level_node = inline_level_node.previous_sibling
            if inline_level_node is not None:
                run_pr = inline_level_node.run_pr
        elif node_level == NodeLevel.Block:
            paragraph = structuredDocumentTag.get_child(NodeType.Paragraph, -1, True)
            if paragraph is not None:
                run_pr = paragraph.paragraph_break_run_pr
        else:
            return
        self.set_font(run_pr, True)

    def set_font(self, runPr: RunPr, isNeedClone: bool) -> None:
        self.__run_pr = clone(runPr) if isNeedClone else runPr


from inspect import getattr_static as _static

DocumentBuilder.__init__ = _api.keywords(_static(DocumentBuilder, '__init__'), False, [[], ['options'], ['doc'], ['doc', 'options']])
DocumentBuilder.move_to = _api.keywords(_static(DocumentBuilder, 'move_to'), False, [['sectionIdx', 'storyType', 'paraIdx', 'charIdx'], ['section', 'storyType', 'paraIdx', 'charIdx'], ['story', 'paraIdx', 'charIdx'], ['para', 'charIdx'], ['node'], ['compositeNode', 'inline']])

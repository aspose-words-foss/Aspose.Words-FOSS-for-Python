from __future__ import annotations

from typing import TYPE_CHECKING, cast, overload

from aspose.words_foss.model.sections.body import Body
from aspose.words_foss.model.nodes.compositenode import CompositeNode
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.sections.headerfooter import HeaderFooter
from aspose.words_foss.model.formatting.isectionattrsource import ISectionAttrSource
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.sections.section_partial_part_1 import Section_partial_part_1
from aspose.words_foss.model.sections.story import Story
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.nodes import emptynodecollection
    from aspose.words_foss.model.sections.headerfootercollection import HeaderFooterCollection
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.sections.pagesetup import PageSetup
    from aspose.words_foss.model.sections.sectpr import SectPr
    from aspose.words_foss.model.drawing.watermark.watermark import Watermark
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    emptynodecollection = _lazy_import(globals(), 'emptynodecollection', 'aspose.words_foss.model.nodes', 'emptynodecollection')
    HeaderFooterCollection = _lazy_import(globals(), 'HeaderFooterCollection', 'aspose.words_foss.model.sections.headerfootercollection', 'HeaderFooterCollection')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    PageSetup = _lazy_import(globals(), 'PageSetup', 'aspose.words_foss.model.sections.pagesetup', 'PageSetup')
    SectPr = _lazy_import(globals(), 'SectPr', 'aspose.words_foss.model.sections.sectpr', 'SectPr')
    Watermark = _lazy_import(globals(), 'Watermark', 'aspose.words_foss.model.drawing.watermark.watermark', 'Watermark')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.sections.headerfootertype import HeaderFooterType
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.drawing.shape import Shape
    from aspose.words_foss.model.sections.storytype import StoryType
    from aspose.words_foss.model.document.visitoraction import VisitorAction


class Section(Section_partial_part_1, CompositeNode, ISectionAttrSource):
    @overload
    def __init__(self, doc: DocumentBase, /) -> None: ...
    @overload
    def __init__(self, doc: DocumentBase, sectPr: SectPr, /) -> None: ...
    def __init__(self, doc: DocumentBase, sectPr: SectPr = ..., /) -> None:
        if sectPr is ...:
            sectPr = SectPr()
        CompositeNode.__init__(self, doc)
        self.__sect_pr: SectPr = sectPr
        self.__page_setup: PageSetup = None
        self.__headers_footers: HeaderFooterCollection = None

    def accept(self, visitor: DocumentVisitor) -> bool:
        return self.accept_core(visitor)

    def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_section_end(self)

    def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_section_start(self)

    def add_watermark_into_header(self, shape: Shape, headerType: HeaderFooterType, createHeader: bool) -> None:
        header = self.headers_footers[headerType]
        if header is None:
            if not createHeader:
                return
            header = HeaderFooter(self.document, headerType)
            self.headers_footers.add(header)

        # Word inserts a watermark to the first paragraph.
        if header.paragraphs.count == 0:
            header.append_child(Paragraph(self.document))

        shape_to_insert = shape.clone(True)
        # WORDSNET-23231 Update shape ids to avoid duplicates.
        shape_to_insert.id = shape_to_insert.document.get_next_shape_id()
        prefix = Watermark.ImageNamePrefix if shape_to_insert.has_image else Watermark.TextNamePrefix
        shape_to_insert.name = prefix + str(shape_to_insert.id)

        header.first_paragraph.append_child(shape_to_insert)

    @property
    def body(self) -> Body:
        return self.get_child(NodeType.Body, 0, False)

    def can_insert(self, newChild: Node) -> bool:
        node_type = newChild.node_type
        if node_type == NodeType.Body or node_type == NodeType.HeaderFooter:
            new_story_type = cast(Story, newChild).story_type
            return self.get_story(new_story_type) is None
        return False

    def clear_content(self) -> None:
        self.clear_headers_footers()
        self.body.remove_all_children()
        self.body.ensure_minimum()

    @overload
    def clear_headers_footers(self) -> None: ...
    @overload
    def clear_headers_footers(self, preserveWatermarks: bool, /) -> None: ...
    def clear_headers_footers(self, preserveWatermarks: bool = ..., /) -> None:
        if preserveWatermarks is ...:
            preserveWatermarks = False
        child = self.first_child
        while child is not None:
            if child.node_type == NodeType.HeaderFooter:
                header_footer = cast(HeaderFooter, child)
                if preserveWatermarks:
                    shapes = header_footer.get_child_nodes(NodeType.Shape, True).to_list()
                else:
                    shapes = emptynodecollection.create_empty().to_list()
                header_footer.remove_all_children()
                for shape in shapes:
                    if shape.can_be_text_watermark or shape.can_be_image_watermark:
                        header_footer.append_child(Paragraph(self.document))
                        header_footer.first_paragraph.append_child(shape)
            child = child.next_sibling

    def clear_section_attrs(self) -> None:
        self.__sect_pr.clear()

    @overload
    def clone(self) -> Section: ...
    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...
    def clone(self, isCloneChildren: bool = ..., cloningListener: INodeCloningListener = ..., /) -> Section | Node:
        if isCloneChildren is ...:
            return self.clone(True)
        if cloningListener is ...:
            cloningListener = None
        lhs = CompositeNode.clone(self, isCloneChildren, cloningListener)
        sect_pr = attrcollectionextension.clone(self.__sect_pr)
        lhs.__sect_pr = sect_pr

        # Don't clone these because created on demand.
        lhs.__page_setup = None
        lhs.__headers_footers = None

        return lhs

    def delete_header_footer_shapes(self) -> None:
        child = self.first_child
        while child is not None:
            if child.node_type == NodeType.HeaderFooter:
                cast(HeaderFooter, child).delete_shapes()
            child = child.next_sibling

    def ensure_minimum(self) -> None:
        body = self.body
        if body is None:
            body = self.append_child(Body(self.document))
        body.ensure_minimum()

    @overload
    def fetch_section_attr(self, key: int, /) -> object: ...
    @overload
    def fetch_section_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def fetch_section_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            value = self.get_direct_section_attr(key)
        else:
            value = self.get_direct_section_attr(key, revisionsView)
        if value is not None:
            return value
        return self.fetch_inherited_section_attr(key)

    @overload
    def get_direct_section_attr(self, key: int, /) -> object: ...
    @overload
    def get_direct_section_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
    def get_direct_section_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
        if revisionsView is ...:
            return self.__sect_pr.get_direct_attr(key)
        return self.__sect_pr.get_direct_attr(key, revisionsView)

    def get_story(self, storyType: StoryType) -> Story:
        node = self.first_child
        while node is not None:
            if cast(Story, node).story_type == storyType:
                return cast(Story, node)
            node = node.next_sibling
        return None

    @property
    def headers_footers(self) -> HeaderFooterCollection:
        if self.__headers_footers is None:
            self.__headers_footers = HeaderFooterCollection(self)
        return self.__headers_footers

    @property
    def is_first_section(self) -> bool:
        return self.parent_node.first_child is self

    @property
    def is_last_section(self) -> bool:
        return self.parent_node.last_child is self

    @property
    def is_single_section(self) -> bool:
        return self.parent_node.first_child is self.parent_node.last_child

    @property
    def node_type(self) -> NodeType:
        return NodeType.Section

    @property
    def page_setup(self) -> PageSetup:
        if self.__page_setup is None:
            self.__page_setup = PageSetup(
                self,
                self.document.doc_pr,
                self.document.styles,
                Section.FirstSectionAttrSource(self),
            )
        return self.__page_setup

    @property
    def protected_for_forms(self) -> bool:
        return not self.page_setup.unlocked

    @protected_for_forms.setter
    def protected_for_forms(self, value: bool) -> None:
        self.page_setup.unlocked = not value

    def remove_watermark(self) -> bool:
        watermark_removed = False
        for header_footer in self.headers_footers.to_list():
            if not header_footer.is_header:
                continue

            # Word only defines the first watermark shape as the watermark in the header,
            # but removes all watermark shapes.
            for shape in header_footer.shapes:
                if shape.is_watermark:
                    shape.remove()
                    watermark_removed = True

        return watermark_removed

    @property
    def sect_pr(self) -> SectPr:
        return self.__sect_pr

    @sect_pr.setter
    def sect_pr(self, value: SectPr) -> None:
        self.__sect_pr = value

    @overload
    def to_string(self) -> str: ...
    @overload
    def to_string(self, saveFormat: SaveFormat, /) -> str: ...
    @overload
    def to_string(self, saveOptions: SaveOptions, /) -> str: ...
    def to_string(self, saveFormat: SaveFormat | SaveOptions = ..., /) -> str:
        if saveFormat is not ...:
            return Node.to_string(self, saveFormat)
        return f"{Node.to_string(self)} {self.sect_pr.section_start.name}"

    def __str__(self) -> str:
        return self.to_string()

    class FirstSectionAttrSource(ISectionAttrSource):
        def __init__(self, section: Section) -> None:
            self.__section: Section = section

        def clear_section_attrs(self) -> None:
            # Do nothing: not intended for change.
            pass

        def fetch_inherited_section_attr(self, key: int) -> object:
            return self.first_or_current_section.fetch_inherited_section_attr(key)

        @overload
        def fetch_section_attr(self, key: int, /) -> object: ...
        @overload
        def fetch_section_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
        def fetch_section_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
            if revisionsView is ...:
                return self.first_or_current_section.fetch_section_attr(key)
            return self.first_or_current_section.fetch_section_attr(key, revisionsView)

        @property
        def first_or_current_section(self) -> ISectionAttrSource:
            document = self.__section.document
            if isinstance(document, Document) and document.first_section is not None:
                return document.first_section
            return self.__section

        @overload
        def get_direct_section_attr(self, key: int, /) -> object: ...
        @overload
        def get_direct_section_attr(self, key: int, revisionsView: RevisionsView, /) -> object: ...
        def get_direct_section_attr(self, key: int, revisionsView: RevisionsView = ..., /) -> object:
            if revisionsView is ...:
                return self.first_or_current_section.get_direct_section_attr(key)
            return self.first_or_current_section.get_direct_section_attr(key, revisionsView)

        @overload
        def set_section_attr(self, key: int, value: object, /) -> None: ...
        @overload
        def set_section_attr(self, key: int, value: object, revisionsView: RevisionsView, /) -> None: ...
        def set_section_attr(self, key: int, value: object, revisionsView: RevisionsView = ..., /) -> None:
            # Do nothing: not intended for change.
            pass


from inspect import getattr_static as _static

Section.__init__ = _api.keywords(_static(Section, '__init__'), False, [['doc'], ['doc', 'sectPr']])
Section.clear_headers_footers = _api.keywords(_static(Section, 'clear_headers_footers'), False, [[], ['preserveWatermarks']])
Section.clone = _api.keywords(_static(Section, 'clone'), False, [[], ['isCloneChildren', 'cloningListener'], ['isCloneChildren']])
Section.to_string = _api.keywords(_static(Section, 'to_string'), False, [[], ['saveFormat'], ['saveOptions']])

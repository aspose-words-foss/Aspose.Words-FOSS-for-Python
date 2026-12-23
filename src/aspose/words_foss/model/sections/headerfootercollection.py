from __future__ import annotations
from typing import overload

from aspose.words_foss.model.nodes.nodecollection import NodeCollection
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.sections.headerfooter import HeaderFooter
    from aspose.words_foss.model.sections.headerfootertype import HeaderFooterType
else:
    HeaderFooter = _lazy_import(globals(), 'HeaderFooter', 'aspose.words_foss.model.sections.headerfooter', 'HeaderFooter')
    HeaderFooterType = _lazy_import(globals(), 'HeaderFooterType', 'aspose.words_foss.model.sections.headerfootertype', 'HeaderFooterType')


class HeaderFooterCollection(NodeCollection):

    def __init__(self, parent: CompositeNode) -> None:
        super().__init__(parent, NodeType.HeaderFooter, False)
        self.__parent_section = parent

    @property
    def has_footers(self) -> bool:
        for header_footer in self:
            if not header_footer.is_header:
                return True
        return False

    @property
    def has_headers(self) -> bool:
        for header_footer in self:
            if header_footer.is_header:
                return True
        return False

    @overload
    def link_to_previous(self, isLinkToPrevious: bool, /) -> None: ...
    @overload
    def link_to_previous(self, headerFooterType: HeaderFooterType, isLinkToPrevious: bool, /) -> None: ...
    def link_to_previous(self, isLinkToPrevious: bool | HeaderFooterType, isLinkToPrevious_2: bool = ..., /) -> None:
        if isLinkToPrevious_2 is ...:
            for header_footer_type in (
                HeaderFooterType.HeaderPrimary,
                HeaderFooterType.HeaderFirst,
                HeaderFooterType.HeaderEven,
                HeaderFooterType.FooterPrimary,
                HeaderFooterType.FooterFirst,
                HeaderFooterType.FooterEven,
            ):
                self.link_to_previous(header_footer_type, isLinkToPrevious)
            return
        header_footer_type = isLinkToPrevious
        header_footer = self[header_footer_type]
        if header_footer is None:
            header_footer = HeaderFooter(self.container.document, header_footer_type)
            self.add(header_footer)
        header_footer.is_linked_to_previous = isLinkToPrevious_2

    @property
    def parent_section(self) -> "Section":
        return self.__parent_section

    @parent_section.setter
    def parent_section(self, value: "Section") -> None:
        self.__parent_section = value

    def to_array(self) -> list[HeaderFooter]:
        return self.to_list()

    def __getitem__(self, index: int | HeaderFooterType) -> HeaderFooter:
        if isinstance(index, HeaderFooterType):
            for header_footer in self:
                if header_footer.header_footer_type == index:
                    return header_footer
            return None
        return super().__getitem__(index)


from inspect import getattr_static as _static

HeaderFooterCollection.link_to_previous = _api.keywords(_static(HeaderFooterCollection, 'link_to_previous'), False, [['isLinkToPrevious'], ['headerFooterType', 'isLinkToPrevious']])
HeaderFooterCollection.get_by_header_footer_type = _api.indexer(None)

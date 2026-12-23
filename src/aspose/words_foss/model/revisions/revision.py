from __future__ import annotations

import datetime
from typing import TYPE_CHECKING, overload

from aspose.foundation.base import debug
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.revisions.revisionbase import RevisionBase
    from aspose.words_foss.model.revisions.revisiongroup import RevisionGroup
    from aspose.words_foss.model.revisions.revisionhandlingcontext import RevisionHandlingContext
    from aspose.words_foss.model.revisions.revisiontype import RevisionType
    from aspose.words_foss.model.styles.style import Style
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    IInline = _lazy_import(globals(), 'IInline', 'aspose.words_foss.model.text.iinline', 'IInline')
    RevisionHandlingContext = _lazy_import(globals(), 'RevisionHandlingContext', 'aspose.words_foss.model.revisions.revisionhandlingcontext', 'RevisionHandlingContext')
    RevisionType = _lazy_import(globals(), 'RevisionType', 'aspose.words_foss.model.revisions.revisiontype', 'RevisionType')
    Style = _lazy_import(globals(), 'Style', 'aspose.words_foss.model.styles.style', 'Style')

if TYPE_CHECKING:
    from aspose.words_foss.model.revisions.revisioncollection import RevisionCollection


class Revision:
    @overload
    def __init__(self, revType: RevisionType, revBase: RevisionBase, parentNode: Node, parentCollection: RevisionCollection, /) -> None: ...
    @overload
    def __init__(self, revType: RevisionType, revBase: RevisionBase, parentStyle: Style, parentCollection: RevisionCollection, /) -> None: ...
    @overload
    def __init__(self, revType: RevisionType, revBase: RevisionBase, parentCollection: RevisionCollection, /) -> None: ...
    def __init__(self, revType: RevisionType, revBase: RevisionBase, parentNode: Node | Style | RevisionCollection, parentCollection: RevisionCollection = ..., /) -> None:
        parent_collection = parentNode if parentCollection is ... else parentCollection
        parent_node = None
        parent_style = None
        if parentCollection is not ...:
            if isinstance(parentNode, Style):
                parent_style = parentNode
            else:
                parent_node = parentNode
        self.__parent_collection: RevisionCollection = parent_collection
        self.__revision_type: RevisionType = revType
        self.__revision_base: RevisionBase = revBase
        self.__parent_node: Node = parent_node
        self.__parent_style: Style = parent_style
        self.__is_inline: bool = isinstance(parent_node, IInline)

    def accept(self) -> None:
        self.handle_revisions(True, RevisionHandlingContext(True, self.revision_type))

    @property
    def author(self) -> str:
        return self.__revision_base.author

    @author.setter
    def author(self, value: str) -> None:
        if not stringutil.has_chars(value):
            raise ArgumentException(value)
        self.__revision_base.author = value

    @property
    def date_time(self) -> datetime.datetime:
        return self.__revision_base.date_time

    @date_time.setter
    def date_time(self, value: datetime.datetime) -> None:
        self.__revision_base.date_time = value

    @property
    def document(self) -> DocumentBase:
        return self.__parent_node.document if self.__parent_node is not None else self.__parent_style.document

    @property
    def group(self) -> RevisionGroup:
        if self.revision_type == RevisionType.StyleDefinitionChange:
            return None
        return self.__parent_collection.groups[self.__revision_base]

    def handle_revisions(self, notifyCollection: bool, context: RevisionHandlingContext) -> None:
        from aspose.words_foss.model.revisions import revisionutil

        document_tree_change_count = self.document.tree_change_count
        if self.__parent_node is not None:
            revisionutil.handle_node_revision(self.__parent_node, context)
        else:
            if context.is_acceptance:
                self.__parent_style.run_pr.accept_format_revision()
                self.__parent_style.para_pr.accept_format_revision()
            else:
                self.__parent_style.run_pr.reject_format_revision()
                self.__parent_style.para_pr.reject_format_revision()
        if self.document.tree_change_count == document_tree_change_count:
            self.document.mark_changed()
        if notifyCollection:
            self.__parent_collection.invalidate(self)

    @property
    def is_inline(self) -> bool:
        return self.revision_type != RevisionType.StyleDefinitionChange and self.__is_inline

    @property
    def parent_node(self) -> Node:
        if self.__parent_node is None:
            raise InvalidOperationException("Can not access ParentNode for a style revision. Use ParentStyle instead.")
        return self.__parent_node

    @property
    def parent_style(self) -> Style:
        if self.__parent_style is None:
            raise InvalidOperationException("Can not access ParentStyle for a node revision. Use ParentNode instead.")
        return self.__parent_style

    def reject(self) -> None:
        self.handle_revisions(True, RevisionHandlingContext(False, self.revision_type))

    @property
    def revision_type(self) -> RevisionType:
        return self.__revision_type


from inspect import getattr_static as _static

Revision.__init__ = _api.keywords(_static(Revision, '__init__'), False, [['revType', 'revBase', 'parentNode', 'parentCollection'], ['revType', 'revBase', 'parentStyle', 'parentCollection'], ['revType', 'revBase', 'parentCollection']])

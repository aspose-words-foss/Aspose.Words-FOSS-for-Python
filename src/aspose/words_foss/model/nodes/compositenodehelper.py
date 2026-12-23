from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodechangingaction import NodeChangingAction
    from aspose.words_foss.model.nodes.nodechangingargs import NodeChangingArgs
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase


def document_base_after_event(doc: "DocumentBase", args: NodeChangingArgs) -> None:
    if args is not None:
        doc.after_event(args)


def document_base_before_event(doc: "DocumentBase", args: NodeChangingArgs) -> None:
    if args is not None:
        doc.before_event(args)


def document_base_compare_exception(thisDoc: "DocumentBase", childDoc: "DocumentBase") -> None:
    if childDoc is not thisDoc:
        raise ArgumentException(
            "The newChild was created from a different document than the one that created this node."
        )


def document_base_internal_event(doc: "DocumentBase", newChild: Node, oldParent: Node, newParent: Node, action: NodeChangingAction) -> NodeChangingArgs:
    return doc.internal_event(newChild, oldParent, newParent, action)


def document_base_is_track_revisions_enabled(doc: "DocumentBase") -> bool:
    return doc.is_track_revisions_enabled
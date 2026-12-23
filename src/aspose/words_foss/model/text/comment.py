from __future__ import annotations
import datetime
from typing import overload

from aspose.words_foss.model.text.comment_partial_part_1 import Comment_partial_part_1
from aspose.words_foss.model.revisions.imovetrackablenode import IMoveTrackableNode
from aspose.words_foss.model.text.inlinestory import InlineStory
from aspose.words_foss.model.text.inodewithannotationid import INodeWithAnnotationId
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.formatting import revisionattr
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.text.commentreactioncollection import CommentReactionCollection
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.revisions.moverevision.moverevision import MoveRevision
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.text.specialchar import SpecialChar
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DocumentBuilder = _lazy_import(globals(), 'DocumentBuilder', 'aspose.words_foss.model.document.documentbuilder', 'DocumentBuilder')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    SpecialChar = _lazy_import(globals(), 'SpecialChar', 'aspose.words_foss.model.text.specialchar', 'SpecialChar')


class Comment(Comment_partial_part_1, InlineStory, INodeWithAnnotationId, IMoveTrackableNode):
    NoParent: int = -1

    @overload
    def __init__(self, doc: DocumentBase, runPr: RunPr, /) -> None: ...
    @overload
    def __init__(self, doc: DocumentBase, /) -> None: ...
    @overload
    def __init__(self, doc: DocumentBase, author: str, initial: str, dateTime: datetime.datetime, /) -> None: ...
    def __init__(self, doc: DocumentBase, runPr: RunPr | str = ..., initial: str = ..., dateTime: datetime.datetime = ..., /) -> None:
        if runPr is ...:
            runPr, initial, dateTime = "", "", datetime.datetime.min
        author_form = isinstance(runPr, str)
        if author_form:
            author = runPr
            runPr = RunPr()
        InlineStory.__init__(self, doc, runPr)
        self.__done: bool = False
        self.__id: int = 0
        self.__parent_id: int = Comment.NoParent
        self.__initial: str = ""
        self.__author: str = ""
        self.__local_date_time: datetime.datetime = datetime.datetime.min
        self.__date_time_utc: datetime.datetime = datetime.datetime.min
        self.__replies: "CommentCollection" = None
        self.__durable_id: int = 0
        self.__is_intelligent_placeholder: bool = False
        self.__reactions: CommentReactionCollection = None
        # We must attempt to generate a unique id because comments with duplicate ids will be discarded during save.
        self.__id = doc.get_next_annotation_id()
        if author_form:
            self.author = author
            self.initial = initial
            self.local_date_time = dateTime
            self.font.style_identifier = StyleIdentifier.CommentReference

    @property
    def author(self) -> str:
        return self.__author

    @author.setter
    def author(self, value: str) -> None:
        argumentutil.check_not_null(value, "Author")
        self.__author = value

    @property
    def date_time(self) -> datetime.datetime:
        return self.__local_date_time

    @date_time.setter
    def date_time(self, value: datetime.datetime) -> None:
        self.__local_date_time = value
        # If mUtcDateTime is not defined, leave it as is, otherwise ComplianceInfo will be updated as having
        # Word 2019 extensions. If necessary, UtcDateTime will be set during validation.
        if self.__date_time_utc != datetime.datetime.min:
            self.__date_time_utc = (
                value.astimezone(datetime.timezone.utc).replace(tzinfo=None)
                if value != datetime.datetime.min
                else datetime.datetime.min
            )

    @property
    def date_time_utc(self) -> datetime.datetime:
        if self.__date_time_utc != datetime.datetime.min:
            return self.__date_time_utc
        if self.__local_date_time != datetime.datetime.min:
            return self.__local_date_time.astimezone(datetime.timezone.utc).replace(tzinfo=None)
        return datetime.datetime.min

    @date_time_utc.setter
    def date_time_utc(self, value: datetime.datetime) -> None:
        self.__date_time_utc = value

    @property
    def done(self) -> bool:
        return self.__done

    @done.setter
    def done(self, value: bool) -> None:
        self.__done = value

    @property
    def durable_id(self) -> int:
        return self.__durable_id

    @durable_id.setter
    def durable_id(self, value: int) -> None:
        self.__durable_id = value

    @property
    def has_reactions(self) -> bool:
        return (self.reactions is not None) and (self.reactions.count > 0)

    @property
    def id(self) -> int:
        return self.__id

    @id.setter
    def id(self, value: int) -> None:
        self.__id = value
        if self.document is not None:
            self.document.mark_changed()

    @property
    def initial(self) -> str:
        return self.__initial

    @initial.setter
    def initial(self, value: str) -> None:
        argumentutil.check_not_null(value, "Initial")
        self.__initial = value

    @property
    def is_date_time_utc_defined(self) -> bool:
        return self.__date_time_utc != datetime.datetime.min

    @property
    def is_intelligent_placeholder(self) -> bool:
        return self.__is_intelligent_placeholder

    @is_intelligent_placeholder.setter
    def is_intelligent_placeholder(self, value: bool) -> None:
        self.__is_intelligent_placeholder = value

    @property
    def local_date_time(self) -> datetime.datetime:
        return self.__local_date_time

    @local_date_time.setter
    def local_date_time(self, value: datetime.datetime) -> None:
        self.__local_date_time = value

    @property
    def move_from_revision(self) -> MoveRevision:
        return self.run_pr.move_from_revision

    @move_from_revision.setter
    def move_from_revision(self, value: MoveRevision) -> None:
        self.run_pr.move_from_revision = value

    @property
    def move_to_revision(self) -> MoveRevision:
        return self.run_pr.move_to_revision

    @move_to_revision.setter
    def move_to_revision(self, value: MoveRevision) -> None:
        self.run_pr.move_to_revision = value

    @property
    def parent_id(self) -> int:
        return self.__parent_id

    @parent_id.setter
    def parent_id(self, value: int) -> None:
        self.__parent_id = value
        if self.document is not None:
            self.document.mark_changed()

    @property
    def reactions(self) -> CommentReactionCollection:
        return self.__reactions

    @reactions.setter
    def reactions(self, value: CommentReactionCollection) -> None:
        self.__reactions = value

    def remove_move_revisions(self) -> None:
        self.run_pr.remove(revisionattr.MoveFromRevision)
        self.run_pr.remove(revisionattr.MoveToRevision)

    @property
    def replies(self) -> "CommentCollection":
        if self.__replies is None:
            from aspose.words_foss.model.text.commentcollection import CommentCollection
            self.__replies = CommentCollection(self.document, self)
        return self.__replies

    def set_text(self, text: str) -> None:
        self.remove_all_children()

        para = Paragraph(self.document)
        para.paragraph_format.style_identifier = StyleIdentifier.CommentText
        self.append_child(para)

        builder = DocumentBuilder(self.fetch_document())
        builder.move_to(para)

        # Create the annotation reference character. It is a position inside the comment text where MS Word
        # displays the comment author and number. It can be omitted, but let's create it as MS Word does.
        annotation_ref = SpecialChar(self.fetch_document(), controlchar.AnnotationRefChar, RunPr())
        annotation_ref.font.style_identifier = StyleIdentifier.CommentReference
        builder.insert_node(annotation_ref)

        builder.write(text)

    @overload
    def to_string(self) -> str: ...
    @overload
    def to_string(self, saveFormat: "SaveFormat", /) -> str: ...
    @overload
    def to_string(self, saveOptions: "SaveOptions", /) -> str: ...
    def to_string(self, saveFormat: "SaveFormat | SaveOptions" = ..., /) -> str:
        if saveFormat is ...:
            parent = "None" if self.parent_id == Comment.NoParent else str(self.parent_id)
            return "{} id:{}, parent:{}".format(Node.to_string(self), self.__id, parent)
        return Node.to_string(self, saveFormat)

    def __str__(self) -> str:
        return self.to_string()


from inspect import getattr_static as _static

Comment.__init__ = _api.keywords(_static(Comment, '__init__'), False, [['doc', 'runPr'], ['doc'], ['doc', 'author', 'initial', 'dateTime']])
Comment.to_string = _api.keywords(_static(Comment, 'to_string'), False, [[], ['saveFormat'], ['saveOptions']])

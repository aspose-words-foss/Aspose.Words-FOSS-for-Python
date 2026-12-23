from __future__ import annotations
from aspose.words_foss.model.text.comment import Comment
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.text.commentrangeend import CommentRangeEnd
    from aspose.words_foss.model.text.commentrangestart import CommentRangeStart


class CommentValidatorItem:
    def __init__(self) -> None:
        self.Comment: Comment | None = None
        self.CommentRangeStart: CommentRangeStart | None = None
        self.CommentRangeEnd: CommentRangeEnd | None = None
        self.NewId: int = 0

    @property
    def has_end(self) -> bool:
        return self.CommentRangeEnd is not None

    @property
    def has_start(self) -> bool:
        return self.CommentRangeStart is not None

    @property
    def is_empty_range(self) -> bool:
        # WORDSNET-4661 Code assumes that comment range start/end are children of the same parent but it's not true for
        # defect file. Fix avoids to remove such range nodes.
        if not self.is_same_parent:
            return False

        node = self.CommentRangeStart
        while node is not None and node is not self.CommentRangeEnd:
            if node.get_text_length() > 0:
                return False

            node = node.next_sibling
        return True

    @property
    def is_same_parent(self) -> bool:
        return self.has_start and self.has_end and (
            self.CommentRangeStart.parent_node is self.CommentRangeEnd.parent_node
        )

    def remove_comment_range(self) -> None:
        # TODO 2 See Aspose.Words.TestData\Model\Para\TestTextFrameDetection.docx
        # The code crashes because CommentRangeStart.Parent == null.
        # I don't know how it comes to be null. This is probably an issue with text frame to text box conversion.
        if self.CommentRangeStart is not None:
            if self.CommentRangeStart.parent_node is not None:
                self.CommentRangeStart.remove()
            self.CommentRangeStart = None

        if self.CommentRangeEnd is not None:
            if self.CommentRangeEnd.parent_node is not None:
                self.CommentRangeEnd.remove()
            self.CommentRangeEnd = None

    def set_new_id(self) -> None:
        if self.Comment is not None:
            self.Comment.id_internal = self.NewId
        if self.CommentRangeStart is not None:
            self.CommentRangeStart.id = self.NewId
        if self.CommentRangeEnd is not None:
            self.CommentRangeEnd.id = self.NewId
from __future__ import annotations

from typing import TYPE_CHECKING



from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.fields import fieldutil
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.fields.fields.linksandreferences.bookmarkexclusivenoderemover import BookmarkExclusiveNodeRemover
    from aspose.words_foss.model.fields.update.commentidsregeneratornodemodifier import CommentIdsRegeneratorNodeModifier
    from aspose.words_foss.model.nodes.navigation.compositemodifier import CompositeModifier
    from aspose.words_foss.model.nodes.manipulation.compositenodecopierlistener import CompositeNodeCopierListener
    from aspose.words_foss.model.fields.update.externalaction.externalactionupdatelistlabels import ExternalActionUpdateListLabels
    from aspose.words_foss.model.fields.fieldfakeresultappender import FieldFakeResultAppender
    from aspose.words_foss.model.fields.fields.numbering.fieldnumutil import FieldNumUtil
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldrefnodemodifier import FieldRefNodeModifier
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionformatresult import FieldUpdateActionFormatResult
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.fields.update.fieldupdatestage import FieldUpdateStage
    from aspose.words_foss.model.sections.istory import IStory
    from aspose.words_foss.model.nodes.manipulation.nodecopier import NodeCopier
    from aspose.words_foss.model.nodes.manipulation.nodecopieroptions import NodeCopierOptions
    from aspose.words_foss.model.nodes.navigation.nodeenumerator import NodeEnumerator
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.sections.storytype import StoryType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    BookmarkExclusiveNodeRemover = _lazy_import(globals(), 'BookmarkExclusiveNodeRemover', 'aspose.words_foss.model.fields.fields.linksandreferences.bookmarkexclusivenoderemover', 'BookmarkExclusiveNodeRemover')
    CommentIdsRegeneratorNodeModifier = _lazy_import(globals(), 'CommentIdsRegeneratorNodeModifier', 'aspose.words_foss.model.fields.update.commentidsregeneratornodemodifier', 'CommentIdsRegeneratorNodeModifier')
    CompositeModifier = _lazy_import(globals(), 'CompositeModifier', 'aspose.words_foss.model.nodes.navigation.compositemodifier', 'CompositeModifier')
    CompositeNodeCopierListener = _lazy_import(globals(), 'CompositeNodeCopierListener', 'aspose.words_foss.model.nodes.manipulation.compositenodecopierlistener', 'CompositeNodeCopierListener')
    ExternalActionUpdateListLabels = _lazy_import(globals(), 'ExternalActionUpdateListLabels', 'aspose.words_foss.model.fields.update.externalaction.externalactionupdatelistlabels', 'ExternalActionUpdateListLabels')
    FieldFakeResultAppender = _lazy_import(globals(), 'FieldFakeResultAppender', 'aspose.words_foss.model.fields.fieldfakeresultappender', 'FieldFakeResultAppender')
    FieldNumUtil = _lazy_import(globals(), 'FieldNumUtil', 'aspose.words_foss.model.fields.fields.numbering.fieldnumutil', 'FieldNumUtil')
    FieldRefNodeModifier = _lazy_import(globals(), 'FieldRefNodeModifier', 'aspose.words_foss.model.fields.fields.linksandreferences.fieldrefnodemodifier', 'FieldRefNodeModifier')
    FieldUpdateActionFormatResult = _lazy_import(globals(), 'FieldUpdateActionFormatResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionformatresult', 'FieldUpdateActionFormatResult')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    FieldUpdateStage = _lazy_import(globals(), 'FieldUpdateStage', 'aspose.words_foss.model.fields.update.fieldupdatestage', 'FieldUpdateStage')
    IStory = _lazy_import(globals(), 'IStory', 'aspose.words_foss.model.sections.istory', 'IStory')
    NodeCopier = _lazy_import(globals(), 'NodeCopier', 'aspose.words_foss.model.nodes.manipulation.nodecopier', 'NodeCopier')
    NodeCopierOptions = _lazy_import(globals(), 'NodeCopierOptions', 'aspose.words_foss.model.nodes.manipulation.nodecopieroptions', 'NodeCopierOptions')
    NodeEnumerator = _lazy_import(globals(), 'NodeEnumerator', 'aspose.words_foss.model.nodes.navigation.nodeenumerator', 'NodeEnumerator')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    StoryType = _lazy_import(globals(), 'StoryType', 'aspose.words_foss.model.sections.storytype', 'StoryType')

if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.math.officemath import OfficeMath
    from aspose.words_foss.model.text.paragraph import Paragraph


class FieldRefUtil_partial_part_2:
    @staticmethod
    def begin_field_update(field: Field, bookmark: Bookmark, isParagraphNumber: bool) -> tuple[Paragraph, bool]:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil import FieldRefUtil


        # WORDSNET-19495 Below code removes filed result nodes as usual, but if there is a referenced bookmark, removes all but the bookmark.

        result_range = NodeRange(field.separator, False, FieldRefUtil.get_field_result_range_end(field), False)
        node_remover = BookmarkExclusiveNodeRemover(result_range, bookmark.name)

        node_remover.remove_core()
        has_bookmark_in_result = node_remover.has_bookmark

        # List labels should be up-to-date before the final update of the field if it references a paragraph number.
        FieldRefUtil.update_list_labels_if_needed(field, isParagraphNumber)

        return FieldRefUtil.get_bookmark_parent_paragraph(bookmark.bookmark_start, True), has_bookmark_in_result

    @staticmethod
    def end_field_update(field: Field, bookmark: Bookmark, range: NodeRange, bookmarkParagraph: Paragraph, hasBookmarkInResult: bool, includeNoteOrComment: bool) -> FieldUpdateAction:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil import FieldRefUtil


        if includeNoteOrComment:
            # WORDSNET-26220 the \f switch (include note or comment)
            # is ignored for fields in footnote/endnote, comment or header/footer.
            story = field.end.get_ancestor_i_story()
            includeNoteOrComment = story.story_type == StoryType.MainText

        error = FieldRefUtil.validate_bookmark_range(field, range, includeNoteOrComment)
        if error is not None:
            return FieldUpdateActionInsertErrorMessage(field, error)

        need_update_list_labels = FieldRefUtil.need_update_list_labels(range)
        FieldRefUtil.update_list_labels_if_needed(field, need_update_list_labels)

        range_start = FieldRefUtil.get_range_start_in_table_row(bookmark, range)
        if range_start is not None:
            range = NodeRange(range_start, True, range.end.node, range.is_end_included)

        listener = CompositeNodeCopierListener()
        listener.add(FieldFakeResultAppender(field))
        # WORDSNET-13026 Replace En spaces with regular spaces.
        listener.add(FieldRefUtil.FormFieldSpecialCharReplacer(field.separator, field.end))

        if not hasBookmarkInResult:
            options = (
                NodeCopierOptions.UseSourceStartAncestorPr
                | NodeCopierOptions.ProcessBoundBlockAnnotationAsInline
                | NodeCopierOptions.CloneNode
            )

            NodeCopier.copy_without_fields(
                range,
                FieldRefUtil.get_field_result_range_end(field),
                CompositeModifier(
                    FieldRefNodeModifier(includeNoteOrComment),
                    CommentIdsRegeneratorNodeModifier()),
                listener,
                True,
                options)

            if bookmarkParagraph is not FieldRefUtil.get_bookmark_parent_paragraph(bookmark.bookmark_end, False):
                NodeCopier.clone_para_pr_preserve_frame_attrs(field.start.parent_paragraph, bookmarkParagraph.para_pr)
        else:
            # If the referenced bookmark is contained within field's result, then all old extra result nodes have been removed in
            # BeginFieldUpdate. We need to left out the bookmark content but remove the bookmark start and end nodes.
            bookmark.remove()

        return FieldUpdateActionFormatResult(field)

    @staticmethod
    def get_bookmark_parent_paragraph(bookmarkNode: Node, isStart: bool) -> Paragraph:
        if bookmarkNode.node_level == NodeLevel.Inline:
            return bookmarkNode.first_meaningful_parent_node

        if isStart:
            return nodeutil.find_next_paragraph(bookmarkNode)
        return nodeutil.find_previous_paragraph(bookmarkNode)

    @staticmethod
    def get_field_result_range_end(field: Field) -> Node:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil import FieldRefUtil

        override = FieldRefUtil.get_field_result_range_end_override(field)
        return override if override is not None else field.end

    @staticmethod
    def get_field_result_range_end_override(field: Field) -> Node:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil import FieldRefUtil

        # WORDSNET-24538 If field end is inside Office Math but field separator is not,
        # then MS Words retains Office Math nodes during field update.
        end_parent = FieldRefUtil.get_top_level_office_math_ancestor(field.end)
        if end_parent is None:
            return None

        separator_parent = FieldRefUtil.get_top_level_office_math_ancestor(field.separator)
        if separator_parent is None or separator_parent is not end_parent:
            return end_parent

        return None

    @staticmethod
    def get_field_update_stage(field: Field, bookmarkName: str, isParagraphNumber: bool) -> FieldUpdateStage:
        # No bookmark name means error. Do not defer error message inserting.
        if stringutil.contains_only_whitespaces(bookmarkName):
            return FieldUpdateStage.MainLoop

        # No bookmark means error. Do not defer error message inserting.
        # SPEED Get a bookmark from a cache.
        bookmark = fieldutil.get_cached_bookmark(field, bookmarkName)
        if bookmark is None:
            return FieldUpdateStage.MainLoop

        # WORDSNET-8226 If the referenced bookmark is dynamic (i.e. contained within a SET or ASK field result),
        # then we should update the field right away, because the bookmark's value can be changed in further.
        if fieldutil.is_dynamic_bookmark(bookmark.bookmark_start):
            return FieldUpdateStage.MainLoop

        # WORDSNET-6545 Update REF field later if it references a paragraph number.
        if isParagraphNumber:
            return FieldUpdateStage.DeferredUpdateRef

        contains_any_field = False
        for node in bookmark.get_node_range():
            # A special case of bookmark self-reference. See EndFieldUpdate for details.
            if node is field.start:
                return FieldUpdateStage.MainLoop

            if node.node_type == NodeType.FieldStart:
                contains_any_field = True

        # WORDSNET-6545 We need to update the field later if it references other fields (which may be updated by that time).
        return FieldUpdateStage.DeferredUpdateRef if contains_any_field else FieldUpdateStage.MainLoop

    @staticmethod
    def get_paragraph_number(field: Field, bookmark: Bookmark, sourceParagraph: Paragraph, suppressNonDelimiters: bool, insertRelativePosition: bool) -> str:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil import FieldRefUtil

        result = FieldRefUtil.get_label_string_in_paragraph_number_context(bookmark, sourceParagraph, suppressNonDelimiters)
        return FieldRefUtil.finalize_paragraph_number_result(field, bookmark, sourceParagraph, insertRelativePosition, result)

    @staticmethod
    def get_range_start_in_table_row(bookmark: Bookmark, range: NodeRange) -> Node:
        bookmark_start_parent_node = bookmark.bookmark_start.parent_node
        bookmark_start_inside_or_between_table_rows = (
            bookmark_start_parent_node.node_type == NodeType.Row
            or bookmark_start_parent_node.node_type == NodeType.Table
        )
        if not bookmark_start_inside_or_between_table_rows:
            return None

        for node in range:
            # WORDSNET-18470/WORDSNET-18630: If the bookmark start locates in or between table rows, move range start into first paragraph in table cell.
            if node.node_type == NodeType.Paragraph:
                return node.first_child

        return None

    @staticmethod
    def get_top_level_office_math_ancestor(node: Node) -> OfficeMath:
        office_math = node.get_ancestor(NodeType.OfficeMath)
        if office_math is not None:
            return office_math.get_top_level_office_math()
        return None

    @staticmethod
    def need_update_list_labels(range: NodeRange) -> bool:
        for node in range:
            # If the bookmark contains a FIELDNUM, then list labels should be built before the final update of the field.
            if node.node_type == NodeType.FieldStart and FieldNumUtil.is_field_num(node.field_type):
                return True

        return False

    @staticmethod
    def update_list_labels_if_needed(field: Field, needUpdateListLabels: bool) -> None:
        if needUpdateListLabels:
            field.updater.request_external_action(ExternalActionUpdateListLabels(field.fetch_document()))

    @staticmethod
    def validate_bookmark_range(field: Field, range: NodeRange, includeNoteOrComment: bool) -> str:
        field_inside_table = field.start.get_story_ancestor(NodeType.Table) is not None

        enumerator = NodeEnumerator(range)
        is_deep = True

        while enumerator.move_to_next_node(is_deep):
            node = enumerator.current_node

            # WORDSNET-6503 We need to check whether the range contains no REF field itself.
            if node is field.start:
                return "Error! Not a valid bookmark self-reference."

            # WORDSNET-16134 REF field within a table can not refer to range with section break.
            if field_inside_table and node.node_type == NodeType.Section:
                return "Error! Not a valid result for table."

            is_deep = includeNoteOrComment or not isinstance(node, IStory)

        return None
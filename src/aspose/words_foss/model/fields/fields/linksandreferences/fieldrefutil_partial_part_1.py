from __future__ import annotations

from typing import overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.lists.listlabelutil import ListLabelUtil
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.lists.listnumberstate import ListNumberState
    from aspose.words_foss.model.nodes.node import Node
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ListLabelUtil = _lazy_import(globals(), 'ListLabelUtil', 'aspose.words_foss.model.lists.listlabelutil', 'ListLabelUtil')
    ListLevel = _lazy_import(globals(), 'ListLevel', 'aspose.words_foss.model.lists.listlevel', 'ListLevel')


class FieldRefUtil_partial_part_1:
    @staticmethod
    def finalize_paragraph_number_result(field: Field, bookmark: Bookmark, sourceParagraph: Paragraph, insertRelativePosition: bool, fieldResult: str) -> str:
        relative_bookmark_position = (
            FieldRefUtil_partial_part_1.get_relative_position(field, bookmark, sourceParagraph)
            if insertRelativePosition
            else ""
        )

        # Cannot combine string and capacity in one call because not available on Java.
        result = StringBuilder(len(fieldResult) + len(relative_bookmark_position) + 2)

        result.append(controlchar.LeftToRightMarkChar)
        result.append(fieldResult)

        if relative_bookmark_position:
            result.append(' ')
            result.append(relative_bookmark_position)

        return result.to_string()

    @staticmethod
    def get_label_string_in_full_context(bookmark: Bookmark, sourceParagraph: Paragraph, suppressNonDelimiters: bool, numberSeparator: str) -> str:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil import FieldRefUtil

        state = FieldRefUtil_partial_part_1.get_list_number_state(bookmark, sourceParagraph)

        full_context_label = None
        if state is not None:
            full_context_label = ListLabelUtil.build_full_list_label(
                state,
                FieldRefUtil.get_list_label_build_behaviour(suppressNonDelimiters),
                numberSeparator,
            )

        return FieldRefUtil_partial_part_1.trim_trailing_dot(full_context_label)

    @staticmethod
    def get_label_string_in_paragraph_number_context(bookmark: Bookmark, sourceParagraph: Paragraph, suppressNonDelimiters: bool) -> str:
        label_string = FieldRefUtil_partial_part_1.get_list_label(bookmark, sourceParagraph, suppressNonDelimiters)
        return FieldRefUtil_partial_part_1.trim_trailing_dot(label_string)

    @staticmethod
    def get_label_string_in_relative_context(field: Field, bookmark: Bookmark, sourceParagraph: Paragraph, relativeParagraph: Paragraph, suppressNonDelimiters: bool, numberSeparator: str) -> str:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil import FieldRefUtil

        if not FieldRefUtil_partial_part_1.is_relative_position_available(field):
            return FieldRefUtil_partial_part_1.get_label_string_in_full_context(bookmark, sourceParagraph, suppressNonDelimiters, numberSeparator)

        source_para_number_state = FieldRefUtil_partial_part_1.get_list_number_state(bookmark, sourceParagraph)

        if source_para_number_state is None:
            return FieldRefUtil_partial_part_1.trim_trailing_dot(None)

        # Find the last paragraph with the same numbering format that starts before the field.
        relative_number_state = FieldRefUtil_partial_part_1.get_last_number_state_before_paragraph(source_para_number_state, relativeParagraph)

        last_different_level = ListLevel.MinLevel
        if relative_number_state is not None:
            # Check how many levels match before the referenced paragraph level.
            for level in range(ListLevel.MinLevel, source_para_number_state.current_level):
                relative_level = relative_number_state.get_list_level(level)
                bookmark_level = source_para_number_state.get_list_level(level)

                relative_number = relative_number_state.get_number(level)
                book_mark_number = source_para_number_state.get_number(level)

                if (relative_level is bookmark_level) and (relative_number == book_mark_number):
                    last_different_level += 1
                else:
                    break

        # Make a list label up to the last different level.
        relative_paragraph_label = ListLabelUtil.build_full_list_label(
            source_para_number_state,
            last_different_level,
            FieldRefUtil.get_list_label_build_behaviour(suppressNonDelimiters),
            numberSeparator,
        )

        return FieldRefUtil_partial_part_1.trim_trailing_dot(relative_paragraph_label)

    @staticmethod
    def get_last_number_state_before_paragraph(refNumberState: ListNumberState, fieldParagraph: Paragraph) -> ListNumberState:
        ref_list_level = refNumberState.get_list_level(ListLevel.MinLevel)
        last_number_state = None

        # Traverse the paragraphs from the start of the document.
        paragraphs = fieldParagraph.fetch_document().get_child_nodes(NodeType.Paragraph, True)
        for paragraph in paragraphs:
            current_number_state = FieldRefUtil_partial_part_1.get_paragraph_list_number_state(paragraph)
            is_the_same_list = (current_number_state is not None) and (
                current_number_state.get_list_level(ListLevel.MinLevel) is ref_list_level
            )

            if is_the_same_list:
                last_number_state = current_number_state

            # Stop after the paragraph containing the field is checked.
            if paragraph is fieldParagraph:
                break

        return last_number_state

    @staticmethod
    def get_list_label(bookmark: Bookmark, paragraph: Paragraph, suppressNonDelimiters: bool) -> str:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil import FieldRefUtil

        state = FieldRefUtil_partial_part_1.get_list_number_state(bookmark, paragraph)
        if state is None:
            return None

        return ListLabelUtil.build_list_label(state, FieldRefUtil.get_list_label_build_behaviour(suppressNonDelimiters))

    @staticmethod
    def get_list_number_state(bookmark: Bookmark, paragraph: Paragraph) -> ListNumberState:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil import FieldRefUtil

        # WORDSNET-17447 MS Word extracts list number state in following order:
        # 1. LISTNUM field which contain referenced bookmark inside field code
        # 2. Paragraph list label
        # 3. First LISTNUM field within bookmark
        # 4. First LISTNUM field after bookmark (not implemented)
        # 5. First LISTNUM field within paragraph
        fields = FieldRefUtil.extract_list_num_fields(paragraph)

        result = FieldRefUtil.get_field_list_number_state(
            FieldRefUtil.get_list_num_field_from_paragraph_with_bookmark(bookmark, fields)
        )
        if result is None:
            result = paragraph.list_label.number_state_final
        if result is None:
            result = FieldRefUtil.get_field_list_number_state(
                FieldRefUtil.get_list_num_field_from_paragraph_inside_bookmark(bookmark, fields)
            )
        if result is None:
            result = FieldRefUtil.get_field_list_number_state(FieldRefUtil.get_first_field(fields))

        return result

    @staticmethod
    def get_paragraph_list_number_state(paragraph: Paragraph) -> ListNumberState:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil import FieldRefUtil

        state = FieldRefUtil.get_paragraph_list_number_state_from_list_num_field(paragraph)
        if state is None:
            state = paragraph.list_label.number_state_final

        return state

    @staticmethod
    def get_paragraph_number_in_full_context(field: Field, bookmark: Bookmark, sourceParagraph: Paragraph, suppressNonDelimiters: bool, numberSeparator: str, insertRelativePosition: bool) -> str:
        result = FieldRefUtil_partial_part_1.get_label_string_in_full_context(bookmark, sourceParagraph, suppressNonDelimiters, numberSeparator)
        return FieldRefUtil_partial_part_1.finalize_paragraph_number_result(field, bookmark, sourceParagraph, insertRelativePosition, result)

    @staticmethod
    def get_paragraph_number_in_relative_context(field: Field, bookmark: Bookmark, sourceParagraph: Paragraph, relativeParagraph: Paragraph, suppressNonDelimiters: bool, numberSeparator: str, insertRelativePosition: bool) -> str:
        result = FieldRefUtil_partial_part_1.get_label_string_in_relative_context(field, bookmark, sourceParagraph, relativeParagraph, suppressNonDelimiters, numberSeparator)
        return FieldRefUtil_partial_part_1.finalize_paragraph_number_result(field, bookmark, sourceParagraph, insertRelativePosition, result)

    @staticmethod
    def get_relative_bookmark_position(field: Field, targetBookmark: Bookmark) -> str:

        return FieldRefUtil_partial_part_1.get_relative_node_position(field, targetBookmark.bookmark_start)

    @staticmethod
    def get_relative_node_position(field: Field, node: Node) -> str:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil import FieldRefUtil

        if not FieldRefUtil_partial_part_1.is_relative_position_available(field):
            return ""

        return FieldRefUtil.RelativePositionTranslator.translate(
            field.locale_id,
            node.is_above(field.start),
        )

    @overload
    @staticmethod
    def get_relative_position(field: Field, isAbove: bool, /) -> str: ...
    @overload
    @staticmethod
    def get_relative_position(field: Field, bookmark: Bookmark, sourceParagraph: Paragraph, /) -> str: ...
    @staticmethod
    def get_relative_position(field: Field, isAbove: bool | Bookmark, sourceParagraph: Paragraph = ..., /) -> str:
        from aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil import FieldRefUtil

        if isinstance(isAbove, bool):
            if not FieldRefUtil_partial_part_1.is_relative_position_available(field):
                return ""

            return FieldRefUtil.RelativePositionTranslator.translate(field.locale_id, isAbove)

        bookmark = isAbove
        if bookmark is not None:
            return FieldRefUtil_partial_part_1.get_relative_bookmark_position(field, bookmark)

        return FieldRefUtil_partial_part_1.get_relative_node_position(field, sourceParagraph)

    @staticmethod
    def get_trimmed_label_string_in_paragraph_number_context(sourceParagraph: Paragraph) -> str:
        if not sourceParagraph.has_list_label_final:
            return FieldRefUtil_partial_part_1.trim_trailing_dot("")

        list_label = sourceParagraph.list_label
        number_format = list_label.list_level_final.number_format
        trim_start = -1
        trim_end = -1
        for i in range(len(number_format)):
            c = number_format[i]
            if ListLevel.is_placeholder(c):
                trim_start = trim_start if trim_start != -1 else i
                trim_end = len(number_format) - i - 1

        label_string = list_label.label_string_final
        if trim_start > 0:
            label_string = label_string[trim_start:]
        if trim_end > 0:
            label_string = label_string[:len(label_string) - trim_end]

        return FieldRefUtil_partial_part_1.trim_trailing_dot(label_string)

    @staticmethod
    def get_trimmed_paragraph_number(field: Field, sourceParagraph: Paragraph, insertRelativePosition: bool) -> str:
        result = FieldRefUtil_partial_part_1.get_trimmed_label_string_in_paragraph_number_context(sourceParagraph)
        return FieldRefUtil_partial_part_1.finalize_paragraph_number_result(field, None, sourceParagraph, insertRelativePosition, result)

    @staticmethod
    def is_relative_position_available(field: Field) -> bool:
        if field.is_in_header_footer:
            return False

        return field.start.get_ancestor(NodeType.Footnote) is None

    @staticmethod
    def trim_trailing_dot(source: str) -> str:
        if not stringutil.has_chars(source):
            return "0"

        return source[:len(source) - 1] if source[len(source) - 1] == '.' else source
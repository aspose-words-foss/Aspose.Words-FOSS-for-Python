from __future__ import annotations
from aspose.words_foss.model.lists.list import List
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.words_foss.model.fields.fields.numbering import fieldnumlistfactory
    from aspose.words_foss.model.fields.format import generalformatutil
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.fields.numbering.fieldlistnum import FieldListNum
    from aspose.words_foss.model.fields.fields.numbering.fieldnumlisttype import FieldNumListType
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.format.generalformat import GeneralFormat
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.lists.listnumberstate import ListNumberState
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    fieldnumlistfactory = _lazy_import(globals(), 'fieldnumlistfactory', 'aspose.words_foss.model.fields.fields.numbering', 'fieldnumlistfactory')
    generalformatutil = _lazy_import(globals(), 'generalformatutil', 'aspose.words_foss.model.fields.format', 'generalformatutil')
    FieldNumListType = _lazy_import(globals(), 'FieldNumListType', 'aspose.words_foss.model.fields.fields.numbering.fieldnumlisttype', 'FieldNumListType')
    ListLevel = _lazy_import(globals(), 'ListLevel', 'aspose.words_foss.model.lists.listlevel', 'ListLevel')
    ListNumberState = _lazy_import(globals(), 'ListNumberState', 'aspose.words_foss.model.lists.listnumberstate', 'ListNumberState')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')


class FieldNumListLabelUpdater_partial_part_1:
    """Part 1 of FieldNumListLabelUpdater: list label and list number helpers."""

    def get_auto_num_list(self, listType: FieldNumListType, separator: str, hasTrailingSeparator: bool, fieldFormat: GeneralFormat) -> List:
        from aspose.words_foss.model.fields.fields.numbering.fieldnumlistlabelupdater import FieldNumListLabelUpdater

        # Use AUTONUM's list instead of AUTONUMOUT's one in case of a paragraph with a non-heading style applied.
        if (listType == FieldNumListType.Outline) and (
            self._FieldNumListLabelUpdater__paragraph_heading_list_level
            == FieldNumListLabelUpdater._FieldNumListLabelUpdater__invalid_list_level
        ):
            listType = FieldNumListType.Number

        number_style = generalformatutil.general_format_to_number_style(fieldFormat)
        if number_style == NumberStyle.None_:
            number_style = NumberStyle.Arabic

        # Try to find previously created AUTONUM list. Return if found.
        key = FieldNumListLabelUpdater.AutoNumListKey(listType, separator, hasTrailingSeparator, number_style)
        found = None
        if self._FieldNumListLabelUpdater__auto_num_lists is not None:
            found = dictionaryextension.get_value_or_null(self._FieldNumListLabelUpdater__auto_num_lists, key)
        if found is not None:
            return found

        # Create AUTONUM list. We should use a single ListDef for all of the FIELDNUM lists.
        # Note, that it can be created together with the list if the field num list def is null,
        # so we need to remember the list's ListDef in this case.
        num_list = fieldnumlistfactory.create_auto_num_list(
            self._FieldNumListLabelUpdater__document,
            self._FieldNumListLabelUpdater__field_num_list_def,
            listType,
            separator,
            hasTrailingSeparator,
            number_style,
        )

        self._FieldNumListLabelUpdater__field_num_list_def = num_list.list_def

        # Create on the first demand.
        if self._FieldNumListLabelUpdater__auto_num_lists is None:
            self._FieldNumListLabelUpdater__auto_num_lists = {}

        # Remember and return created list.
        self._FieldNumListLabelUpdater__auto_num_lists[key] = num_list
        return num_list

    def get_list_level_by_heading(self, lastHeadingListLevel: int) -> int:
        from aspose.words_foss.model.fields.fields.numbering.fieldnumlistlabelupdater import FieldNumListLabelUpdater

        if (
            self._FieldNumListLabelUpdater__paragraph_heading_list_level
            != FieldNumListLabelUpdater._FieldNumListLabelUpdater__invalid_list_level
        ):
            return self._FieldNumListLabelUpdater__paragraph_heading_list_level

        if lastHeadingListLevel != FieldNumListLabelUpdater._FieldNumListLabelUpdater__invalid_list_level:
            return lastHeadingListLevel + 1

        return 0

    def get_list_num_list(self, listDefName: str) -> List:
        # 1. If the ListDef name is not skipped, find and return the corresponding list.
        if stringutil.has_chars(listDefName):
            return self.get_list_num_list_core(listDefName)

        # 2. Return the last encountered list while current paragraph processing if any.
        if self._FieldNumListLabelUpdater__paragraph_list_num_base_list is not None:
            return self._FieldNumListLabelUpdater__paragraph_list_num_base_list

        # 3. Return the last encountered list while current numbering area processing if any.
        base_list = self._FieldNumListLabelUpdater__current_list_num_context.base_list
        if base_list is not None:
            return base_list

        # 4. Return the NumberDefault list by default.
        return self.get_list_num_list_core(self.list_num_number_list_def_name())

    def get_list_num_list_core(self, listDefName: str) -> List:

        # Try to find previously created LISTNUM list. Return if found.
        found = None
        if self._FieldNumListLabelUpdater__list_num_named_lists is not None:
            found = self._FieldNumListLabelUpdater__list_num_named_lists[listDefName]
        if found is not None:
            return found

        list_type = self.get_list_num_list_type(listDefName)
        if list_type == FieldNumListType.None_:
            # Get a persisted list of the document.
            found = self._FieldNumListLabelUpdater__document.lists[listDefName]
            if found is None:
                found = self.get_list_num_list_core(self.list_num_number_list_def_name())
        else:
            # Create LISTNUM list. We should use a single ListDef for all of the FIELDNUM lists.
            # Note, that it can be created together with the list if the field num list def is null,
            # so we need to remember the list's ListDef in this case.
            found = fieldnumlistfactory.create_list_num_list(
                self._FieldNumListLabelUpdater__document,
                self._FieldNumListLabelUpdater__field_num_list_def,
                list_type,
            )
            self._FieldNumListLabelUpdater__field_num_list_def = found.list_def

        # Create on the first demand.
        if self._FieldNumListLabelUpdater__list_num_named_lists is None:
            self._FieldNumListLabelUpdater__list_num_named_lists = StringToObjDictionary(False)

        # Remember and return received list.
        self._FieldNumListLabelUpdater__list_num_named_lists[listDefName] = found
        return found

    @staticmethod
    def get_list_num_list_type(listDefName: str) -> FieldNumListType:
        from aspose.words_foss.model.fields.fields.numbering.fieldnumlistlabelupdater import FieldNumListLabelUpdater

        field_num_list_def_names = FieldNumListLabelUpdater.current_language_field_num_list_def_names()

        if stringutil.equals_ignore_case(
            listDefName,
            field_num_list_def_names[FieldNumListLabelUpdater._FieldNumListLabelUpdater__list_num_number_list_def_name_index],
        ):
            return FieldNumListType.Number

        if stringutil.equals_ignore_case(
            listDefName,
            field_num_list_def_names[FieldNumListLabelUpdater._FieldNumListLabelUpdater__list_num_outline_list_def_name_index],
        ):
            return FieldNumListType.Outline

        if stringutil.equals_ignore_case(
            listDefName,
            field_num_list_def_names[FieldNumListLabelUpdater._FieldNumListLabelUpdater__list_num_legal_list_def_name_index],
        ):
            return FieldNumListType.Legal

        return FieldNumListType.None_

    def get_next_auto_num_list_number_state(self, list: List) -> ListNumberState:

        # Get a list level for the current paragraph and upper-normalize its value.
        level = self.get_list_level_by_heading(self._FieldNumListLabelUpdater__last_auto_num_heading_list_level)
        level = min(level, ListLevel.MaxLevels - 1)

        # AUTONUM list numbers are used for heading levels from the lowest one up to the given one;
        # the one-based indexing of the stored numbers shortcuts the InvalidListLevel handling.
        numbers = [0] * ListLevel.MaxLevels
        numbers[level] = self._FieldNumListLabelUpdater__auto_num_list_numbers[
            self._FieldNumListLabelUpdater__paragraph_heading_list_level + 1
        ]
        for i in range(level):
            numbers[i] = self._FieldNumListLabelUpdater__auto_num_list_numbers[i + 1]

        return ListNumberState(list, level, numbers)

    def get_next_list_num_list_number_state(self, field: FieldListNum, list: List) -> ListNumberState:
        from aspose.words_foss.model.fields.fields.numbering.fieldnumlistlabelupdater import FieldNumListLabelUpdater

        state = self._FieldNumListLabelUpdater__current_list_number_generator.get_current_list_number_state(list)
        next_level = self.get_paragraph_list_num_list_level(list)
        is_first_list_def_entry = (
            next_level == FieldNumListLabelUpdater._FieldNumListLabelUpdater__invalid_list_level
        )

        # 1. Use a list level override provided by the field's code if any.
        level = field.list_level_core
        if level < 0:
            if not is_first_list_def_entry:
                # 2. Use the next level to be applied calculated previously if any.
                level = next_level
            elif (list.list_def_id == fieldnumlistfactory.FieldNumListDefId) and (
                field.has_list_name
                or (self._FieldNumListLabelUpdater__current_list_num_context.base_list is None)
            ):
                # 3. Use the current paragraph's heading level in case when:
                #    - we deal with one of the predefined LISTNUM lists and
                #    - the field's code provides any ListDef name (even if it is not one of the
                #      predefined ones) or there is no list encountered while the current list
                #      numbering area processing.
                level = self.get_list_level_by_heading(
                    self._FieldNumListLabelUpdater__current_list_num_context.last_heading_list_level
                )
            else:
                # 4. If nothing above has triggered, use a stored value from a previous paragraph.
                level = state.list_num_start_at_level

        # If the current paragraph does not contain a LISTNUM break at this point then a list level
        # for the next entry should be increased by 1. If the specified list's ListDef is firstly met
        # after a LISTNUM break, set a list level for the next entry without increase.
        if (not self._FieldNumListLabelUpdater__paragraph_has_list_num_break) or is_first_list_def_entry:
            self.set_paragraph_list_num_list_level(
                list,
                level if self._FieldNumListLabelUpdater__paragraph_has_list_num_break else (level + 1),
            )

        # Advance the list numbering state.
        # If the current paragraph does not contain a LISTNUM break at this point, remember the list
        # level to use it in the next paragraph.
        state.next_item(list, level, not self._FieldNumListLabelUpdater__paragraph_has_list_num_break)

        # Use a list starting number override provided by the field's code if any.
        number = field.starting_number_core
        if number >= 0:
            state.set_number(number)

        return state

    @staticmethod
    def is_list_num_break(node: Node) -> bool:
        node_type = node.node_type
        if node_type == NodeType.Run:
            return not stringutil.contains_only_whitespaces(node.get_text())
        if node_type in (NodeType.BookmarkStart, NodeType.BookmarkEnd):
            # This needs further investigation: Maybe some other node types should be skipped too.
            return False
        return True

    @staticmethod
    def list_num_number_list_def_name() -> str:
        from aspose.words_foss.model.fields.fields.numbering.fieldnumlistlabelupdater import FieldNumListLabelUpdater

        names = FieldNumListLabelUpdater.current_language_field_num_list_def_names()
        return names[FieldNumListLabelUpdater._FieldNumListLabelUpdater__list_num_number_list_def_name_index]

    def process_auto_num_entry(self) -> None:
        from aspose.words_foss.model.fields.fields.numbering.fieldnumlistlabelupdater import FieldNumListLabelUpdater

        # Only the first occurance in paragraph should be considered.
        if self._FieldNumListLabelUpdater__paragraph_has_auto_num_field:
            return

        self._FieldNumListLabelUpdater__paragraph_has_auto_num_field = True

        # AUTONUMs which are contained only within the body numbering area correspond to a numbering state.
        if not self._FieldNumListLabelUpdater__paragraph_is_inside_body:
            return

        # Create on the first demand.
        if self._FieldNumListLabelUpdater__auto_num_list_numbers is None:
            self._FieldNumListLabelUpdater__auto_num_list_numbers = [0] * (ListLevel.MaxLevels + 1)

        # Increase AUTONUM list number for the current paragraph's heading level.
        # This is a place where LISTNUM fields affect AUTONUM fields.
        # Note, that a one-based index is used to access the paragraph heading level items.
        self._FieldNumListLabelUpdater__auto_num_list_numbers[
            self._FieldNumListLabelUpdater__paragraph_heading_list_level + 1
        ] += 1
        if (
            self._FieldNumListLabelUpdater__paragraph_heading_list_level
            != FieldNumListLabelUpdater._FieldNumListLabelUpdater__invalid_list_level
        ):
            # If we've encountered a non-InvalidListLevel heading level we should set to zero
            # the dependent AUTONUM list numbers.
            self._FieldNumListLabelUpdater__auto_num_list_numbers[
                FieldNumListLabelUpdater._FieldNumListLabelUpdater__invalid_list_level + 1
            ] = 0
            for i in range(self._FieldNumListLabelUpdater__paragraph_heading_list_level + 1, ListLevel.MaxLevels):
                self._FieldNumListLabelUpdater__auto_num_list_numbers[i + 1] = 0

    def process_paragraph(self, paragraph: Paragraph, isListLabelUpdated: bool, isInsideBody: bool) -> None:
        # Process current paragraph change.
        self.process_paragraph_heading_list_level(paragraph)

        # Set default values for per-paragraph member variables.
        self._FieldNumListLabelUpdater__paragraph_is_inside_body = isInsideBody
        self._FieldNumListLabelUpdater__paragraph_has_auto_num_field = False
        self._FieldNumListLabelUpdater__paragraph_has_list_num_break = False
        self._FieldNumListLabelUpdater__paragraph_last_list_num_field_end = None
        self._FieldNumListLabelUpdater__paragraph_list_num_base_list = None

        self.clear_paragraph_list_num_list_levels()

        # If the paragraph contains a list label and it is successfully updated then we should process it
        # like a LISTNUM entry before a LISTNUM break.
        if isListLabelUpdated:
            self._FieldNumListLabelUpdater__paragraph_list_num_base_list = paragraph.list_format.list_final
            self._FieldNumListLabelUpdater__current_list_num_context.base_list = (
                self._FieldNumListLabelUpdater__paragraph_list_num_base_list
            )

            if self._FieldNumListLabelUpdater__paragraph_list_num_base_list is not None:
                self.set_paragraph_list_num_list_level(
                    self._FieldNumListLabelUpdater__paragraph_list_num_base_list,
                    paragraph.list_format.list_level_number_final + 1,
                )

    def process_paragraph_list_num_entry(self, fieldEnd: FieldEnd, list: List) -> None:
        # Set the last LISTNUM field end.
        self._FieldNumListLabelUpdater__paragraph_last_list_num_field_end = fieldEnd

        # The list used to build the current LISTNUM entry's result should be stored to be reused in the current
        # paragraph if it does not contain a LISTNUM break at this point or we deal with the first LISTNUM entry
        # within the current paragraph.
        if (not self._FieldNumListLabelUpdater__paragraph_has_list_num_break) or (
            self._FieldNumListLabelUpdater__paragraph_list_num_base_list is None
        ):
            self._FieldNumListLabelUpdater__paragraph_list_num_base_list = list

        # The list used to build the current LISTNUM entry's result should be stored to be reused in a following
        # paragraph of the same numbering area only if the current paragraph does not contain a LISTNUM break
        # at this point.
        if not self._FieldNumListLabelUpdater__paragraph_has_list_num_break:
            self._FieldNumListLabelUpdater__current_list_num_context.base_list = list

    def process_paragraph_list_num_gap(self, fieldStart: FieldStart) -> None:
        # If the current paragraph has a LISTNUM break then there is nothing left to do, return.
        if self._FieldNumListLabelUpdater__paragraph_has_list_num_break:
            return

        # Process nodes of the gap to find a LISTNUM break.
        # Note, that the last LISTNUM field end can be null in case of the first LISTNUM entry,
        # in this case the gap between this entry and the start of the current paragraph is processed.
        node = fieldStart.previous_sibling
        while node is not self._FieldNumListLabelUpdater__paragraph_last_list_num_field_end:
            if self.is_list_num_break(node):
                self._FieldNumListLabelUpdater__paragraph_has_list_num_break = True
                break
            node = node.previous_sibling
from __future__ import annotations
from aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil_partial_part_1 import FieldRefUtil_partial_part_1
from aspose.words_foss.model.fields.fields.linksandreferences.fieldrefutil_partial_part_2 import FieldRefUtil_partial_part_2
from aspose.foundation.base.language import Language
from aspose.words_foss.model.lists.ilistlabelbuildbehaviour import IListLabelBuildBehaviour
from aspose.words_foss.model.nodes.manipulation.nodereplacer import NodeReplacer
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import languageonly
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.nodes.fieldchar import FieldChar
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.fieldextractor import FieldExtractor
    from aspose.words_foss.model.fields.fields.numbering.fieldnumutil import FieldNumUtil
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.lists.listnumberstate import ListNumberState
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.nodeenumerator import NodeEnumerator
    from aspose.words_foss.model.nodes.navigation.nodefinder import NodeFinder
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.text.specialchar import SpecialChar
else:
    languageonly = _lazy_import(globals(), 'languageonly', 'aspose.foundation.base', 'languageonly')
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    FieldExtractor = _lazy_import(globals(), 'FieldExtractor', 'aspose.words_foss.model.fields.fieldextractor', 'FieldExtractor')
    FieldNumUtil = _lazy_import(globals(), 'FieldNumUtil', 'aspose.words_foss.model.fields.fields.numbering.fieldnumutil', 'FieldNumUtil')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    NodeEnumerator = _lazy_import(globals(), 'NodeEnumerator', 'aspose.words_foss.model.nodes.navigation.nodeenumerator', 'NodeEnumerator')
    NodeFinder = _lazy_import(globals(), 'NodeFinder', 'aspose.words_foss.model.nodes.navigation.nodefinder', 'NodeFinder')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')


class FieldRefUtil(FieldRefUtil_partial_part_1, FieldRefUtil_partial_part_2):

    class FieldRefListLabelBuildBehaviour(IListLabelBuildBehaviour):
        Instance: IListLabelBuildBehaviour

        def __init__(self) -> None:
            pass

        def finalize_list_label_length(self, listLabelLength: int) -> int:
            return listLabelLength

        @staticmethod
        def is_delimiter_char(c: str) -> bool:
            return c in ('{', '}', '[', ']', '(', ')', '\\', '|', '/', '-', ':', ';', '.', ',')

        def normalize_number_style(self, numberStyle: NumberStyle) -> NumberStyle:
            return numberStyle

        def notify_list_number_appended(self, listLabelLength: int) -> None:
            # Nothing to do.
            pass

        def should_append_not_list_number_char(self, c: str) -> bool:
            return self.is_delimiter_char(c)

    class FormFieldSpecialCharReplacer(NodeReplacer):

        def __init__(self, fieldRefSeparator: FieldSeparator, fieldRefEnd: FieldEnd) -> None:
            super().__init__(NodeType.FieldSeparator, NodeType.FieldEnd)
            self.__field_ref_separator: FieldSeparator = fieldRefSeparator
            self.__field_ref_end: FieldEnd = fieldRefEnd
            self.__last_separator: FieldSeparator | None = None

        def collect_clone(self, source: Node, clone: Node) -> None:
            field_char: FieldChar = source
            if field_char.field_type != FieldType.FieldFormTextInput:
                return
            super().collect_clone(source, clone)

        def finalize_replace(self) -> None:
            super().finalize_replace()
            if self.__last_separator is not None:
                self.replace_special_chars_in_range(self.__last_separator, self.__field_ref_end)

        @staticmethod
        def find_special_chars(start: Node, end: Node) -> list[SpecialChar]:
            result_range = NodeRange(start, False, end, False)
            result: list[SpecialChar] | None = None
            with NodeEnumerator(result_range) as node_enumerator:
                while node_enumerator.move_to_next_node():
                    if node_enumerator.current_node.node_type != NodeType.SpecialChar:
                        continue
                    special_char: SpecialChar = node_enumerator.current_node
                    if special_char.get_text() != controlchar.DefaultTextInput:
                        continue
                    if result is None:
                        result = []
                    result.append(special_char)
            return result

        def replace_collected_node(self, node: Node) -> None:
            field_char: FieldChar = node
            node_type = field_char.node_type
            if node_type == NodeType.FieldSeparator:
                self.__last_separator = field_char
            elif node_type == NodeType.FieldEnd:
                if self.__last_separator is None:
                    self.__last_separator = self.__field_ref_separator
                self.replace_special_chars_in_range(self.__last_separator, field_char)
                self.__last_separator = None
            else:
                pass

        @staticmethod
        def replace_special_chars_in_range(start: Node, end: Node) -> None:
            special_chars = FieldRefUtil.FormFieldSpecialCharReplacer.find_special_chars(start, end)
            if special_chars is None:
                return
            for special_char in special_chars:
                new_run = Run(
                    special_char.document,
                    controlchar.Space,
                    attrcollectionextension.clone(special_char.run_pr))
                special_char.parent_node.insert_before(new_run, special_char)
                special_char.remove()

    class RelativePositionTranslator:

        @staticmethod
        def translate(language: int, above: bool) -> str:
            language_only = languageonly.to_language_only(language)
            if language_only == languageonly.Afrikaans:
                return "hierbo" if above else "hieronder"
            if language_only == languageonly.Armenian:
                return "վեռժում" if above else "նեռքժում"
            if language_only == languageonly.Azeri:
                if language == Language.AzeriCyrillic:
                    return "јухары" if above else "ашағы"
                return "yuxarı" if above else "aşağı"
            if language_only == languageonly.Basque:
                return "goian" if above else "behean"
            if language_only == languageonly.Belarusian:
                return "вышэй" if above else "ніжэй"
            if language_only == languageonly.Bulgarian:
                return "отгоре" if above else "отдолу"
            if language_only == languageonly.Catalan:
                return "a dalt" if above else "més avail"
            if language_only == languageonly.Chinese:
                if language == Language.ChineseChina:
                    return "见上方" if above else "见下方"
                return "如上" if above else "如下"
            if language_only == languageonly.Croatian:
                return "gore" if above else "dolje"
            if language_only == languageonly.Czech:
                return "nahoře" if above else "dole"
            if language_only == languageonly.Danish:
                return "ovenfor" if above else "nedenfor"
            if language_only == languageonly.Dutch:
                return "hierboven" if above else "hieronder"
            if language_only == languageonly.Estonian:
                return "ülalpool" if above else "allpool"
            if language_only == languageonly.Finnish:
                return "yllä" if above else "alla"
            if language_only == languageonly.French:
                return "ci-dessus" if above else "ci-dessous"
            if language_only == languageonly.Georgian:
                return "ზემოთ" if above else "ქვემოთ"
            if language_only == languageonly.German:
                return "oben" if above else "unten"
            if language_only == languageonly.Greek:
                return "παραπάνω" if above else "παρακάτω"
            if language_only == languageonly.Hungarian:
                return "előbb" if above else "alább"
            if language_only == languageonly.Italian:
                return "più sopra" if above else "più sotto"
            if language_only == languageonly.Japanese:
                return "上の" if above else "下の"
            if language_only == languageonly.Kazakh:
                return "жоғарғы" if above else "төменгі"
            if language_only == languageonly.Kiswahili:
                return "juu ya" if above else "chini ya"
            if language_only == languageonly.Korean:
                return "위참조" if above else "아래참조"
            if language_only == languageonly.Latvian:
                return "virs" if above else "zem"
            if language_only == languageonly.Lithuanian:
                return "aukščiau" if above else "žemiau"
            if language_only == languageonly.Malay:
                return "Atas" if above else "Bawah"
            if language_only == languageonly.Norwegian:
                return "ovenfor" if above else "nedenfor"
            if language_only == languageonly.Polish:
                return "wyżej" if above else "niżej"
            if language_only == languageonly.Portuguese:
                return "acima" if above else "abaixo"
            if language_only == languageonly.Romanian:
                return "deasupra" if above else "dedesubt"
            if language_only == languageonly.Russian:
                return "выше" if above else "ниже"
            if language_only == languageonly.Slovak:
                return "vyššie" if above else "nižšie"
            if language_only == languageonly.Slovenian:
                return "zgoraj" if above else "spodaj"
            if language_only == languageonly.Spanish:
                return "más atrás" if above else "más adelante"
            if language_only == languageonly.Swedish:
                return "ovan" if above else "nedan"
            if language_only == languageonly.Tatar:
                return "өск" if above else "аска"
            if language_only == languageonly.Turkish:
                return "üst" if above else "alt"
            if language_only == languageonly.Ukrainian:
                return "вище" if above else "нижче"
            return "above" if above else "below"

    @staticmethod
    def extract_list_num_fields(paragraph: Paragraph) -> list[Field]:
        return FieldExtractor.extract_to_collection(paragraph, False, FieldType.FieldListNum)

    @staticmethod
    def get_field_list_number_state(field: Field) -> ListNumberState:
        if field is None:
            return None
        return FieldNumUtil.get_field_list_number_state(field)

    @staticmethod
    def get_first_field(fields: list[Field]) -> Field:
        if len(fields) == 0:
            return None
        return fields[0]

    @staticmethod
    def get_list_label_build_behaviour(suppressNonDelimiters: bool) -> IListLabelBuildBehaviour:
        if suppressNonDelimiters:
            return FieldRefUtil.FieldRefListLabelBuildBehaviour.Instance
        return None

    @staticmethod
    def get_list_num_field_from_paragraph(paragraph: Paragraph) -> Field:
        fields = FieldExtractor.extract_to_collection(paragraph, False, FieldType.FieldListNum)
        return FieldRefUtil.get_first_field(fields)

    @staticmethod
    def get_list_num_field_from_paragraph_inside_bookmark(bookmark: Bookmark, fields: list[Field]) -> Field:
        if len(fields) == 0:
            return None
        if bookmark is None:
            return None
        range_field_starts = NodeFinder.find_nodes(bookmark.get_node_range(), NodeType.FieldStart)
        for field in fields:
            if field.start in range_field_starts:
                return field
        return None

    @staticmethod
    def get_list_num_field_from_paragraph_with_bookmark(bookmark: Bookmark, fields: list[Field]) -> Field:
        if len(fields) == 0:
            return None
        if bookmark is None:
            return None
        for field in fields:
            field_bookmarks = NodeFinder.find_nodes(field.get_field_range(), NodeType.BookmarkStart)
            if bookmark.bookmark_start in field_bookmarks:
                return field
        return None

    @staticmethod
    def get_paragraph_list_number_state_from_list_num_field(paragraph: Paragraph) -> ListNumberState:
        # WORDSNET-11690 MS Word considers the LISTNUM fields in referenced paragraph.
        field = FieldRefUtil.get_list_num_field_from_paragraph(paragraph)
        return FieldRefUtil.get_field_list_number_state(field)


FieldRefUtil.FieldRefListLabelBuildBehaviour.Instance = FieldRefUtil.FieldRefListLabelBuildBehaviour()
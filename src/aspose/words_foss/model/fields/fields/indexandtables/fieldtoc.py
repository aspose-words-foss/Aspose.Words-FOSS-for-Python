from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc_partial_part_1 import FieldToc_partial_part_1
from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc_partial_part_2 import FieldToc_partial_part_2
from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc_partial_part_3 import FieldToc_partial_part_3
from aspose.words_foss.model.fields.fields.indexandtables.fieldtoc_partial_part_4 import FieldToc_partial_part_4
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss.model.fields.ifieldfakeresultnodemodifier import IFieldFakeResultNodeModifier
from aspose.words_foss.model.fields.fields.indexandtables.toc.itocentryextractoroptions import ITocEntryExtractorOptions
from aspose.words_foss.model.nodes.manipulation.nodereplacer import NodeReplacer
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.run import Run
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtointdictionary import StringToIntDictionary
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil import FieldIndexAndTablesUtil
    from aspose.words_foss.model.fields.fields.indexandtables.toc.levelrange import LevelRange
    from aspose.words_foss.model.nodes.nodeutil import has_ancestor
    from aspose.words_foss.model.fields.fieldcode.translation.stylenametranslator import get_invariant_style_name
    from aspose.words_foss.model.fields.fields.indexandtables.toc.tocentryextractor import TocEntryExtractor
else:
    StringToIntDictionary = _lazy_import(globals(), 'StringToIntDictionary', 'aspose.foundation.collections.auto.stringtointdictionary', 'StringToIntDictionary')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    FieldIndexAndTablesUtil = _lazy_import(globals(), 'FieldIndexAndTablesUtil', 'aspose.words_foss.model.fields.fields.indexandtables.fieldindexandtablesutil', 'FieldIndexAndTablesUtil')
    LevelRange = _lazy_import(globals(), 'LevelRange', 'aspose.words_foss.model.fields.fields.indexandtables.toc.levelrange', 'LevelRange')
    has_ancestor = _lazy_import(globals(), 'has_ancestor', 'aspose.words_foss.model.nodes.nodeutil', 'has_ancestor')
    get_invariant_style_name = _lazy_import(globals(), 'get_invariant_style_name', 'aspose.words_foss.model.fields.fieldcode.translation.stylenametranslator', 'get_invariant_style_name')
    TocEntryExtractor = _lazy_import(globals(), 'TocEntryExtractor', 'aspose.words_foss.model.fields.fields.indexandtables.toc.tocentryextractor', 'TocEntryExtractor')

if TYPE_CHECKING:
    from aspose.words_foss.model.bookmarks.bookmark import Bookmark
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.math.officemath import OfficeMath
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.styles.stylecollection import StyleCollection


class FieldToc(FieldToc_partial_part_1, FieldToc_partial_part_2, FieldToc_partial_part_3, FieldToc_partial_part_4, Field, IFieldCodeTokenInfoProvider):
    _FieldToc__captionless_table_of_figures_label_switch: str = "\\a"
    _FieldToc__bookmark_name_switch: str = "\\b"
    _FieldToc__table_of_figures_label_switch: str = "\\c"
    _FieldToc__sequence_separator_switch: str = "\\d"
    _FieldToc__entry_identifier_switch: str = "\\f"
    _FieldToc__insert_hyperlinks_switch: str = "\\h"
    _FieldToc__entry_level_range_switch: str = "\\l"
    _FieldToc__page_number_omitting_level_range_switch: str = "\\n"
    _FieldToc__heading_level_range_switch: str = "\\o"
    _FieldToc__entry_separator_switch: str = "\\p"
    _FieldToc__prefixed_sequence_identifier_switch: str = "\\s"
    _FieldToc__custom_styles_switch: str = "\\t"
    _FieldToc__use_paragraph_outline_level_switch: str = "\\u"
    _FieldToc__preserve_tabs_switch: str = "\\w"
    _FieldToc__preserve_line_breaks_switch: str = "\\x"
    _FieldToc__hide_in_web_layout_switch: str = "\\z"
    _FieldToc__page_number_placeholder: str = "?"
    _FieldToc__is_extra_para_was_added: bool = False

    @property
    def bookmark_name(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__bookmark_name_switch)

    @bookmark_name.setter
    def bookmark_name(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__bookmark_name_switch, value)

    @property
    def captionless_table_of_figures_label(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__captionless_table_of_figures_label_switch)

    @captionless_table_of_figures_label.setter
    def captionless_table_of_figures_label(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__captionless_table_of_figures_label_switch, value)

    @property
    def table_of_figures_label(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__table_of_figures_label_switch)

    @table_of_figures_label.setter
    def table_of_figures_label(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__table_of_figures_label_switch, value)

    @property
    def use_paragraph_outline_level(self) -> bool:
        return self.field_code_cache.has_switch(self.__use_paragraph_outline_level_switch)

    @use_paragraph_outline_level.setter
    def use_paragraph_outline_level(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__use_paragraph_outline_level_switch, value)

    class FieldFakeResultNodeModifierAdapter(IFieldFakeResultNodeModifier):
        def __init__(self, attributeModifier: INodeModifier) -> None:
            self.__attribute_modifier: INodeModifier = attributeModifier

        def modify(self, node: Node) -> None:
            self.__attribute_modifier.modify(node, node, False, None)

    class OfficeMathReplacer(NodeReplacer):
        def __init__(self) -> None:
            super().__init__(NodeType.OfficeMath)

        def collect_clone(self, source: Node, clone: Node) -> None:
            if not source.is_top_level:
                return
            super().collect_clone(source, clone)

        @staticmethod
        def linearize_office_math(officeMath: OfficeMath) -> None:
            if officeMath.can_insert(Run(officeMath.document)):
                runs = officeMath.get_child_nodes(NodeType.Run, True).to_array()
                officeMath.remove_all_children()
                for run in runs:
                    officeMath.append_child(run)
            else:
                for child_office_math in officeMath.get_child_nodes(NodeType.OfficeMath, False):
                    FieldToc.OfficeMathReplacer.linearize_office_math(child_office_math)

        def replace_collected_node(self, node: Node) -> None:
            FieldToc.OfficeMathReplacer.linearize_office_math(node)

    class ParsedFieldToc(ITocEntryExtractorOptions):
        def __init__(self, field: FieldToc, entryLevelRange: LevelRange, headingLevelRange: LevelRange, pageNumberOmittingLevelRange: LevelRange) -> None:
            self.__field: FieldToc = field
            self.__custom_styles_to_levels_map: StringToIntDictionary = FieldToc.ParsedFieldToc.parse_custom_styles(field)
            self.__toc_entry_level_range = entryLevelRange
            self.__heading_level_range = headingLevelRange
            self.__page_number_omitting_level_range = pageNumberOmittingLevelRange
            self.__entry_type = FieldIndexAndTablesUtil.get_toc_entry_type(field.field_code_cache, FieldToc._FieldToc__entry_identifier_switch)
            self.__is_bookmark_range_specified = self.has_switch(FieldToc._FieldToc__bookmark_name_switch)
            self.__include_toc_entry_fields = self.has_switch(FieldToc._FieldToc__entry_identifier_switch)
            self.__is_entry_level_range_specified = self.has_switch(FieldToc._FieldToc__entry_level_range_switch)
            self.__is_table_of_figures = self.has_switch(FieldToc._FieldToc__captionless_table_of_figures_label_switch) or self.has_switch(FieldToc._FieldToc__table_of_figures_label_switch)
            self.__is_heading_level_range_specified = self.has_switch(FieldToc._FieldToc__heading_level_range_switch)
            self.__are_custom_styles_specified = self.has_switch(FieldToc._FieldToc__custom_styles_switch)
            self.__use_paragraph_outline_level = field.use_paragraph_outline_level
            self.__table_of_figures_label = field.table_of_figures_label
            self.__captionless_table_of_figures_label = field.captionless_table_of_figures_label
            self.__end = field.end
            self.__start = field.start
            if not self.__include_toc_entry_fields and field.field_code_cache.get_switch_argument(FieldToc._FieldToc__entry_level_range_switch) is None:
                self.__toc_entry_level_range = LevelRange.EmptyRange

        @property
        def are_custom_styles_specified(self) -> bool:
            return self.__are_custom_styles_specified

        @property
        def captionless_table_of_figures_label(self) -> str:
            return self.__captionless_table_of_figures_label

        @property
        def end(self) -> FieldEnd:
            return self.__end

        @property
        def entry_type(self) -> int:
            return self.__entry_type

        def get_level_for_custom_style(self, paragraph: Paragraph, style: Style) -> int:
            if self.__use_paragraph_outline_level:
                outline_level = TocEntryExtractor.get_paragraph_level_from_outline_level(paragraph)
                if not LevelRange.is_level_valid(outline_level):
                    return LevelRange.InvalidLevel
            level = self.__custom_styles_to_levels_map[style.name]
            if not StringToIntDictionary.is_null_substitute(level):
                return level
            style_aliases = style.get_aliases_internal()
            for style_alias in style_aliases:
                level = self.__custom_styles_to_levels_map[style_alias]
                if not StringToIntDictionary.is_null_substitute(level):
                    return level
            return LevelRange.InvalidLevel

        def get_range_bookmark(self) -> Bookmark:
            if self.__field.bookmark_name is None:
                return None
            bookmark = self.__field.document.range.bookmarks[self.__field.bookmark_name]
            if bookmark is None:
                return None
            bookmark_is_in_section_body = has_ancestor(bookmark.bookmark_start, NodeType.Body) and has_ancestor(bookmark.bookmark_end, NodeType.Body)
            return bookmark if bookmark_is_in_section_body else None

        @overload
        @staticmethod
        def has_style(styles: StyleCollection, styleName: str, invariantStyleName: str, /) -> bool: ...
        @overload
        @staticmethod
        def has_style(styles: StyleCollection, name: str, /) -> bool: ...
        @staticmethod
        def has_style(styles: StyleCollection, styleName: str, invariantStyleName: str = ..., /) -> bool:
            if invariantStyleName is ...:
                if not styleName:
                    return False
                return styles[styleName] is not None
            return FieldToc.ParsedFieldToc.has_style(styles, styleName) or FieldToc.ParsedFieldToc.has_style(styles, invariantStyleName)

        def has_switch(self, switchName: str) -> bool:
            return self.__field.field_code_cache.has_switch(switchName)

        @property
        def heading_level_range(self) -> LevelRange:
            return self.__heading_level_range

        @property
        def include_ref_doc_fields(self) -> bool:
            return True

        @property
        def include_toc_entry_fields(self) -> bool:
            return self.__include_toc_entry_fields

        @property
        def is_bookmark_range_specified(self) -> bool:
            return self.__is_bookmark_range_specified

        @property
        def is_entry_level_range_specified(self) -> bool:
            return self.__is_entry_level_range_specified

        @property
        def is_heading_level_range_specified(self) -> bool:
            return self.__is_heading_level_range_specified

        @property
        def is_table_of_figures(self) -> bool:
            return self.__is_table_of_figures

        @overload
        @staticmethod
        def map_custom_style_to_level(result: StringToIntDictionary, styleName: str, invariantStyleName: str, styleLevel: int, /) -> None: ...
        @overload
        @staticmethod
        def map_custom_style_to_level(result: StringToIntDictionary, styleName: str, styleLevel: int, /) -> None: ...
        @staticmethod
        def map_custom_style_to_level(result: StringToIntDictionary, styleName: str, invariantStyleName: str | int, styleLevel: int = ..., /) -> None:
            if styleLevel is ...:
                style_level = invariantStyleName
                if not styleName:
                    return
                if not result.contains_key(styleName):
                    result.add(styleName, style_level)
                return
            FieldToc.ParsedFieldToc.map_custom_style_to_level(result, styleName, styleLevel)
            FieldToc.ParsedFieldToc.map_custom_style_to_level(result, invariantStyleName, styleLevel)

        @property
        def page_number_omitting_level_range(self) -> LevelRange:
            return self.__page_number_omitting_level_range

        @overload
        @staticmethod
        def parse_custom_styles(field: FieldToc, /) -> StringToIntDictionary: ...
        @overload
        @staticmethod
        def parse_custom_styles(result: StringToIntDictionary, field: Field, customStylesParts: list[str], /) -> None: ...
        @staticmethod
        def parse_custom_styles(field: FieldToc | StringToIntDictionary, field_2: Field = ..., customStylesParts: list[str] = ..., /) -> StringToIntDictionary | None:
            if field_2 is ...:
                result = StringToIntDictionary(False)
                separator = field.fetch_document().field_options.custom_toc_style_separator
                if not separator:
                    separator = formatterpal.get_list_separator_current()
                for custom_styles in field.field_code_cache.get_switch_arguments_as_strings(FieldToc._FieldToc__custom_styles_switch):
                    if not custom_styles:
                        continue
                    custom_styles_parts = [part for part in custom_styles.split(separator) if part != ""]
                    FieldToc.ParsedFieldToc.parse_custom_styles(result, field, custom_styles_parts)
                return result
            result = field
            implicit_style_level = LevelRange.MinLevel
            styles = field_2.document.styles
            i = 0
            while i < len(customStylesParts):
                style_name = customStylesParts[i].strip()
                invariant_style_name = get_invariant_style_name(style_name)
                if i == len(customStylesParts) - 1:
                    FieldToc.ParsedFieldToc.map_custom_style_to_level(result, style_name, invariant_style_name, 1)
                    return None
                style_level_string = customStylesParts[i + 1].strip()
                style_level = formatterpal.try_parse_int_portion(style_level_string)
                if LevelRange.is_level_valid(style_level):
                    i += 1
                    implicit_style_level = LevelRange.MaxLevel
                elif FieldToc.ParsedFieldToc.has_style(styles, style_name, invariant_style_name):
                    style_level = implicit_style_level
                    if implicit_style_level < LevelRange.MaxLevel:
                        implicit_style_level += 1
                if LevelRange.is_level_valid(style_level):
                    FieldToc.ParsedFieldToc.map_custom_style_to_level(result, style_name, invariant_style_name, style_level)
                i += 1
            return None

        @staticmethod
        def parse_switch_level_range(field: Field, switchName: str) -> LevelRange:
            if not field.field_code_cache.has_switch(switchName):
                return LevelRange.MaxRange
            argument = field.field_code_cache.get_switch_argument(switchName)
            if argument is None:
                return LevelRange.MaxRange
            return LevelRange.try_parse(argument.get_normalized_text())

        @property
        def skip_tables(self) -> bool:
            return False

        @property
        def start(self) -> FieldStart:
            return self.__start

        @property
        def table_of_figures_label(self) -> str:
            return self.__table_of_figures_label

        @property
        def toc_entry_level_range(self) -> LevelRange:
            return self.__toc_entry_level_range

        @staticmethod
        def try_parse(field: FieldToc) -> FieldToc.ParsedFieldToc:
            entry_level_range = FieldToc.ParsedFieldToc.parse_switch_level_range(field, FieldToc._FieldToc__entry_level_range_switch)
            if entry_level_range is None:
                return None
            heading_level_range = FieldToc.ParsedFieldToc.parse_switch_level_range(field, FieldToc._FieldToc__heading_level_range_switch)
            if heading_level_range is None:
                return None
            page_number_omitting_level_range = FieldToc.ParsedFieldToc.parse_switch_level_range(field, FieldToc._FieldToc__page_number_omitting_level_range_switch)
            if page_number_omitting_level_range is None:
                return None
            return FieldToc.ParsedFieldToc(field, entry_level_range, heading_level_range, page_number_omitting_level_range)

        @property
        def use_paragraph_outline_level(self) -> bool:
            return self.__use_paragraph_outline_level
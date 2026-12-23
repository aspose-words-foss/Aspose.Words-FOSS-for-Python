from __future__ import annotations
from typing import overload

from aspose.words_foss.model.lists.listfactory import CourierFont
from aspose.words_foss.model.lists.list import List
from aspose.words_foss.rw.markdown.markdownutil import ListStyleName, QuoteStyleName
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import paraattr
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.bulletlistitemblock import BulletListItemBlock
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.lists.listfactory import create_list
    from aspose.words_foss.rw.markdown.listitemblock import ListItemBlock
    from aspose.words_foss.model.lists.listlevelalignment import ListLevelAlignment
    from aspose.words_foss.model.lists.listlevelinitializer import init_number_list_level
    from aspose.words_foss.rw.markdown.listmarker import ListMarker
    from aspose.words_foss.model.lists.listtemplate import ListTemplate
    from aspose.words_foss.model.lists.listtype import ListType
    from aspose.words_foss.rw.markdown.markdownutil import list_marker_to_char
    from aspose.words_foss.rw.markdown.markdownutil import to_list_marker
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.styles.style import Style
else:
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    create_list = _lazy_import(globals(), 'create_list', 'aspose.words_foss.model.lists.listfactory', 'create_list')
    ListItemBlock = _lazy_import(globals(), 'ListItemBlock', 'aspose.words_foss.rw.markdown.listitemblock', 'ListItemBlock')
    ListLevelAlignment = _lazy_import(globals(), 'ListLevelAlignment', 'aspose.words_foss.model.lists.listlevelalignment', 'ListLevelAlignment')
    init_number_list_level = _lazy_import(globals(), 'init_number_list_level', 'aspose.words_foss.model.lists.listlevelinitializer', 'init_number_list_level')
    ListMarker = _lazy_import(globals(), 'ListMarker', 'aspose.words_foss.rw.markdown.listmarker', 'ListMarker')
    ListTemplate = _lazy_import(globals(), 'ListTemplate', 'aspose.words_foss.model.lists.listtemplate', 'ListTemplate')
    ListType = _lazy_import(globals(), 'ListType', 'aspose.words_foss.model.lists.listtype', 'ListType')
    list_marker_to_char = _lazy_import(globals(), 'list_marker_to_char', 'aspose.words_foss.rw.markdown.markdownutil', 'list_marker_to_char')
    to_list_marker = _lazy_import(globals(), 'to_list_marker', 'aspose.words_foss.rw.markdown.markdownutil', 'to_list_marker')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')


def _int32(value: int) -> int:
    return ((value + 2 ** 31) & 0xFFFFFFFF) - 2 ** 31


def _checked_index(xs: list, index: int) -> int:
    if not 0 <= index < len(xs):
        raise ArgumentOutOfRangeException()
    return index


class MarkdownReaderContext_partial_part_1:
    def apply_list(self, paraPr: ParaPr, block: Block) -> None:
        list_item_block = block if isinstance(block, ListItemBlock) else None
        if list_item_block is None:
            list_item_block = block.get_parent(BlockType.BulletListItem, BlockType.OrderedListItem)

        if list_item_block is not None:
            self.set_list(paraPr, block, list_item_block)
        else:
            self.remove_list(paraPr)

    def create_bullet_list(self, marker: ListMarker) -> List:
        list_ = create_list(self._MarkdownReaderContext__builder.document.lists, ListTemplate.BulletDefault)
        list_.list_levels[0].run_pr.set_symbol_fonts(CourierFont)

        bullet = list_marker_to_char(marker)
        list_.list_levels[0].number_format = bullet

        if marker == ListMarker.None_:
            for i in range(1, 9):
                list_.list_levels[i].number_format = bullet

        return list_

    def decorate_bullet_list(self, style: Style, block: BulletListItemBlock) -> None:
        list_ = self.fetch_bullet_list(block.marker)
        style.para_pr.list_id = list_.list_id
        style.para_pr.list_level = block.get_level()

    def fetch_bullet_list(self, marker: ListMarker) -> List:
        list_ = self.get_bullet_list(marker)
        if list_ is None:
            list_ = self.create_bullet_list(marker)
            self.bullet_marker_to_list.add(int(marker), list_)

        return list_

    def fetch_ordered_list(self, listItemBlock: ListItemBlock) -> List:

        list_ = self.get_ordered_list(listItemBlock)
        if list_ is None:
            list_ = self._MarkdownReaderContext__builder.document.lists.add_empty(ListType.HybridMultiLevel)
            self._MarkdownReaderContext__list_containers.add(list_.list_id, listItemBlock.get_list_container())

        level = listItemBlock.get_level()
        list_level = list_.list_levels[level]
        if len(list_level.number_format) == 0:
            self.init_ordered_list_level(list_, level, listItemBlock)

        return list_

    def get_bullet_list(self, marker: ListMarker) -> List:
        list_ = self.bullet_marker_to_list[int(marker)]
        return None if IntToObjDictionary.is_null_substitute(list_) else list_

    @overload
    def get_existing_style(self, block: Block, baseStyle: Style, /) -> Style: ...
    @overload
    def get_existing_style(self, block: Block, baseStyle: Style, styleName: str, listLevel: int, /) -> Style: ...
    def get_existing_style(self, block: Block, baseStyle: Style, styleName: str = ..., listLevel: int = ..., /) -> Style:
        if styleName is ...:
            list_level = -1
            if block.type_ == BlockType.Quote:
                style_name = QuoteStyleName
            elif block.type_ == BlockType.BulletListItem or block.type_ == BlockType.OrderedListItem:
                style_name = ListStyleName
                list_level = block.get_level()
            else:
                return None
        else:
            style_name = styleName
            list_level = listLevel


        for existing_style in self._MarkdownReaderContext__blocks_chain_hashcode_to_style.values:
            if existing_style.name.startswith(style_name) and existing_style.get_base_style() is baseStyle:
                list_ = existing_style.get_list_internal()

                # Block and style has no list, so it is suitable.
                if list_level == -1 and list_ is None:
                    return existing_style

                # Both: block and style has list. Check they are suitable.
                if list_level != -1 and list_ is not None:
                    style_list_level = int(existing_style.para_pr.fetch_attr(paraattr.ListLevel))
                    if ((style_list_level == list_level or block.type_ == BlockType.BulletListItem)
                            and self.is_suitable_list(list_, block)):
                        return existing_style

        return None

    @staticmethod
    def get_hash_code(block: Block, initialHashCodeValue: int) -> int:
        block_type = block.type_
        if block_type == BlockType.AtxHeading or block_type == BlockType.SetextHeading:
            hash_code = int(block_type)
            hash_code = _int32(hash_code * 397) ^ block.level
        elif block_type == BlockType.HtmlTag:
            hash_code = int(block_type)
            hash_code = _int32(hash_code * 397) ^ block.heading_tag_level
        elif block_type == BlockType.BulletListItem or block_type == BlockType.OrderedListItem:
            hash_code = int(block_type)
            hash_code = _int32(hash_code * 397) ^ block.start_at
            hash_code = _int32(hash_code * 397) ^ int(block.marker)
            hash_code = _int32(hash_code * 397) ^ block.get_level()
        elif block_type == BlockType.FencedCode:
            hash_code = int(block_type)
            hash_code = _int32(hash_code * 397) ^ _int32(hash(block.info))
        elif block_type == BlockType.HorizontalRule:
            hash_code = int(BlockType.Paragraph)
        else:
            hash_code = int(block_type)

        return _int32(initialHashCodeValue * 397) ^ hash_code

    def get_ordered_list(self, listItemBlock: ListItemBlock) -> List:

        list_level = listItemBlock.get_level()

        # Check list for the listItemBlock level was already created.
        level_lists = self._MarkdownReaderContext__level_lists
        list_ = level_lists[_checked_index(level_lists, list_level)]

        # If it was not created for that level, then check previous level.
        if list_ is None and list_level > 0:
            list_ = level_lists[_checked_index(level_lists, list_level - 1)]

        # Check the list is suitable for the specified list item block.
        if not self.is_suitable_list(list_, listItemBlock):
            return None

        return list_

    @staticmethod
    def init_ordered_list_level(list: List, level: int, listItemBlock: ListItemBlock) -> None:

        level_indent = 720 * (level + 1)
        number_format = chr(level & 0xFFFF) + list_marker_to_char(listItemBlock.marker)
        init_number_list_level(list, level, NumberStyle.Arabic, number_format,
                               ListLevelAlignment.Left, level_indent, level_indent, -360)

        list.list_levels[level].start_at = listItemBlock.start_at

    def is_suitable_list(self, list: List, listItemBlock: ListItemBlock) -> bool:
        if list is None:
            return False

        # There cannot be different containers for the same list.
        if (listItemBlock.type_ == BlockType.OrderedListItem
                and listItemBlock.get_list_container() is not self._MarkdownReaderContext__list_containers[list.list_id]):
            return False

        # For a bullet list item, the marker (and other info) should be obtained from the very first level.
        level = listItemBlock.get_level() if listItemBlock.type_ == BlockType.OrderedListItem else 0
        list_level = list.list_levels[level]

        # Check the level was not initialized yet.
        if len(list_level.number_format) == 0:
            return True

        marker = to_list_marker(list_level.number_format[len(list_level.number_format) - 1])
        if listItemBlock.marker != marker:
            return False

        # For the very first block in level it is also important to start at the value specified for this level.
        if (listItemBlock.type_ == BlockType.OrderedListItem
                and listItemBlock.is_level_start and list_level.start_at != listItemBlock.start_at):
            return False

        return True

    def remove_list(self, paraPr: ParaPr) -> None:
        list_id = int(paraPr.fetch_attr(paraattr.ListId))
        if list_id != 0:
            self._MarkdownReaderContext__list_containers.remove(list_id)

        paraPr.remove(paraattr.ListId)
        paraPr.remove(paraattr.ListLevel)

    def set_list(self, paraPr: ParaPr, block: Block, listItemBlock: ListItemBlock) -> None:
        b = block
        if block.type_ == BlockType.HtmlTag and block.is_para_or_heading:
            b = block.get_parent(BlockType.Paragraph)

        # Try to mimic non-visible list marker of the spec editor in Word by writing
        # the blank number format for leaf blocks. It seems no matter which number style to
        # use in this case, as it is blank, so always apply a bullet list.
        if (((b.parent is not listItemBlock) or not b.is_first_child) and b is not listItemBlock):
            marker = ListMarker.None_
        else:
            marker = listItemBlock.marker

        if marker == ListMarker.Dot or marker == ListMarker.Parenthesis:
            list_ = self.fetch_ordered_list(listItemBlock)
        else:
            list_ = self.fetch_bullet_list(marker)

        list_level = listItemBlock.get_level()
        if marker != ListMarker.None_:
            level_lists = self._MarkdownReaderContext__level_lists
            level_lists[_checked_index(level_lists, list_level)] = list_

        paraPr[paraattr.ListId] = list_.list_id
        paraPr[paraattr.ListLevel] = list_level
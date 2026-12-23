from __future__ import annotations
from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
from aspose.words_foss.rw.markdown.block import Block
from aspose.words_foss.rw.markdown.blocktype import BlockType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.intlist import IntList
else:
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')


class BlockParser:
    __all_block_types: list[BlockType] = [
        BlockType.Quote,
        BlockType.Table,
        BlockType.AtxHeading,
        BlockType.SetextHeading,
        BlockType.HorizontalRule,
        BlockType.BulletListItem,
        BlockType.OrderedListItem,
        BlockType.IndentedCode,
        BlockType.FencedCode,
        BlockType.FootnoteDefinition,
        BlockType.BlankLine,
        BlockType.EndOfLine,
        BlockType.Paragraph,
    ]

    def __init__(self) -> None:
        self.__blocks: IntToObjDictionary[Block] = IntToObjDictionary[Block]()
        self.__block_types: IntList = IntList()
        self.init_types()

    def exclude(self, type: BlockType) -> None:
        self.__block_types.remove(int(type))

    def init_types(self) -> None:
        if self.__block_types.count == len(BlockParser.__all_block_types):
            return
        self.__block_types.clear()
        for block_type in BlockParser.__all_block_types:
            self.__block_types.add(int(block_type))

    def parse(self, txtLine: str, start: int) -> Block:
        i = 0
        while i < self.__block_types.count:
            block = self.try_parse(txtLine, start, BlockType(self.__block_types[i]))
            if block is not None:
                return block
            i += 1
        return None

    def try_parse(self, txtLine: str, start: int, type: BlockType) -> Block:
        block = self.__blocks[int(type)]
        if block is None:
            from aspose.words_foss.rw.markdown import markdownblockfactory
            block = markdownblockfactory.create(type)
        if block.try_parse(txtLine, start):
            self.__blocks[int(type)] = None
            return block
        self.__blocks[int(type)] = block
        return None
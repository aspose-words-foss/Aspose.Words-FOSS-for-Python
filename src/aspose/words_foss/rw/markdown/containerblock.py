from __future__ import annotations
from typing import Iterator, overload

from aspose.words_foss.rw.markdown.block import Block
from aspose.words_foss.rw.markdown.blocktype import BlockType
from aspose.words_foss import _fast_blocks
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.markdown.blockaction import BlockAction
    from dotnet.encoding import StringBuilder
else:
    BlockAction = _lazy_import(globals(), 'BlockAction', 'aspose.words_foss.rw.markdown.blockaction', 'BlockAction')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class ContainerBlock(Block):
    def __init__(self) -> None:
        super().__init__()
        self.__child_blocks: list[Block] = []
        self._open_children = []
        self._child_types = set()

    def add(self, block: Block) -> Block:
        block._place = len(self.__child_blocks)
        self.__child_blocks.append(block)
        self._child_types.add(block.type_)
        block.parent = self
        if block._Block__is_opened or block._open_children:
            _fast_blocks.opened(block)
        return block

    def close_children(self) -> None:
        last_opened_child_block = self.get_deepest_opened_child_block()
        while last_opened_child_block is not None:
            last_opened_child_block.close()
            last_opened_child_block = self.get_deepest_opened_child_block()

    def close_children_non_inclusive(self, *typesToExclude: BlockType) -> None:
        for block in tuple(self._open_children):
            if block._open_children:
                block.close_children_non_inclusive(*typesToExclude)
            if block.type_ not in typesToExclude:
                block.close()

    @property
    def count(self) -> int:
        return len(self.__child_blocks)

    @overload
    def get_deepest_opened_child_block(self, type: BlockType = BlockType.Document, /) -> Block: ...
    @overload
    def get_deepest_opened_child_block(self, *types: BlockType) -> Block: ...
    def get_deepest_opened_child_block(self, *types: BlockType) -> Block:
        # Zero or one type: the single-type overload of C#, where Document matches any type.
        any_type = not types or (len(types) == 1 and types[0] == BlockType.Document)
        for block in reversed(self._open_children):
            if block._open_children:
                found = block.get_deepest_opened_child_block(*types)
                if found is not None:
                    return found
            if block._Block__is_opened and (any_type or block.type_ in types):
                return block
        return None

    def get_enumerator(self) -> Iterator[Block]:
        return iter(self.__child_blocks)

    def __iter__(self):
        return iter(self.get_enumerator())

    @property
    def is_empty(self) -> bool:
        return len(self.__child_blocks) == 0

    @property
    def last(self) -> Block:
        if len(self.__child_blocks) > 0:
            return self.__child_blocks[len(self.__child_blocks) - 1]
        return None

    @overload
    def remove(self, block: Block, /) -> None: ...
    @overload
    def remove(self) -> None: ...
    def remove(self, block: Block = ..., /) -> None:
        if block is ...:
            # The overload inherited from Block, which C# keeps visible.
            Block.remove(self)
            return

        if block.parent is self:
            if block._Block__is_opened or block._open_children:
                _fast_blocks.closed(block)
            del self.__child_blocks[block.index]
        block.parent = None

    @property
    def text(self) -> str:
        sb = StringBuilder()
        for child_block in self.__child_blocks:
            sb.append(child_block.text)

        return sb.to_string()

    def to_string(self) -> str:
        child_blocks = StringBuilder()
        count = len(self.__child_blocks)
        for i, block in enumerate(self.__child_blocks):
            is_opened = "opened" if block.is_opened else "closed"
            child_blocks.append("({}:{})".format(block.type_.name, is_opened))
            if i < count - 1:
                child_blocks.append_line(", ")

        return "{}{{ChildBlocks:{}}}".format(Block.to_string(self), child_blocks.to_string())

    def __str__(self) -> str:
        return self.to_string()

    def try_append(self, block: Block) -> bool:
        last_opened_child_block = self.get_deepest_opened_child_block()
        while last_opened_child_block is not None:
            is_appended = last_opened_child_block.try_append(block)

            if last_opened_child_block.action == BlockAction.Remove:
                last_opened_child_block.remove()

            if block.action == BlockAction.Exclude:
                return is_appended

            if is_appended:
                return True

            last_opened_child_block.close()

            # EOLs in our markdown tree are used as helper blocks that allow to append other blocks.
            # So, no need to keep closed EOLs in the markdown tree.
            if last_opened_child_block.type_ == BlockType.EndOfLine:
                last_opened_child_block.remove()

            last_opened_child_block = self.get_deepest_opened_child_block()

        return False

    def write(self, context: 'MarkdownReaderContext') -> None:
        context.open(self)

        for child_block in self.__child_blocks:
            child_block.write(context)

        context.close(self)

    def __getitem__(self, index: int) -> Block:
        if not (0 <= index < len(self.__child_blocks)):
            raise IndexError("Index was out of range. Must be non-negative and less than the size of the collection. (Parameter 'index')")

        return self.__child_blocks[index]
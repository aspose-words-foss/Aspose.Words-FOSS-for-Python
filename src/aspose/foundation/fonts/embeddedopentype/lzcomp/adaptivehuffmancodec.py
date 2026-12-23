from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import bitutil
    from aspose.foundation.io.bitbinaryiobase import BitBinaryIoBase
    from aspose.foundation.io.bitbinaryreader import BitBinaryReader
    from aspose.foundation.io.bitbinarywriter import BitBinaryWriter
    from aspose.foundation.fonts.embeddedopentype.lzcomp.huffmantreenode import HuffmanTreeNode
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
else:
    bitutil = _lazy_import(globals(), 'bitutil', 'aspose.foundation.base', 'bitutil')
    HuffmanTreeNode = _lazy_import(globals(), 'HuffmanTreeNode', 'aspose.foundation.fonts.embeddedopentype.lzcomp.huffmantreenode', 'HuffmanTreeNode')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')


class AdaptiveHuffmanCodec:
    __step_weight: int = 65536

    def __init__(self, symbolsCount: int, bitIo: BitBinaryIoBase) -> None:
        self.__bit_io: BitBinaryIoBase = bitIo
        self.__leafs: IntToObjDictionary[HuffmanTreeNode] = IntToObjDictionary()
        # For the simplicity node array will be initialized as follows:
        # Root node has index = 1.
        # For each node except leafs left child index = index*2.
        # For each node except leafs right child index = index*2+1.
        # For each node except root parent index = index/2.
        # Leaf node indices begins from symbolsCount ordered by increasing symbol value.
        # Array element with index = 1 will not be used.
        tree_size = 2 * symbolsCount
        if tree_size < 0:
            raise OverflowError("Arithmetic operation resulted in an overflow.")
        self.__nodes: list[HuffmanTreeNode] = [None] * tree_size
        for i in range(1, tree_size):
            node = HuffmanTreeNode()
            node.Index = i
            self.__nodes[i] = node

        for i in range(1, tree_size):
            node = self.__nodes[i]

            if i > 1:
                # i > 1 here, so floor and truncating division agree.
                node.Parent = self.__nodes[i // 2]

            if i < symbolsCount:
                node.LeftChild = self.__nodes[2 * i]
                node.RightChild = self.__nodes[2 * i + 1]

            if i >= symbolsCount:
                node.Symbol = i - symbolsCount
                node.Weight = 1
                self.__leafs.add(node.Symbol, node)

        self.__root: HuffmanTreeNode = self.__nodes[1]
        self.__root.calculate_weight()

    def get_symbol_cost(self, symbol: int) -> int:
        symbol_node = self.__leafs[symbol]
        steps_to_root = 0
        while symbol_node is not self.__root:
            steps_to_root += 1
            symbol_node = symbol_node.Parent
        return steps_to_root * self.__step_weight

    def increase_symbol_weight(self, symbol: int) -> None:
        # In order to keep array ordering rule we should rearrange the array after increasing node weight.
        # The algorithm of rearranging:
        # 1. Start from the leaf node.
        # 2. Increase its weight.
        # 3. If ordering rule is broken, find a better place for the node and swap them in the array.
        # Ordering rule will be broken after increasing node weight by 1 only when some nodes
        # with lower indices has the same weight. So we will swap the current node with the last of them.
        # 4. Go to the node parent and repeat from step 2.
        node = self.__leafs[symbol]
        while True:
            node.Weight += 1

            if node is self.__root:
                break

            previous_index = node.Index - 1
            if not 0 <= previous_index < len(self.__nodes):
                raise IndexError("Index was outside the bounds of the array.")
            if self.__nodes[previous_index].Weight == node.Weight - 1:
                node_index_to_swap = node.Index - 1
                while True:
                    probe_index = node_index_to_swap - 1
                    if not 0 <= probe_index < len(self.__nodes):
                        raise IndexError("Index was outside the bounds of the array.")
                    if self.__nodes[probe_index].Weight >= node.Weight:
                        self.swap_nodes(node.Index, node_index_to_swap)
                        break
                    node_index_to_swap -= 1

            node = node.Parent

    def read_symbol(self) -> int:
        current_node = self.__root

        reader: BitBinaryReader = self.__bit_io
        while not current_node.is_leaf:
            bit = reader.read_bit()
            current_node = current_node.RightChild if bit else current_node.LeftChild

        return current_node.Symbol

    def read_symbol_and_update_tree(self) -> int:
        symbol = self.read_symbol()
        self.increase_symbol_weight(symbol)
        return symbol

    def swap_nodes(self, index1: int, index2: int) -> None:
        if not 0 <= index1 < len(self.__nodes):
            raise IndexError("Index was outside the bounds of the array.")
        node1 = self.__nodes[index1]
        if not 0 <= index2 < len(self.__nodes):
            raise IndexError("Index was outside the bounds of the array.")
        node2 = self.__nodes[index2]

        self.__nodes[index1] = node2
        self.__nodes[index2] = node1

        self.__nodes[index1].Index = index1
        self.__nodes[index2].Index = index2

        AdaptiveHuffmanCodec.swap_nodes_parents(node1, node2)

    @staticmethod
    def swap_nodes_parents(node1: HuffmanTreeNode, node2: HuffmanTreeNode) -> None:
        parent1 = node1.Parent
        parent2 = node2.Parent

        if parent1.LeftChild is node1:
            parent1.set_left_child(node2)
        else:
            parent1.set_right_child(node2)

        if parent2.LeftChild is node2:
            parent2.set_left_child(node1)
        else:
            parent2.set_right_child(node1)

    def write_symbol(self, symbol: int) -> None:
        symbol_node = self.__leafs[symbol]

        bits_to_write = 0
        cur_bit = 1
        bits_count = 0

        while symbol_node is not self.__root:
            parent = symbol_node.Parent
            bit_value = parent.RightChild is symbol_node
            bits_to_write = bitutil.set_bit(bits_to_write, cur_bit, bit_value)

            cur_bit <<= 1
            bits_count += 1
            symbol_node = parent

        writer: BitBinaryWriter = self.__bit_io
        writer.write_value(bits_to_write, bits_count)

    def write_symbol_and_update_tree(self, symbol: int) -> None:
        self.write_symbol(symbol)
        self.increase_symbol_weight(symbol)
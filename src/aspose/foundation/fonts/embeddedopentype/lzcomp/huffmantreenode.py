from __future__ import annotations


class HuffmanTreeNode:
    def __init__(self) -> None:
        self.Index: int = 0
        self.Parent: HuffmanTreeNode = None
        self.LeftChild: HuffmanTreeNode = None
        self.RightChild: HuffmanTreeNode = None
        self.Symbol: int = 0
        self.Weight: int = 0

    def calculate_weight(self) -> None:
        if self.is_leaf:
            return

        self.LeftChild.calculate_weight()
        self.RightChild.calculate_weight()

        self.Weight = self.LeftChild.Weight + self.RightChild.Weight

    @property
    def is_leaf(self) -> bool:
        return self.LeftChild is None or self.RightChild is None

    def set_left_child(self, child: HuffmanTreeNode) -> None:
        self.LeftChild = child
        child.Parent = self

    def set_right_child(self, child: HuffmanTreeNode) -> None:
        self.RightChild = child
        child.Parent = self
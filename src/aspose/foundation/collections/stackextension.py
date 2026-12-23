from typing import TypeVar

T = TypeVar("T")
TBase = TypeVar("TBase")


def pop_if_instance_of(stack: list[TBase], tSub: type) -> TBase:
    top_value = top(stack)
    return stack.pop() if (top_value is not None and type(top_value) is tSub) else None


def top(stack: list[T]) -> T:
    return stack[-1] if len(stack) != 0 else None
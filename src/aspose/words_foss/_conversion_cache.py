"""Cache of one document conversion (port model -> LDM), used by the integrated port patches."""
from __future__ import annotations

import contextlib
import contextvars
from typing import Any, Iterator, Optional

__all__ = ["ConversionCache", "CURRENT", "MISS", "conversion"]

MISS = object()  # "not cached" marker (cached values may be None)


class ConversionCache:
    """Lookups of one document conversion."""

    __slots__ = ("keep", "style_font", "style_para", "cond_order", "cell_cond", "cell_attr", "para_ctx", "inline_ctx",
                 "has_cond", "inherited", "char_category", "cell_sig")

    def __init__(self) -> None:
        self.keep: dict[int, Any] = {}
        self.style_font: dict[tuple, Any] = {}
        self.style_para: dict[tuple, Any] = {}
        self.cond_order: dict[int, tuple] = {}
        self.cell_cond: dict[tuple, tuple] = {}
        self.cell_attr: dict[tuple, Any] = {}
        self.para_ctx: dict[tuple, tuple] = {}
        self.inline_ctx: dict[int, tuple] = {}
        self.has_cond: dict[int, bool] = {}
        self.inherited: dict[tuple, Any] = {}
        self.char_category: dict[tuple, Any] = {}
        self.cell_sig: dict[int, Any] = {}

    def applicable(self, style, cell) -> tuple:
        """Conditional styles of table *style* that apply to *cell*, in the order ``get_attr`` reads them."""
        has_cond = self.has_cond.get(id(style))
        if has_cond is None:  # why: the property rebuilds the list of conditional styles on every call
            has_cond = self.has_cond[id(style)] = style.has_conditional_formatting
            self.hold(style)
        if not has_cond:
            return ()
        sk = (id(style), id(cell))
        found = self.cell_cond.get(sk)
        if found is None:
            order = self.cond_order.get(id(style))
            if order is None:
                items = []
                conditional_style = style.next_conditional_style(None)
                while conditional_style is not None:
                    items.append(conditional_style)
                    conditional_style = style.next_conditional_style(conditional_style)
                order = self.cond_order[id(style)] = tuple(items)
            found = self.cell_cond[sk] = tuple(cs for cs in order if style.is_applicable(cell, cs))
            self.hold(style, cell)
        return found

    def hold(self, *objs: Any) -> None:
        """Keep *objs* alive for the conversion (called when a key with their id() is first stored)."""
        keep = self.keep
        for obj in objs:
            keep[id(obj)] = obj


CURRENT: contextvars.ContextVar[Optional[ConversionCache]] = contextvars.ContextVar(
    "aspose_words_foss_conversion_cache", default=None)


@contextlib.contextmanager
def conversion() -> Iterator[ConversionCache]:
    """One cache for the conversion of one document."""
    outer = CURRENT.get()
    if outer is not None:
        yield outer
        return
    token = CURRENT.set(ConversionCache())
    try:
        yield CURRENT.get()
    finally:
        CURRENT.reset(token)

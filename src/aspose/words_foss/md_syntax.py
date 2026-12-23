"""Markdown syntax helpers the Markdown writer needs (escaping, block starts, autolinks).

Copied verbatim from the removed FOSS Markdown reader (``md_import``: ``block_parser.py``,
``inline_parser.py``, ``document_builder.py``) so that the reader could be removed.
"""

from __future__ import annotations

import re
import unicodedata
from typing import Optional

# --- from md_import/inline_parser.py
_FOOTNOTE_LABEL_CHARS = r"[^\s~`!:&*_<\\\[\]{}]+"  # matches C#'s FootnoteReferenceBlock.gUnallowableSpecialChars


# --- from md_import/block_parser.py
_ATX_RE = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*))?$")


# --- from md_import/block_parser.py
_HR_RE = re.compile(r"^ {0,3}([-*_])(?: *\1){2,} *$")


# --- from md_import/block_parser.py
_SETEXT_RE = re.compile(r"^ {0,3}(=+|-+)[ \t]*$")


# --- from md_import/block_parser.py
_BLOCKQUOTE_RE = re.compile(r"^ {0,3}>[ \t]?(.*)$")


# --- from md_import/block_parser.py
_BULLET_ITEM_RE = re.compile(r"^( {0,3})([-*+])(?:([ \t]+)(.*)|())$")


# --- from md_import/block_parser.py
_ORDERED_ITEM_RE = re.compile(r"^( {0,3})([0-9]{1,9})([.)])(?:([ \t]+)(.*)|())$")


# --- from md_import/block_parser.py
_FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})[ \t]*(.*)$")


# --- from md_import/block_parser.py
_FOOTNOTE_DEF_RE = re.compile(r"^ {0,3}\[\^(" + _FOOTNOTE_LABEL_CHARS + r")\]:[ \t]*(.*)$")


# --- from md_import/block_parser.py
_REF_DEF_RE = re.compile(
    r'^ {0,3}\[((?:\\.|[^\]\\])+)\]:[ \t]*(?:<([^<>]*)>|([^\s>]+))'
    r'(?:[ \t]+(?:"((?:\\.|[^"\\])*)"|\'((?:\\.|[^\'\\])*)\'|\(((?:\\.|[^)\\])*)\)))?[ \t]*$'
)


# --- from md_import/block_parser.py
def _fence_match(line: str) -> Optional[re.Match]:
    """Match *line* as a fenced-code opener, rejecting the one case the
    regex alone can't express: a backtick fence whose info string itself
    contains a backtick (CommonMark treats that as not a valid fence)."""
    match = _FENCE_RE.match(line)
    if match is None:
        return None
    fence, info = match.group(1), match.group(2)
    if fence[0] == "`" and "`" in info:
        return None
    return match


# --- from md_import/block_parser.py
def is_block_start(line: str) -> bool:
    """``BlockParser.Parse(text, 0).Type != BlockType.Paragraph``."""
    line = line.lstrip(" \t")
    if not line:
        return False
    return bool(
        _ATX_RE.match(line)
        or _HR_RE.match(line)
        or _SETEXT_RE.match(line)
        or _BLOCKQUOTE_RE.match(line)
        or _fence_match(line)
        or _BULLET_ITEM_RE.match(line)
        or _ORDERED_ITEM_RE.match(line)
        or _FOOTNOTE_DEF_RE.match(line)
        or _REF_DEF_RE.match(line)
    )


# --- from md_import/block_parser.py
def is_ordered_list_item(line: str) -> bool:
    """``MarkdownUtil.IsOrderedListItem``."""
    return bool(_ORDERED_ITEM_RE.match(line.lstrip(" \t")))


# --- from md_import/inline_parser.py
_AUTOLINK_URI_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]{1,31}:[^\s<>]*$")


# --- from md_import/inline_parser.py
_EMAIL_LOCAL_CHARS = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.!#$%&'*+/=?^_`{|}~-")


# --- from md_import/inline_parser.py
def is_valid_autolink(text: str) -> bool:
    """``AutolinkInlineBlock.IsValid``: a valid absolute URI or e-mail."""
    return bool(_AUTOLINK_URI_RE.match(text)) or _is_valid_autolink_email(text)


# --- from md_import/inline_parser.py
def _is_valid_autolink_email(text: str) -> bool:
    """Matches C#'s AutolinkInlineBlock.IsValidEmail (stricter than CommonMark's own email-autolink regex)."""
    at = text.find("@")
    if at == -1:
        return False
    local, domain = text[:at], text[at + 1 :]
    if local and local[0] == ".":
        return False
    for i, c in enumerate(local):
        if c not in _EMAIL_LOCAL_CHARS:
            return False
        if c == "." and i > 0 and local[i - 1] == ".":
            return False
    if not domain or domain[-1] in ".@":
        return False
    for segment in domain.split("."):
        if not (1 <= len(segment) <= 63 and segment[0].isascii() and segment[0].isalnum()):
            return False
        if segment[-1] == "-":
            return False
        if not all(c == "-" or (c.isascii() and c.isalnum()) for c in segment):
            return False
    return True


# --- from md_import/document_builder.py
# MarkdownUtil.EscapeMarkupSymbols' symbol set, and gSquareBrackets.
_MARKUP_SYMBOLS_FOR_ESCAPING = ("(", ")", "<", ">")


# --- from md_import/document_builder.py
def _escape_markup_symbols(text: str) -> str:
    for symbol in _MARKUP_SYMBOLS_FOR_ESCAPING:
        text = text.replace(symbol, "\\" + symbol)
    return text


# --- from md_import/document_builder.py
def _unescape_markup_symbols(text: str) -> str:
    """``MarkdownUtil.UnescapeMarkupSymbols``: the inverse of the above."""
    for symbol in _MARKUP_SYMBOLS_FOR_ESCAPING:
        text = text.replace("\\" + symbol, symbol)
    return text


# --- from md_import/document_builder.py
def _link_destination(uri: str) -> str:
    """Render *uri* so the whole of it reads back as the destination.

    Escaping alone cannot carry a space -- the destination would end at it --
    so a destination holding whitespace goes inside angle brackets instead.
    """
    if not uri or not re.search(r"\s", uri):
        return _escape_markup_symbols(uri)
    # Only the brackets themselves need escaping in here; escaping the
    # backslashes too would double them on every export.
    return "<" + uri.replace("<", "\\<").replace(">", "\\>") + ">"


# --- from md_import/document_builder.py
def _link_title(title: str) -> str:
    if not title:
        return ""
    escaped = title.replace('\\"', '"').replace('"', '\\"')
    return f' "{escaped}"'

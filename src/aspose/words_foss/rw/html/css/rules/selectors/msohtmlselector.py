from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.htmlcommon import msohtmlutil
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    msohtmlutil = _lazy_import(globals(), 'msohtmlutil', 'aspose.words_foss.rw.htmlcommon', 'msohtmlutil')


class MsoHtmlSelector:
    __pseudo_supported_by_ms_word: list[str] = ["active", "first-letter", "first-line", "focus", "hover", "link", "visited"]
    __combinators: list[str] = [">", "+", "~"]

    def __init__(self, parent: str, tag: str, id: str, className: str, pseudo: str) -> None:
        self.__parent = parent
        self.__tag = tag
        self.__id = id
        self.__class_name = className
        self.__pseudo = pseudo

    @property
    def parent(self) -> str:
        return self.__parent

    @property
    def tag(self) -> str:
        return self.__tag

    @property
    def id(self) -> str:
        return self.__id

    @property
    def class_name(self) -> str:
        return self.__class_name

    @property
    def pseudo(self) -> str:
        return self.__pseudo

    @staticmethod
    def has_part(partValue: str, isExpected: bool) -> bool:
        return stringutil.has_chars(partValue) == isExpected

    def has_parts(self, hasTag: bool, hasId: bool, hasClass: bool, hasPseudo: bool) -> bool:
        return (
            self.has_part(self.__tag, hasTag)
            and self.has_part(self.__id, hasId)
            and self.has_part(self.__class_name, hasClass)
            and self.has_part(self.__pseudo, hasPseudo)
        )

    def is_class_and_any_pseudo(self, className: str) -> bool:
        return self.has_parts(False, False, True, True) and (self.__class_name == className)

    def is_class_only(self, className: str) -> bool:
        return self.has_parts(False, False, True, False) and (self.__class_name == className)

    def is_empty(self) -> bool:
        return self.has_parts(False, False, False, False)

    def is_pseudo_only(self, pseudo: str) -> bool:
        return self.has_parts(False, False, False, True) and (self.__pseudo == pseudo)

    def is_supported_by_ms_word(self) -> bool:
        # Empty selectors (or selectors that cannot be parsed by MS Word) are not supported.
        if self.is_empty():
            return False

        # MS Word supports only a limited list of element names in selectors.
        if stringutil.has_chars(self.__tag) and not msohtmlutil.is_element_supported_by_ms_word(self.__tag):
            return False

        # MS Word doesn't support multi-ID selectors like "#id1#id2".
        if stringutil.has_chars(self.__id) and ("#" in self.__id):
            return False

        # MS Word doesn't support multi-class selectors like ".class1.class2". It also doesn't support mixed class and ID
        # selectors like ".class#id".
        if stringutil.has_chars(self.__class_name) and (("." in self.__class_name) or ("#" in self.__class_name)):
            return False

        if stringutil.has_chars(self.__pseudo):
            # MS Word supports a limited list of pseudo-elements and pseudo-classes selectors.
            if arrayutil.binary_search(MsoHtmlSelector.__pseudo_supported_by_ms_word, self.__pseudo) < 0:
                return False

            # Bare ":active" selectors are not supported. There must be a tag, an id, or a class specified: "em:active",
            # "#id:active", or ".class:active".
            if (self.__pseudo == "active") and (
                stringutil.has_chars(self.__tag)
                or stringutil.has_chars(self.__id)
                or stringutil.has_chars(self.__class_name)
            ):
                return False

            # For "link" and "visited" pseudo-classes, only the following two cases are supported:
            # - bare pseudo-class, like ":link";
            # - an anchor element with a pseudo-class, like "a:link".
            if (
                ((self.__pseudo == "link") or (self.__pseudo == "visited"))
                and stringutil.has_chars(self.__tag)
                and (self.__tag != "a")
            ):
                return False

        # MS Word doesn't support selectors that have both ID and class specified. For example, "#id.class".
        if stringutil.has_chars(self.__id) and stringutil.has_chars(self.__class_name):
            return False

        return True

    def is_tag_and_any_class(self, tag: str) -> bool:
        return self.has_parts(True, False, True, False) and (self.__tag == tag)

    def is_tag_and_anything(self, tag: str, allowClass: bool) -> bool:
        if not allowClass and self.has_part(self.__class_name, True):
            return False
        return (self.__tag == tag) and (
            self.has_part(self.__id, True)
            or self.has_part(self.__class_name, True)
            or self.has_part(self.__pseudo, True)
        )

    def is_tag_and_class(self, tag: str, className: str) -> bool:
        return (
            self.has_parts(True, False, True, False)
            and (self.__tag == tag)
            and (self.__class_name == className)
        )

    def is_tag_and_class_and_any_pseudo(self, tag: str, className: str) -> bool:
        return self.has_parts(True, False, True, True) and (self.__tag == tag) and (self.__class_name == className)

    def is_tag_and_pseudo(self, tag: str, pseudo: str) -> bool:
        return self.has_parts(True, False, False, True) and (self.__tag == tag) and (self.__pseudo == pseudo)

    def is_tag_only(self, tag: str) -> bool:
        return self.has_parts(True, False, False, False) and (self.__tag == tag)

    @staticmethod
    def parse(selectorCss: str) -> MsoHtmlSelector:
        # Parts are cut at ASCII delimiters only, so counting code points gives the same parts as UTF-16 units.
        stop = len(selectorCss)

        parent = ""

        # Extract the last part (innermost selector) of a descendant selector. For example, the selector "div p span" will
        # be split into two parts: "div p" and "span". The innermost part is parsed further.
        last_space_index = selectorCss.rfind(" ")
        if last_space_index > 0:
            if any(c in MsoHtmlSelector.__combinators for c in selectorCss[0:last_space_index]):
                return MsoHtmlSelector("", "", "", "", "")

            parent = selectorCss[0:last_space_index]
            selectorCss = selectorCss[last_space_index + 1:]
            stop = len(selectorCss)

        # From the MS Word's perspective, a CSS selector looks like this:
        # tag#id.class:pseudo
        # Any of the parts can be missing. For example, "tag", "tag#id", "#id.class", ":pseudo", "tag:pseudo" selectors
        # are all recognized.
        # CSS is eagerly parsed from right to left, one part at a time.

        # Extract the pseudo part of the selector (either pseudo-class or pseudo-element).
        # For example, "hover" from "tag#id.class:hover".
        pseudo = MsoHtmlSelector.parse_last_part(selectorCss, stop, ":")
        if len(pseudo) > 0:
            stop -= len(pseudo) + 1

        # Extract the class part of the selector. For example, "class" from "tag#id.class".
        # Note that the pseudo part has been extracted already.
        class_name = MsoHtmlSelector.parse_last_part(selectorCss, stop, ".")
        if len(class_name) > 0:
            stop -= len(class_name) + 1

        # Extract the id part of the selector. For example, "id" from "tag#id".
        id_ = MsoHtmlSelector.parse_last_part(selectorCss, stop, "#")
        if len(id_) > 0:
            stop -= len(id_) + 1

        # The remaining part (if any) is the tag.
        tag = ""
        if stop >= 0:
            tag = selectorCss[0:stop]

        # MS Word converts class names to lower case.
        class_name = class_name.lower()

        return MsoHtmlSelector(parent, tag, id_, class_name, pseudo)

    @staticmethod
    def parse_last_part(selectorCss: str, stop: int, starter: str) -> str:
        position = selectorCss.find(starter)
        if (position >= 0) and (position < stop):
            return selectorCss[position + 1:stop]
        return ""
from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric
    from aspose.foundation.common import w3cnamespaces
    from aspose.words_foss.rw.html.htmlelementprovidercollection import HtmlElementProviderCollection
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
else:
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    SortedStringListGeneric = _lazy_import(globals(), 'SortedStringListGeneric', 'aspose.foundation.collections.generic.sortedstringlistgeneric', 'SortedStringListGeneric')
    w3cnamespaces = _lazy_import(globals(), 'w3cnamespaces', 'aspose.foundation.common', 'w3cnamespaces')
    HtmlElementProviderCollection = _lazy_import(globals(), 'HtmlElementProviderCollection', 'aspose.words_foss.rw.html.htmlelementprovidercollection', 'HtmlElementProviderCollection')


class MockHtmlElementProvider(IHtmlElementProvider):
    @overload
    def __init__(self, name: str, /) -> None: ...
    @overload
    def __init__(self, name: str, parent: MockHtmlElementProvider, /) -> None: ...
    def __init__(self, name: str, parent: MockHtmlElementProvider = ..., /) -> None:
        if parent is ...:
            parent = None
        self.__name = name
        self.__attributes = SortedStringListGeneric(False)
        self.__children = HtmlElementProviderCollection()
        self.__parent = None
        if parent is not None:
            self.__element_index = parent.__children.add(self)
            self.__parent = parent
        else:
            self.__element_index = -1

    def add_attribute(self, attributeName: str, attributeValue: str) -> MockHtmlElementProvider:
        self.__attributes.add(attributeName, attributeValue)
        return self

    @property
    def contains_child_boxes(self) -> bool:
        # Implicit elements do not participate in our CSS box model, so the return value does not matter.
        return False

    @overload
    @staticmethod
    def create(name: str, /) -> MockHtmlElementProvider: ...
    @overload
    @staticmethod
    def create(name: str, parent: MockHtmlElementProvider, /) -> MockHtmlElementProvider: ...
    @staticmethod
    def create(name: str, parent: MockHtmlElementProvider = ..., /) -> MockHtmlElementProvider:
        if parent is ...:
            return MockHtmlElementProvider(name)
        return MockHtmlElementProvider(name, parent)

    @property
    def element_name(self) -> str:
        return self.__name

    @element_name.setter
    def element_name(self, value: str) -> None:
        self.__name = value

    @property
    def element_namespace(self) -> str:
        return w3cnamespaces.Xhtml

    @property
    def ends_with_implicit_box(self) -> bool:
        # Implicit elements do not participate in our CSS box model, so the return value does not matter.
        return False

    @overload
    def get_attribute_value(self, attribName: str, /) -> str: ...
    @overload
    def get_attribute_value(self, name: str, def_: str, /) -> str: ...
    def get_attribute_value(self, attribName: str, def_: str = ..., /) -> str:
        if def_ is ...:
            return dictionaryextension.get_value_or_null(self.__attributes, attribName)
        return self.__attributes[attribName] if self.__attributes.contains_key(attribName) else def_

    def get_child_elements(self) -> list[IElementProvider]:
        return self.__children.to_array()

    def get_classes(self) -> list[str]:
        class_value = self.get_attribute_value("class", "")
        return cssutil.split_class_attribute_value(class_value)

    def get_first_child_element(self) -> IElementProvider:
        return self.__children[0] if self.__children.count != 0 else None

    def get_inner_text(self) -> str:
        return ""

    def get_language(self) -> str:
        # This method does not implement the full procedure of getting the element's language, as described
        # in http://www.w3.org/TR/html5/dom.html#language, but other sources of the language information are either
        # non-conforming (the element <meta http-equiv="content-language">) or unavailable (HTTP headers).
        lang_attribute = dictionaryextension.get_value_or_null(self.__attributes, "lang")
        if lang_attribute is not None:
            return lang_attribute
        return self.__parent.get_language() if self.__parent is not None else ""

    def get_next_sibling_element(self) -> IElementProvider:
        if self.__parent is None:
            return None
        if self.__element_index < self.__parent.__children.count - 1:
            return self.__parent.__children[self.__element_index + 1]
        return None

    def get_parent_element(self) -> IElementProvider:
        return self.__parent

    def get_previous_sibling_element(self) -> IElementProvider:
        if self.__parent is None:
            return None
        if self.__element_index > 0:
            return self.__parent.__children[self.__element_index - 1]
        return None

    def has_only_one_child_element_with_optional_whitespace(self) -> bool:
        return self.__children.count == 1

    @property
    def is_element_contains_text(self) -> bool:
        # Implicit elements do not participate in our CSS box model, so the return value does not matter.
        return False

    @property
    def is_implicit(self) -> bool:
        return False

    @property
    def is_last_child_box(self) -> bool:
        # Implicit elements do not participate in our CSS box model, so the return value does not matter.
        return False

    @property
    def starts_with_implicit_box(self) -> bool:
        # Implicit elements do not participate in our CSS box model, so the return value does not matter.
        return False
from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.parser.htmlnode import HtmlNode
from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import w3cnamespaces
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.rw.html.parser.htmlattributecollection import HtmlAttributeCollection
    from aspose.words_foss.rw.html.css.htmlelementcategorizer import HtmlElementCategorizer
    from aspose.words_foss.rw.html.parser.htmlnodecollection import HtmlNodeCollection
    from aspose.words_foss.rw.html.parser.nodes.htmltextnode import HtmlTextNode
    from aspose.words_foss.rw.html.parser.htmltreeenumerator import HtmlTreeEnumerator
    from aspose.words_foss.rw.html.ielementprovider import IElementProvider
    from aspose.words_foss.rw.html.parser.xmlserializationcontext import XmlSerializationContext
else:
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    w3cnamespaces = _lazy_import(globals(), 'w3cnamespaces', 'aspose.foundation.common', 'w3cnamespaces')
    HtmlAttributeCollection = _lazy_import(globals(), 'HtmlAttributeCollection', 'aspose.words_foss.rw.html.parser.htmlattributecollection', 'HtmlAttributeCollection')
    HtmlElementCategorizer = _lazy_import(globals(), 'HtmlElementCategorizer', 'aspose.words_foss.rw.html.css.htmlelementcategorizer', 'HtmlElementCategorizer')
    HtmlNodeCollection = _lazy_import(globals(), 'HtmlNodeCollection', 'aspose.words_foss.rw.html.parser.htmlnodecollection', 'HtmlNodeCollection')
    HtmlTextNode = _lazy_import(globals(), 'HtmlTextNode', 'aspose.words_foss.rw.html.parser.nodes.htmltextnode', 'HtmlTextNode')
    HtmlTreeEnumerator = _lazy_import(globals(), 'HtmlTreeEnumerator', 'aspose.words_foss.rw.html.parser.htmltreeenumerator', 'HtmlTreeEnumerator')


class HtmlElementNode(HtmlNode, IHtmlElementProvider):
    __no_classes: list[str] = []

    @overload
    def __init__(self, name: str, /) -> None: ...

    @overload
    def __init__(self, name: str, isImplicit: bool, /) -> None: ...

    @overload
    def __init__(self, name: str, ns: str, attributes: HtmlAttributeCollection, /) -> None: ...

    def __init__(self, name: str, isImplicit: bool | str = ..., attributes: HtmlAttributeCollection = ..., /) -> None:
        HtmlNode.__init__(self)
        if isinstance(isImplicit, str):
            ns = isImplicit
            attrs = attributes
            implicit = False
        else:
            ns = w3cnamespaces.Xhtml
            attrs = HtmlAttributeCollection()
            implicit = False if isImplicit is Ellipsis else isImplicit
        self.__name: str = name
        self.__namespace: str = ns
        self.__children: HtmlNodeCollection = HtmlNodeCollection(self)
        self.__attributes: HtmlAttributeCollection = attrs
        self.__starts_with_implicit_box: bool = False
        self.__ends_with_implicit_box: bool = False
        self.__contains_child_boxes: bool = False
        self.__is_last_child_box: bool = False
        self.__contains_text: bool = False
        self.__is_box_or_contains_boxes: bool = False
        self.__is_implicit: bool = implicit
        self.__cached_child_elements: list[IHtmlElementProvider] = None
        self.__child_collection_version: int = 0
        self.__cached_classes: list[str] = None
        self.__attributes_version: int = 0

    @property
    def attributes(self) -> HtmlAttributeCollection:
        return self.__attributes

    def begin_build_node_box_layout(self) -> bool:
        self.__starts_with_implicit_box = False
        self.__ends_with_implicit_box = False
        self.__contains_child_boxes = False
        self.__contains_text = False
        self.__is_box_or_contains_boxes = False
        self.__is_last_child_box = False

        if self.__name in ("script", "style"):
            # <script> and <style> elements have special meaning, and their text is ignored by the CSS box model.
            return False
        if self.__name in ("img", "svg", "br", "hr"):
            # These elements have their own representations in Word documents, so they are considered non-empty
            # even though they do not contain any text. They are like anonymous (implicit) text blocks.
            self.__contains_text = True

        # All other elements require no special processing.
        return True

    def build_node_box_layout(self, isStart: bool, preformattedWhitespace: bool) -> bool:
        return self.begin_build_node_box_layout() if isStart else self.end_build_node_box_layout()

    def cache_classes(self) -> None:
        class_value: str = self.__attributes.get_attribute_value("class", "")
        self.__cached_classes = (
            cssutil.split_class_attribute_value(class_value)
            if class_value != ""
            else HtmlElementNode.__no_classes
        )
        self.__attributes_version = self.__attributes.version

    def cache_classes_if_needed(self) -> None:
        if self.__attributes_version != self.__attributes.version:
            self.cache_classes()

    @property
    def children(self) -> HtmlNodeCollection:
        return self.__children

    @property
    def contains_child_boxes(self) -> bool:
        return self.__contains_child_boxes

    def contains_text(self) -> bool:
        return self.__contains_text

    @property
    def element_name(self) -> str:
        return self.__name

    @property
    def element_namespace(self) -> str:
        return self.__namespace

    def end_build_node_box_layout(self) -> bool:
        # At this point, box layout of all child nodes has already been built.

        last_child_box: HtmlElementNode | None = None
        is_first_element_with_text = True
        for i in range(self.__children.count):
            child = self.__children[i]
            if child.contains_text():
                if is_first_element_with_text:
                    self.__starts_with_implicit_box = not child.is_box_or_contains_boxes()
                    is_first_element_with_text = False
                self.__contains_text = True
                self.__ends_with_implicit_box = not child.is_box_or_contains_boxes()

            if child.is_box_or_contains_boxes():
                self.__contains_child_boxes = True
                child_element = child if isinstance(child, HtmlElementNode) else None
                if child_element is not None:
                    last_child_box = child_element

        self.__is_box_or_contains_boxes = (
            HtmlElementCategorizer.is_block_element_by_default(self.__name) and self.__contains_text
        ) or self.__contains_child_boxes

        if last_child_box is not None:
            last_child_box.__is_last_child_box = True
        if self.parent is None:
            self.__is_last_child_box = True

        return True

    @property
    def ends_with_implicit_box(self) -> bool:
        return self.__ends_with_implicit_box

    def find_single_element_by_name(self, name: str) -> HtmlElementNode:
        enumerator = HtmlTreeEnumerator(self)
        while enumerator.move_next():
            if enumerator.is_start:
                current = enumerator.current
                current_element = current if isinstance(current, HtmlElementNode) else None
                if current_element is not None and current_element.name == name:
                    return current_element
        return None

    @overload
    def get_attribute_value(self, attribName: str, /) -> str: ...

    @overload
    def get_attribute_value(self, attribName: str, def_: str, /) -> str: ...

    def get_attribute_value(self, attribName: str, def_: str = ..., /) -> str:
        if def_ is Ellipsis:
            return self.attributes.get_attribute_value(attribName, None)
        return self.attributes.get_attribute_value(attribName, def_)

    def get_child_elements(self) -> list[IElementProvider]:
        # Use cached array if it's still actual.
        if self.__child_collection_version == self.__children.version:
            return self.__cached_child_elements

        elements: list[IHtmlElementProvider] = []
        for i in range(self.__children.count):
            child = self.__children[i]
            if isinstance(child, IHtmlElementProvider):
                elements.append(child)
        self.__cached_child_elements = elements

        self.__child_collection_version = self.__children.version
        return self.__cached_child_elements

    def get_classes(self) -> list[str]:
        self.cache_classes_if_needed()
        return self.__cached_classes

    def get_first_child_element(self) -> IElementProvider:
        for i in range(self.__children.count):
            if isinstance(self.__children[i], IHtmlElementProvider):
                return self.__children[i]
        return None

    def get_inner_text(self) -> str:
        for i in range(self.__children.count):
            if isinstance(self.__children[i], HtmlTextNode):
                return self.__children[i].text
        return ""

    def get_language(self) -> str:
        return HtmlElementNode.get_language_from_lang_attribute(self)

    @staticmethod
    def get_language_from_lang_attribute(node: HtmlElementNode) -> str:
        # Examine the element's parents until one has the 'lang' attribute.
        current: HtmlElementNode = node
        while True:
            lang_attribute = current.attributes["lang"]
            if lang_attribute is not None:
                return lang_attribute.value
            if current.parent is None:
                return ""
            current = current.parent

    def get_next_sibling_element(self) -> IElementProvider:
        sibling_element = self.next_sibling
        while sibling_element is not None:
            if isinstance(sibling_element, IHtmlElementProvider):
                return sibling_element
            sibling_element = sibling_element.next_sibling
        return None

    def get_parent_element(self) -> IElementProvider:
        return self.parent

    def get_previous_sibling_element(self) -> IElementProvider:
        sibling_element = self.previous_sibling
        while sibling_element is not None:
            if isinstance(sibling_element, IHtmlElementProvider):
                return sibling_element
            sibling_element = sibling_element.previous_sibling
        return None

    def has_only_one_child_element_with_optional_whitespace(self) -> bool:
        one_child_element_found = False
        for i in range(self.__children.count):
            node = self.__children[i]
            if isinstance(node, HtmlElementNode):
                if one_child_element_found:
                    # There are more than one child element.
                    return False
                one_child_element_found = True
            elif node.contains_text():
                # There are non-whitespace child text nodes.
                return False
        return one_child_element_found

    def is_box_or_contains_boxes(self) -> bool:
        return self.__is_box_or_contains_boxes

    @property
    def is_element_contains_text(self) -> bool:
        return self.__contains_text

    @property
    def is_implicit(self) -> bool:
        return self.__is_implicit

    @property
    def is_last_child_box(self) -> bool:
        return self.__is_last_child_box

    def is_preformatted_whitespace_node(self) -> bool:
        # The following elements by default have preformatted contents with meaningful whitespace (text of the element
        # must be processed even if it contains whitespace characters only).
        if self.__name in ("pre", "xmp", "listing", "plaintext"):
            return True

        # Whitespace of other elements is not preformatted by default.
        return False

    @property
    def name(self) -> str:
        return self.__name

    @property
    def namespace(self) -> str:
        return self.__namespace

    @overload
    def serialize_to_xml(self, result: StringBuilder, serializationContext: XmlSerializationContext, /) -> None: ...

    @overload
    def serialize_to_xml(self) -> str: ...

    def serialize_to_xml(self, result: StringBuilder = ..., serializationContext: XmlSerializationContext = ..., /) -> None | str:
        if result is Ellipsis:
            return HtmlNode.serialize_to_xml(self)

        serializationContext.start_node(self)

        # Start tag.
        result.append("<").append(self.__name)
        attributes: str = self.__attributes.serialize(serializationContext)
        if attributes != "":
            result.append(" ").append(attributes)

        if self.__children.count == 0:
            # Self closing tag.
            result.append(" />")
        else:
            # Finish the start tag.
            result.append(">")

            # In elements with preformatted text, restore the first LF character, which was removed by HTML parser.
            if self.__namespace == w3cnamespaces.Xhtml and self.__name in ("pre", "textarea", "listing"):
                if self.__children.count > 0 and isinstance(self.__children[0], HtmlTextNode):
                    first_child_text: str = self.__children[0].text
                    if first_child_text.startswith("\n"):
                        result.append("\n")

            # Serialize children.
            for i in range(self.__children.count):
                self.__children[i].serialize_to_xml(result, serializationContext)

            # End tag.
            result.append("</").append(self.__name).append(">")

        serializationContext.end_node()

    @property
    def starts_with_implicit_box(self) -> bool:
        return self.__starts_with_implicit_box
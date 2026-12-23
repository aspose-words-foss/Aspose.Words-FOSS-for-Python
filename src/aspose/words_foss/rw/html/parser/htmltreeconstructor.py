from __future__ import annotations

from enum import IntEnum
from typing import overload

from aspose.words_foss.rw.html.parser.htmltreeconstructor_partial_part_1 import HtmlTreeConstructor_partial_part_1
from aspose.words_foss.rw.html.parser.htmltreeconstructor_partial_part_2 import HtmlTreeConstructor_partial_part_2
from aspose.words_foss.rw.html.parser.htmltreeconstructor_partial_part_3 import HtmlTreeConstructor_partial_part_3
from aspose.words_foss.rw.html.parser.htmltreeconstructor_partial_part_4 import HtmlTreeConstructor_partial_part_4
from aspose.words_foss.rw.html.parser.htmltreeconstructor_partial_part_5 import HtmlTreeConstructor_partial_part_5
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import w3cnamespaces
    from aspose.words_foss.model.nrx import nrxnamespaces
    from aspose.words_foss.rw.html.parser.htmlactiveformattingelementlist import HtmlActiveFormattingElementList
    from aspose.words_foss.rw.html.parser.htmlattributecollection import HtmlAttributeCollection
    from aspose.words_foss.rw.html.parser.htmldocumentmode import HtmlDocumentMode
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.rw.html.parser.htmlnode import HtmlNode
    from aspose.words_foss.rw.html.parser.htmlopenedelementlist import HtmlOpenedElementList
    from aspose.words_foss.rw.html.parser.htmltext import HtmlText
    from aspose.words_foss.rw.html.parser.nodes.htmltextnode import HtmlTextNode
    from aspose.words_foss.rw.html.parser.htmltokenizer import HtmlTokenizer
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    w3cnamespaces = _lazy_import(globals(), 'w3cnamespaces', 'aspose.foundation.common', 'w3cnamespaces')
    nrxnamespaces = _lazy_import(globals(), 'nrxnamespaces', 'aspose.words_foss.model.nrx', 'nrxnamespaces')
    HtmlActiveFormattingElementList = _lazy_import(globals(), 'HtmlActiveFormattingElementList', 'aspose.words_foss.rw.html.parser.htmlactiveformattingelementlist', 'HtmlActiveFormattingElementList')
    HtmlDocumentMode = _lazy_import(globals(), 'HtmlDocumentMode', 'aspose.words_foss.rw.html.parser.htmldocumentmode', 'HtmlDocumentMode')
    HtmlElementNode = _lazy_import(globals(), 'HtmlElementNode', 'aspose.words_foss.rw.html.parser.nodes.htmlelementnode', 'HtmlElementNode')
    HtmlOpenedElementList = _lazy_import(globals(), 'HtmlOpenedElementList', 'aspose.words_foss.rw.html.parser.htmlopenedelementlist', 'HtmlOpenedElementList')
    HtmlText = _lazy_import(globals(), 'HtmlText', 'aspose.words_foss.rw.html.parser.htmltext', 'HtmlText')
    HtmlTextNode = _lazy_import(globals(), 'HtmlTextNode', 'aspose.words_foss.rw.html.parser.nodes.htmltextnode', 'HtmlTextNode')


class HtmlTreeConstructor(HtmlTreeConstructor_partial_part_1, HtmlTreeConstructor_partial_part_2, HtmlTreeConstructor_partial_part_3, HtmlTreeConstructor_partial_part_4, HtmlTreeConstructor_partial_part_5):

    class InsertionMode(IntEnum):
        Initial = 0
        BeforeHtml = 1
        BeforeHead = 2
        InHead = 3
        InHeadNoscript = 4
        AfterHead = 5
        InBody = 6
        Text = 7
        InTable = 8
        InTableText = 9
        InCaption = 10
        InColumnGroup = 11
        InTableBody = 12
        InRow = 13
        InCell = 14
        InSelect = 15
        InSelectInTable = 16
        AfterBody = 17
        InFrameset = 18
        AfterFrameset = 19
        AfterAfterBody = 20
        AfterAfterFrameset = 21

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    __adjust_svg_attributes_arg_1: list[str] = [
    'attributeName', 'attributeType', 'baseFrequency', 'baseProfile', 'calcMode', 'clipPathUnits',
    'contentScriptType', 'contentStyleType', 'diffuseConstant', 'edgeMode',
    'externalResourcesRequired', 'filterRes', 'filterUnits', 'glyphRef', 'gradientTransform',
    'gradientUnits', 'kernelMatrix', 'kernelUnitLength', 'keyPoints', 'keySplines', 'keyTimes',
    'lengthAdjust', 'limitingConeAngle', 'markerHeight', 'markerUnits', 'markerWidth',
    'maskContentUnits', 'maskUnits', 'numOctaves', 'pathLength', 'patternContentUnits',
    'patternTransform', 'patternUnits', 'pointsAtX', 'pointsAtY', 'pointsAtZ', 'preserveAlpha',
    'preserveAspectRatio', 'primitiveUnits', 'refX', 'refY', 'repeatCount', 'repeatDur',
    'requiredExtensions', 'requiredFeatures', 'specularConstant', 'specularExponent',
    'spreadMethod', 'startOffset', 'stdDeviation', 'stitchTiles', 'surfaceScale', 'systemLanguage',
    'tableValues', 'targetX', 'targetY', 'textLength', 'viewBox', 'viewTarget', 'xChannelSelector',
    'yChannelSelector', 'zoomAndPan',
]
    __adjust_svg_attributes_arg_0: list[str] = [
    'attributename', 'attributetype', 'basefrequency', 'baseprofile', 'calcmode', 'clippathunits',
    'contentscripttype', 'contentstyletype', 'diffuseconstant', 'edgemode',
    'externalresourcesrequired', 'filterres', 'filterunits', 'glyphref', 'gradienttransform',
    'gradientunits', 'kernelmatrix', 'kernelunitlength', 'keypoints', 'keysplines', 'keytimes',
    'lengthadjust', 'limitingconeangle', 'markerheight', 'markerunits', 'markerwidth',
    'maskcontentunits', 'maskunits', 'numoctaves', 'pathlength', 'patterncontentunits',
    'patterntransform', 'patternunits', 'pointsatx', 'pointsaty', 'pointsatz', 'preservealpha',
    'preserveaspectratio', 'primitiveunits', 'refx', 'refy', 'repeatcount', 'repeatdur',
    'requiredextensions', 'requiredfeatures', 'specularconstant', 'specularexponent',
    'spreadmethod', 'startoffset', 'stddeviation', 'stitchtiles', 'surfacescale', 'systemlanguage',
    'tablevalues', 'targetx', 'targety', 'textlength', 'viewbox', 'viewtarget', 'xchannelselector',
    'ychannelselector', 'zoomandpan',
]

    def __init__(self, tokenizer: HtmlTokenizer, isScriptingEnabled: bool, supportSelfClosingNonHtmlTags: bool) -> None:

        self.__tokenizer: HtmlTokenizer = tokenizer
        self.__vml_element_prefix: str = None
        self.__insertion_mode: HtmlTreeConstructor.InsertionMode = HtmlTreeConstructor.InsertionMode.Initial
        self.__original_insertion_mode: HtmlTreeConstructor.InsertionMode = HtmlTreeConstructor.InsertionMode.Initial
        self.__document_mode: HtmlDocumentMode = HtmlDocumentMode(0)
        self.__frameset_ok: bool = False
        self.__remove_first_lf_from_text: bool = False
        self.__root_element: HtmlElementNode = None
        self.__head_element: HtmlElementNode = None
        self.__form_element: HtmlElementNode = None
        self.__opened_elements: HtmlOpenedElementList = HtmlOpenedElementList()
        self.__active_formatting_elements: HtmlActiveFormattingElementList = HtmlActiveFormattingElementList()
        self.__pending_table_characters: HtmlText = HtmlText()
        self.__is_scripting_enabled: bool = isScriptingEnabled
        self.__support_self_closing_non_html_tags: bool = supportSelfClosingNonHtmlTags

    def add_attributes_to_opened_element(self, attributes: HtmlAttributeCollection, elementIndex: int) -> None:
        opened_element = self.__opened_elements[elementIndex]
        for entry in attributes:
            opened_element.attributes.add(entry)

    @staticmethod
    def adjust_math_ml_attributes(attributes: HtmlAttributeCollection) -> None:
        attributes.rename("definitionurl", "definitionURL")

    @staticmethod
    def adjust_svg_attributes(attributes: HtmlAttributeCollection) -> None:
        arg_0 = HtmlTreeConstructor.__adjust_svg_attributes_arg_0
        arg_1 = HtmlTreeConstructor.__adjust_svg_attributes_arg_1
        for table_index in range(len(arg_0)):
            attributes.rename(arg_0[table_index], arg_1[table_index])

    @staticmethod
    def adjust_svg_name(name: str) -> str:
        adjusted_names = {
            "altglyph": "altGlyph",
            "altglyphdef": "altGlyphDef",
            "altglyphitem": "altGlyphItem",
            "animatecolor": "animateColor",
            "animatemotion": "animateMotion",
            "animatetransform": "animateTransform",
            "clippath": "clipPath",
            "feblend": "feBlend",
            "fecolormatrix": "feColorMatrix",
            "fecomponenttransfer": "feComponentTransfer",
            "fecomposite": "feComposite",
            "feconvolvematrix": "feConvolveMatrix",
            "fediffuselighting": "feDiffuseLighting",
            "fedisplacementmap": "feDisplacementMap",
            "fedistantlight": "feDistantLight",
            "feflood": "feFlood",
            "fefunca": "feFuncA",
            "fefuncb": "feFuncB",
            "fefuncg": "feFuncG",
            "fefuncr": "feFuncR",
            "fegaussianblur": "feGaussianBlur",
            "feimage": "feImage",
            "femerge": "feMerge",
            "femergenode": "feMergeNode",
            "femorphology": "feMorphology",
            "feoffset": "feOffset",
            "fepointlight": "fePointLight",
            "fespecularlighting": "feSpecularLighting",
            "fespotlight": "feSpotLight",
            "fetile": "feTile",
            "feturbulence": "feTurbulence",
            "foreignobject": "foreignObject",
            "glyphref": "glyphRef",
            "lineargradient": "linearGradient",
            "radialgradient": "radialGradient",
            "textpath": "textPath",
        }
        return adjusted_names.get(name, name)

    def create_element(self, name: str, ns: str, attributes: HtmlAttributeCollection, opened: bool) -> HtmlElementNode:
        element = HtmlElementNode(name, ns, attributes)
        if opened:
            self.__opened_elements.add(element)
        return element

    def current_element_is_html_integration_point(self) -> bool:
        current_element = self.__opened_elements.get_last()
        namespace = current_element.namespace
        if namespace == w3cnamespaces.MathML:
            if current_element.name == "annotation-xml":
                # ToLowerInvariant maps U+0130 to 'i'; Python's lower() would give two characters.
                encoding = current_element.attributes.get_attribute_value("encoding", "").replace("\u0130", "i").lower()
                if encoding == "text/html" or encoding == "application/xhtml+xml":
                    return True
        elif namespace == w3cnamespaces.Svg:
            if current_element.name in ("foreignObject", "desc", "title"):
                return True
        elif namespace == nrxnamespaces.Vml:
            # VML text boxes can contain HTML content.
            local_vml_name = self.get_local_vml_name(current_element.name)
            if local_vml_name == "textbox":
                return True
        return False

    def current_element_is_table_section(self) -> bool:
        return self.is_table_section(self.__opened_elements.get_last())

    def formatting_element_is_marker_or_opened(self, formattingElementIndex: int) -> bool:
        # Assume there are markers before the first element and after the last element in the list
        # of active formatting elements. This assumption helps to simplify loops.
        if formattingElementIndex < 0 or formattingElementIndex >= self.__active_formatting_elements.count:
            return True

        element = self.__active_formatting_elements[formattingElementIndex]
        return element is None or self.__opened_elements.contains(element)

    def get_last_opened_table(self) -> HtmlElementNode:
        for i in range(self.__opened_elements.count - 1, -1, -1):
            element = self.__opened_elements[i]
            if element.namespace == w3cnamespaces.Xhtml and element.name == "table":
                return element
        return None

    def get_local_vml_name(self, name: str) -> str:
        if stringutil.has_chars(self.__vml_element_prefix) and name.startswith(self.__vml_element_prefix):
            local_name = name[len(self.__vml_element_prefix):]
            if stringutil.has_chars(local_name):
                return local_name
        return name

    def insert_element(self, name: str, ns: str, attributes: HtmlAttributeCollection, opened: bool, fosterParentIfInTable: bool) -> HtmlElementNode:
        element = HtmlElementNode(name, ns, attributes)

        if fosterParentIfInTable and self.current_element_is_table_section():
            self.insert_into_foster_parent(element)
        else:
            self.insert_into_current_node(element)

        if opened:
            self.__opened_elements.add(element)

        return element

    def insert_html_element(self, name: str, attributes: HtmlAttributeCollection, opened: bool, fosterParentIfInTable: bool) -> HtmlElementNode:
        return self.insert_element(name, w3cnamespaces.Xhtml, attributes, opened, fosterParentIfInTable)

    @overload
    def insert_into_current_node(self, text: str, /) -> None: ...
    @overload
    def insert_into_current_node(self, text: HtmlText, /) -> None: ...
    @overload
    def insert_into_current_node(self, node: HtmlNode, /) -> None: ...
    def insert_into_current_node(self, text: str | HtmlText | HtmlNode, /) -> None:
        if isinstance(text, str):
            self.insert_into_current_node(HtmlTextNode(text))
        elif isinstance(text, HtmlText):
            self.insert_into_current_node(text.get_as_string())
        else:
            node = text
            current_node = self.__opened_elements.get_last()
            current_node.children.add(node)

    @overload
    def insert_into_foster_parent(self, text: HtmlText, /) -> None: ...
    @overload
    def insert_into_foster_parent(self, node: HtmlNode, /) -> None: ...
    def insert_into_foster_parent(self, text: HtmlText | HtmlNode, /) -> None:
        if isinstance(text, HtmlText):
            self.insert_into_foster_parent(HtmlTextNode(text.get_as_string()))
            return

        node = text

        last_opened_table = self.get_last_opened_table()
        if last_opened_table is None:
            html_element = self.__opened_elements[0]
            html_element.children.add(node)
        else:
            parent = last_opened_table.parent
            if parent is None:
                last_opened_table_index = self.__opened_elements.index_of(last_opened_table)
                parent = self.__opened_elements[last_opened_table_index - 1]
            new_node_index = parent.children.index_of(last_opened_table)
            if new_node_index >= 0:
                parent.children.insert(new_node_index, node)
            else:
                parent.children.add(node)

    def is_scope_element(self, element: HtmlElementNode) -> bool:
        # VML text boxes can contain HTML content.
        if element.namespace == nrxnamespaces.Vml:
            local_vml_name = self.get_local_vml_name(element.name)
            if local_vml_name == "textbox":
                return True

        name = element.name
        if name in ("applet", "caption", "html", "table", "td", "th", "marquee", "object"):
            return element.namespace == w3cnamespaces.Xhtml
        if name in ("mi", "mo", "mn", "ms", "mtext", "annotation-xml"):
            return element.namespace == w3cnamespaces.MathML
        if name in ("foreignObject", "desc", "title"):
            return element.namespace == w3cnamespaces.Svg
        return False

    @staticmethod
    def is_table_section(element: HtmlElementNode) -> bool:
        if element.namespace == w3cnamespaces.Xhtml:
            return element.name in ("table", "thead", "tbody", "tfoot", "tr")
        else:
            return False

    def reconstruct_active_formatting_elements(self, fosterParent: bool) -> None:
        # The algorithm is described here:
        # http://www.w3.org/TR/html5/syntax.html#reconstruct-the-active-formatting-elements

        # Steps 1 - 6.
        # Find the latest marker or opened element.
        index = self.__active_formatting_elements.count - 1
        while not self.formatting_element_is_marker_or_opened(index):
            index -= 1

        # Steps 7 - 11.
        # Reopen formatting elements that follow the latest marker or opened element.
        index += 1
        while index < self.__active_formatting_elements.count:

            entry = self.__active_formatting_elements[index]

            new_element = self.insert_html_element(entry.name, entry.attributes, True, fosterParent)
            self.__active_formatting_elements.replace(index, new_element)

            index += 1
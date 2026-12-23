from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.values.cssfunctionvalue import CssFunctionValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssstringvalue import CssStringValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.ipseudoelementcontentpartvisitor import IPseudoElementContentPartVisitor
    from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontentattr import PseudoElementContentAttr
    from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontentcounter import PseudoElementContentCounter
    from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontentcounterfunction import PseudoElementContentCounterFunction
    from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontentcounters import PseudoElementContentCounters
    from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontentpart import PseudoElementContentPart
    from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontenttext import PseudoElementContentText
else:
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    PseudoElementContentAttr = _lazy_import(globals(), 'PseudoElementContentAttr', 'aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontentattr', 'PseudoElementContentAttr')
    PseudoElementContentCounter = _lazy_import(globals(), 'PseudoElementContentCounter', 'aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontentcounter', 'PseudoElementContentCounter')
    PseudoElementContentCounterFunction = _lazy_import(globals(), 'PseudoElementContentCounterFunction', 'aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontentcounterfunction', 'PseudoElementContentCounterFunction')
    PseudoElementContentCounters = _lazy_import(globals(), 'PseudoElementContentCounters', 'aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontentcounters', 'PseudoElementContentCounters')
    PseudoElementContentText = _lazy_import(globals(), 'PseudoElementContentText', 'aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontenttext', 'PseudoElementContentText')


class PseudoElementContent:

    def __init__(self, parts: list[PseudoElementContentPart]) -> None:
        self.__parts = parts

    def accept(self, visitor: IPseudoElementContentPartVisitor) -> None:
        for part in self.__parts:
            part.accept(visitor)

    def get_counter_names(self) -> list[str]:
        counter_names: list[str] = []
        for part in self.__parts:
            if isinstance(part, PseudoElementContentCounterFunction):
                counter_names.append(part.counter_name)
        return counter_names

    @staticmethod
    def parse(contentPropertyValue: CssPropertyValue) -> 'PseudoElementContent':
        parts: list[PseudoElementContentPart] = []
        content_is_malformed = False
        for i in range(contentPropertyValue.count):
            content_part: CssValue = contentPropertyValue[i]
            value_type = content_part.value_type
            if value_type == CssValueType.String:
                string_value: CssStringValue = content_part
                text = string_value.value
                parts.append(PseudoElementContentText(text))
            elif value_type == CssValueType.Function:
                function_value: CssFunctionValue = content_part
                name = function_value.name
                if name == "attr":
                    parsed_part = PseudoElementContentAttr.parse(function_value)
                elif name == "counter":
                    parsed_part = PseudoElementContentCounter.parse(function_value)
                elif name == "counters":
                    parsed_part = PseudoElementContentCounters.parse(function_value)
                else:
                    # Other functions are not recognized at the moment.
                    parsed_part = None
                if parsed_part is not None:
                    parts.append(parsed_part)
                else:
                    content_is_malformed = True
            elif value_type == CssValueType.Uri:
                # At the moment, references to external resources are not supported and they are replaced with
                # empty strings.
                parts.append(PseudoElementContentText(""))
            elif value_type == CssValueType.Identifier:
                is_quote = (content_part.equals(CssValue.open_quote()) or
                            content_part.equals(CssValue.close_quote()) or
                            content_part.equals(CssValue.no_open_quote()) or
                            content_part.equals(CssValue.no_close_quote()))
                if is_quote:
                    # At the moment, quotes are not supported and they are replaced with empty strings.
                    parts.append(PseudoElementContentText(""))
                else:
                    content_is_malformed = True
            else:
                # Other value types are not recognized at the moment.
                content_is_malformed = True

            # According to the specification, we should ignore a 'content' property if we cannot parse it,
            # and, as a result, we should hide the pseudo-element.
            if content_is_malformed:
                parts.clear()
                break

        if content_is_malformed or len(parts) == 0:
            return None

        return PseudoElementContent(list(parts))

    def to_string(self) -> str:
        text = StringBuilder()
        is_first_part = True
        for part in self.__parts:
            if not is_first_part:
                text.append(' ')
            text.append(str(part))
            is_first_part = False
        return text.to_string()

    def __str__(self) -> str:
        return self.to_string()
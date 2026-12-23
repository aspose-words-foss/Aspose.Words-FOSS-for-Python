from __future__ import annotations
from aspose.words_foss.model.footnotes.ifootnoteoptions import IFootnoteOptions
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.footnotes.endnoteposition import EndnotePosition
    from aspose.words_foss.model.footnotes.footnotelocation import FootnoteLocation
    from aspose.words_foss.model.footnotes.footnotenumberingrule import FootnoteNumberingRule
    from aspose.words_foss.model.formatting.isectionattrsource import ISectionAttrSource
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.formatting import sectattr
else:
    EndnotePosition = _lazy_import(globals(), 'EndnotePosition', 'aspose.words_foss.model.footnotes.endnoteposition', 'EndnotePosition')
    FootnoteLocation = _lazy_import(globals(), 'FootnoteLocation', 'aspose.words_foss.model.footnotes.footnotelocation', 'FootnoteLocation')
    FootnoteNumberingRule = _lazy_import(globals(), 'FootnoteNumberingRule', 'aspose.words_foss.model.footnotes.footnotenumberingrule', 'FootnoteNumberingRule')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')


class EndnoteOptions(IFootnoteOptions):
    def __init__(self, parent: ISectionAttrSource) -> None:
        self.__parent: ISectionAttrSource = parent

    def fetch_attr(self, key: int) -> object:
        return self.__parent.fetch_section_attr(key)

    def set_attr(self, key: int, value: object) -> None:
        self.__parent.set_section_attr(key, value)

    @property
    def location(self) -> FootnoteLocation:
        return FootnoteLocation(int(self.position))

    @location.setter
    def location(self, value: FootnoteLocation) -> None:
        self.position = EndnotePosition(int(value))

    @property
    def number_style(self) -> NumberStyle:
        return NumberStyle(int(self.fetch_attr(sectattr.EndnoteNumberStyle)))

    @number_style.setter
    def number_style(self, value: NumberStyle) -> None:
        self.set_attr(sectattr.EndnoteNumberStyle, value)

    @property
    def position(self) -> EndnotePosition:
        return EndnotePosition(int(self.fetch_attr(sectattr.EndnoteLocation)))

    @position.setter
    def position(self, value: EndnotePosition) -> None:
        self.set_attr(sectattr.EndnoteLocation, value)

    @property
    def restart_rule(self) -> FootnoteNumberingRule:
        return FootnoteNumberingRule(int(self.fetch_attr(sectattr.EndnoteNumberingRule)))

    @restart_rule.setter
    def restart_rule(self, value: FootnoteNumberingRule) -> None:
        self.set_attr(sectattr.EndnoteNumberingRule, value)

    @property
    def start_number(self) -> int:
        return int(self.fetch_attr(sectattr.EndnoteStartNumber))

    @start_number.setter
    def start_number(self, value: int) -> None:
        self.set_attr(sectattr.EndnoteStartNumber, value)
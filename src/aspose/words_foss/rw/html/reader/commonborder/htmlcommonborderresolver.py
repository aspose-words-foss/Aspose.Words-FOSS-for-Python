from __future__ import annotations
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import stackextension
    from aspose.words_foss.rw.html.reader.commonborder.bordersinfo import BordersInfo
    from aspose.words_foss.rw.html.reader.commonborder.commonbordercontainer import CommonBorderContainer
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
else:
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')
    BordersInfo = _lazy_import(globals(), 'BordersInfo', 'aspose.words_foss.rw.html.reader.commonborder.bordersinfo', 'BordersInfo')
    CommonBorderContainer = _lazy_import(globals(), 'CommonBorderContainer', 'aspose.words_foss.rw.html.reader.commonborder.commonbordercontainer', 'CommonBorderContainer')
    CssDeclarationCollection = _lazy_import(globals(), 'CssDeclarationCollection', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollection', 'CssDeclarationCollection')


class HtmlCommonBorderResolver:
    def __init__(self, disabled: bool) -> None:
        self.__containers: list[CommonBorderContainer] = []
        self.__disabled: bool = disabled

    def collect_paragraph_with_border(self, paragraph: Paragraph, borderDeclarations: CssDeclarationCollection) -> None:
        if len(self.__containers) == 0:
            return
        container = self.__containers[-1]
        container.add(paragraph, BordersInfo(borderDeclarations))

    def collect_paragraph_without_border(self, paragraph: Paragraph) -> None:
        self.collect_paragraph_with_border(paragraph, CssDeclarationCollection.Empty)

    def collect_table(self, table: Table, borderDeclarations: CssDeclarationCollection) -> None:
        if len(self.__containers) == 0:
            return
        container = self.__containers[-1]
        container.add(table, BordersInfo(borderDeclarations))

    def end_container(self) -> None:
        container = self.__containers.pop()
        if not self.__disabled:
            container.apply_common_border_if_needed()

    def start_container(self, declarations: CssDeclarationCollection) -> None:
        parent_container = stackextension.top(self.__containers)
        borders = BordersInfo(declarations)
        self.__containers.append(CommonBorderContainer(parent_container, borders))
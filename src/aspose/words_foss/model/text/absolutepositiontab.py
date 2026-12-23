from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.text.specialchar import SpecialChar
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.text.absolutepositiontabalignment import AbsolutePositionTabAlignment
    from aspose.words_foss.model.text.absolutepositiontableaderchar import AbsolutePositionTabLeaderChar
    from aspose.words_foss.model.text.absolutepositiontabpositioningbase import AbsolutePositionTabPositioningBase
    from aspose.words_foss.model.nodes.node import Node
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    AbsolutePositionTabAlignment = _lazy_import(globals(), 'AbsolutePositionTabAlignment', 'aspose.words_foss.model.text.absolutepositiontabalignment', 'AbsolutePositionTabAlignment')
    AbsolutePositionTabLeaderChar = _lazy_import(globals(), 'AbsolutePositionTabLeaderChar', 'aspose.words_foss.model.text.absolutepositiontableaderchar', 'AbsolutePositionTabLeaderChar')
    AbsolutePositionTabPositioningBase = _lazy_import(globals(), 'AbsolutePositionTabPositioningBase', 'aspose.words_foss.model.text.absolutepositiontabpositioningbase', 'AbsolutePositionTabPositioningBase')
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.text.runpr import RunPr


class AbsolutePositionTab(SpecialChar):
    def __init__(self, doc: "DocumentBase", runPr: "RunPr") -> None:
        super().__init__(doc, controlchar.TabChar, runPr)
        self.__alignment = AbsolutePositionTabAlignment.Default
        self.__leader = AbsolutePositionTabLeaderChar.Default
        self.__positioning_base = AbsolutePositionTabPositioningBase.Default

    def accept(self, visitor: "DocumentVisitor") -> bool:
        return Node.visitor_action_to_bool(visitor.visit_absolute_position_tab(self))

    @property
    def alignment(self) -> AbsolutePositionTabAlignment:
        return self.__alignment

    @alignment.setter
    def alignment(self, value: AbsolutePositionTabAlignment) -> None:
        self.__alignment = value

    @property
    def leader_char(self) -> AbsolutePositionTabLeaderChar:
        return self.__leader

    @leader_char.setter
    def leader_char(self, value: AbsolutePositionTabLeaderChar) -> None:
        self.__leader = value

    @property
    def positioning_base(self) -> AbsolutePositionTabPositioningBase:
        return self.__positioning_base

    @positioning_base.setter
    def positioning_base(self, value: AbsolutePositionTabPositioningBase) -> None:
        self.__positioning_base = value


from inspect import getattr_static as _static

AbsolutePositionTab.__init__ = _api.keywords(_static(AbsolutePositionTab, '__init__'), False, [['doc', 'runPr']])

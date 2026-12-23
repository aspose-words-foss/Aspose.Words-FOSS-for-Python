from __future__ import annotations
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.model.tables.cellverticalalignment import CellVerticalAlignment
    from aspose.words_foss.model.text.heightrule import HeightRule
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.tables.tablealignment import TableAlignment
else:
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    CellVerticalAlignment = _lazy_import(globals(), 'CellVerticalAlignment', 'aspose.words_foss.model.tables.cellverticalalignment', 'CellVerticalAlignment')
    HeightRule = _lazy_import(globals(), 'HeightRule', 'aspose.words_foss.model.text.heightrule', 'HeightRule')
    TableAlignment = _lazy_import(globals(), 'TableAlignment', 'aspose.words_foss.model.tables.tablealignment', 'TableAlignment')


def cell_merge_to_xml(value: CellMerge) -> str:
    if value == CellMerge.Previous:
        return "continue"
    if value == CellMerge.First:
        return "restart"
    return ""


def cell_vertical_alignment_to_xml(value: CellVerticalAlignment) -> str:
    if value == CellVerticalAlignment.Top:
        return "top"
    if value == CellVerticalAlignment.Center:
        return "center"
    if value == CellVerticalAlignment.Bottom:
        return "bottom"
    return ""


def height_rule_to_xml(value: HeightRule, isDocx: bool) -> str:
    if value == HeightRule.Auto:
        return "auto"
    if value == HeightRule.Exactly:
        return "exact"
    if value == HeightRule.AtLeast:
        return "atLeast" if isDocx else "at-least"
    return ""


def table_alignment_to_xml(value: TableAlignment, isDocx: bool, compliance: OoxmlComplianceCore) -> str:
    is_iso_strict = isDocx and (compliance == OoxmlComplianceCore.IsoStrict)

    if value == TableAlignment.Left:
        return "start" if is_iso_strict else "left"
    if value == TableAlignment.Center:
        return "center"
    if value == TableAlignment.Right:
        return "end" if is_iso_strict else "right"
    return ""


def xml_to_cell_merge(value: str) -> CellMerge:
    if value == "continue":
        return CellMerge.Previous
    if value == "restart":
        return CellMerge.First
    return CellMerge.None_


def xml_to_cell_vertical_alignment(value: str) -> CellVerticalAlignment:
    if value == "top":
        return CellVerticalAlignment.Top
    if value == "center":
        return CellVerticalAlignment.Center
    if value == "bottom":
        return CellVerticalAlignment.Bottom
    return CellVerticalAlignment.Top


def xml_to_height_rule(value: str) -> HeightRule:
    if value == "auto":
        return HeightRule.Auto
    if value == "exact":
        return HeightRule.Exactly
    if value == "atLeast" or value == "at-least":
        return HeightRule.AtLeast
    return HeightRule.Auto


def xml_to_table_alignment(value: str, cInfo: OoxmlComplianceInfo) -> TableAlignment:
    if value == "left":
        return TableAlignment.Left
    if value == "start":
        cInfo.mark_as_iso_transitional()
        return TableAlignment.Left  # iso29500
    if value == "center":
        return TableAlignment.Center
    if value == "right":
        return TableAlignment.Right
    if value == "end":
        cInfo.mark_as_iso_transitional()
        return TableAlignment.Right  # iso29500
    return TableAlignment.Left
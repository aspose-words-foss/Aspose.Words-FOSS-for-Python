from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')

__graphic_data_namespaces_transitional: IntToObjDictionary[str]
__graphic_data_namespaces_strict: IntToObjDictionary[str]
__iso_dml_prefix: str = "http://purl.oclc.org/ooxml/drawingml/"
__ecma_dml_prefix: str = "http://schemas.openxmlformats.org/drawingml/2006/"
__word_prefix: str = "http://schemas.microsoft.com/office/word/2010/"
__chart_ex: str = "http://schemas.microsoft.com/office/drawing/2014/chartex"


def _static_init() -> None:
    global __graphic_data_namespaces_transitional, __graphic_data_namespaces_strict
    # Init graphicData namespaces dictionary.
    __graphic_data_namespaces_transitional = IntToObjDictionary()
    init_namespaces_transitional()
    __graphic_data_namespaces_strict = IntToObjDictionary()
    init_namespaces_strict()


def get_attr_name(prefix: str, attr: str) -> str:
    if prefix != "w14":
        return attr

    return f"{prefix}:{attr}"


def get_namespace(dmlType: DmlNodeType, isIsoStrict: bool) -> str:
    if dmlType in (
        DmlNodeType.LockedCanvas,
        DmlNodeType.Picture,
        DmlNodeType.Chart,
        DmlNodeType.ChartEx,
        DmlNodeType.Diagram,
        DmlNodeType.WordprocessingShape,
        DmlNodeType.WordprocessingGroupShape,
        DmlNodeType.WordprocessingCanvas,
        DmlNodeType.ContentPart,
    ):
        return (
            __graphic_data_namespaces_strict[int(dmlType)]
            if isIsoStrict
            else __graphic_data_namespaces_transitional[int(dmlType)]
        )
    raise ArgumentException("Unexpected DrawingML type.")


def init_namespaces_strict() -> None:
    __graphic_data_namespaces_strict[int(DmlNodeType.Chart)] = __iso_dml_prefix + "chart"
    __graphic_data_namespaces_strict[int(DmlNodeType.ChartEx)] = __chart_ex
    __graphic_data_namespaces_strict[int(DmlNodeType.Diagram)] = __iso_dml_prefix + "diagram"
    __graphic_data_namespaces_strict[int(DmlNodeType.LockedCanvas)] = __iso_dml_prefix + "lockedCanvas"
    __graphic_data_namespaces_strict[int(DmlNodeType.Picture)] = __iso_dml_prefix + "picture"
    __graphic_data_namespaces_strict[int(DmlNodeType.WordprocessingCanvas)] = __word_prefix + "wordprocessingCanvas"
    __graphic_data_namespaces_strict[int(DmlNodeType.WordprocessingGroupShape)] = __word_prefix + "wordprocessingGroup"
    __graphic_data_namespaces_strict[int(DmlNodeType.WordprocessingShape)] = __word_prefix + "wordprocessingShape"
    __graphic_data_namespaces_strict[int(DmlNodeType.ContentPart)] = __word_prefix + "wordprocessingInk"


def init_namespaces_transitional() -> None:
    __graphic_data_namespaces_transitional[int(DmlNodeType.Chart)] = __ecma_dml_prefix + "chart"
    __graphic_data_namespaces_transitional[int(DmlNodeType.ChartEx)] = __chart_ex
    __graphic_data_namespaces_transitional[int(DmlNodeType.Diagram)] = __ecma_dml_prefix + "diagram"
    __graphic_data_namespaces_transitional[int(DmlNodeType.LockedCanvas)] = __ecma_dml_prefix + "lockedCanvas"
    __graphic_data_namespaces_transitional[int(DmlNodeType.Picture)] = __ecma_dml_prefix + "picture"
    __graphic_data_namespaces_transitional[int(DmlNodeType.WordprocessingCanvas)] = __word_prefix + "wordprocessingCanvas"
    __graphic_data_namespaces_transitional[int(DmlNodeType.WordprocessingGroupShape)] = __word_prefix + "wordprocessingGroup"
    __graphic_data_namespaces_transitional[int(DmlNodeType.WordprocessingShape)] = __word_prefix + "wordprocessingShape"
    # Theoretically here might be other than Ink types, but for now only Ink types were seen.
    __graphic_data_namespaces_transitional[int(DmlNodeType.ContentPart)] = __word_prefix + "wordprocessingInk"


_static_init()
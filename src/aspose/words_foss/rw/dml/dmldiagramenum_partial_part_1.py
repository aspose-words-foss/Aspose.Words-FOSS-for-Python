from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap import StringToIntBidirectionalMap
    from aspose.foundation.common import formatterpal
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlalgorithmtype import DmlAlgorithmType
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlaxistype import DmlAxisType
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlbooleanoperator import DmlBooleanOperator
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlchildorder import DmlChildOrder
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlconnectiontype import DmlConnectionType
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlconstraintrelationship import DmlConstraintRelationship
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmldiagramdirection import DmlDiagramDirection
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlelementtype import DmlElementType
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlmodelid import DmlModelId
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlmodelidguid import DmlModelIdGuid
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlmodelidinteger import DmlModelIdInteger
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlpointtype import DmlPointType
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringToIntBidirectionalMap = _lazy_import(globals(), 'StringToIntBidirectionalMap', 'aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap', 'StringToIntBidirectionalMap')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    DmlAlgorithmType = _lazy_import(globals(), 'DmlAlgorithmType', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlalgorithmtype', 'DmlAlgorithmType')
    DmlAxisType = _lazy_import(globals(), 'DmlAxisType', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlaxistype', 'DmlAxisType')
    DmlBooleanOperator = _lazy_import(globals(), 'DmlBooleanOperator', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlbooleanoperator', 'DmlBooleanOperator')
    DmlChildOrder = _lazy_import(globals(), 'DmlChildOrder', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlchildorder', 'DmlChildOrder')
    DmlConnectionType = _lazy_import(globals(), 'DmlConnectionType', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlconnectiontype', 'DmlConnectionType')
    DmlConstraintRelationship = _lazy_import(globals(), 'DmlConstraintRelationship', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlconstraintrelationship', 'DmlConstraintRelationship')
    DmlDiagramDirection = _lazy_import(globals(), 'DmlDiagramDirection', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmldiagramdirection', 'DmlDiagramDirection')
    DmlElementType = _lazy_import(globals(), 'DmlElementType', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlelementtype', 'DmlElementType')
    DmlModelIdGuid = _lazy_import(globals(), 'DmlModelIdGuid', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlmodelidguid', 'DmlModelIdGuid')
    DmlModelIdInteger = _lazy_import(globals(), 'DmlModelIdInteger', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlmodelidinteger', 'DmlModelIdInteger')
    DmlPointType = _lazy_import(globals(), 'DmlPointType', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlpointtype', 'DmlPointType')


def algorithm_type_to_dml(value: DmlAlgorithmType) -> str:
    from aspose.words_foss.rw.dml import dmldiagramenum
    return dmldiagramenum.__algorithm_type_map.get_value(int(value), "")


def axis_type_list_to_dml(value: list[DmlAxisType]) -> str:
    from aspose.words_foss.rw.dml import dmldiagramenum
    builder = StringBuilder()
    for item in value:
        builder.append(axis_type_to_dml(item))
        builder.append(dmldiagramenum.__list_separator)
    return builder.to_string().strip()


def axis_type_to_dml(value: DmlAxisType) -> str:
    from aspose.words_foss.rw.dml import dmldiagramenum
    return dmldiagramenum.__axis_type_map.get_value(int(value), "")


def bool_list_to_dml(value: list[bool]) -> str:
    from aspose.words_foss.rw.dml import dmldiagramenum
    builder = StringBuilder()
    for b in value:
        builder.append("true" if b else "false")
        builder.append(dmldiagramenum.__list_separator)
    return builder.to_string().strip()


def boolean_operator_to_dml(value: DmlBooleanOperator) -> str:
    from aspose.words_foss.rw.dml import dmldiagramenum
    return dmldiagramenum.__boolean_operator_map.get_value(int(value), "")


def child_order_to_dml(value: DmlChildOrder) -> str:
    from aspose.words_foss.rw.dml import dmldiagramenum
    return dmldiagramenum.__child_order_map.get_value(int(value), "")


def connection_type_to_dml(value: DmlConnectionType) -> str:
    from aspose.words_foss.rw.dml import dmldiagramenum
    return dmldiagramenum.__connection_type_map.get_value(int(value), "")


def constraint_relationship_to_dml(value: DmlConstraintRelationship) -> str:
    from aspose.words_foss.rw.dml import dmldiagramenum
    return dmldiagramenum.__constraint_relationship_map.get_value(int(value), "")


def direction_to_dml(value: DmlDiagramDirection) -> str:
    from aspose.words_foss.rw.dml import dmldiagramenum
    return dmldiagramenum.__direction_map.get_value(int(value), "")


def dml_to_algorithm_type(value: str) -> DmlAlgorithmType:
    from aspose.words_foss.rw.dml import dmldiagramenum
    return DmlAlgorithmType(dmldiagramenum.__algorithm_type_map.get_value(value, 0))


def dml_to_axis_type(value: str) -> DmlAxisType:
    from aspose.words_foss.rw.dml import dmldiagramenum
    return DmlAxisType(dmldiagramenum.__axis_type_map.get_value(value, int(DmlAxisType.None_)))


def dml_to_axis_type_list(value: str) -> list[DmlAxisType]:
    from aspose.words_foss.rw.dml import dmldiagramenum
    list_items = value.split(dmldiagramenum.__list_separator)
    return [dml_to_axis_type(item) for item in list_items]


def dml_to_bool_list(value: str) -> list[bool]:
    from aspose.words_foss.rw.dml import dmldiagramenum
    list_items = value.split(dmldiagramenum.__list_separator)
    return [AnyXmlReader.convert_to_bool(item) for item in list_items]


def dml_to_boolean_operator(value: str) -> DmlBooleanOperator:
    from aspose.words_foss.rw.dml import dmldiagramenum
    return DmlBooleanOperator(
        dmldiagramenum.__boolean_operator_map.get_value(value, int(DmlBooleanOperator.None_)))


def dml_to_child_order(value: str) -> DmlChildOrder:
    from aspose.words_foss.rw.dml import dmldiagramenum
    return DmlChildOrder(dmldiagramenum.__child_order_map.get_value(value, int(DmlChildOrder.Bottom)))


def dml_to_connection_type(value: str) -> DmlConnectionType:
    from aspose.words_foss.rw.dml import dmldiagramenum
    return DmlConnectionType(
        dmldiagramenum.__connection_type_map.get_value(value, int(DmlConnectionType.ParentOf)))


def dml_to_constraint_relationship(value: str) -> DmlConstraintRelationship:
    from aspose.words_foss.rw.dml import dmldiagramenum
    return DmlConstraintRelationship(
        dmldiagramenum.__constraint_relationship_map.get_value(value, int(DmlConstraintRelationship.Self)))


def dml_to_direction(value: str) -> DmlDiagramDirection:
    from aspose.words_foss.rw.dml import dmldiagramenum
    return DmlDiagramDirection(
        dmldiagramenum.__direction_map.get_value(value, int(DmlDiagramDirection.Normal)))


def dml_to_element_type(value: str) -> DmlElementType:
    from aspose.words_foss.rw.dml import dmldiagramenum
    return DmlElementType(dmldiagramenum.__element_type_map.get_value(value, int(DmlElementType.All)))


def dml_to_element_type_list(value: str) -> list[DmlElementType]:
    from aspose.words_foss.rw.dml import dmldiagramenum
    list_items = value.split(dmldiagramenum.__list_separator)
    return [dml_to_element_type(item) for item in list_items]


def dml_to_int_list(value: str) -> list[int]:
    from aspose.words_foss.rw.dml import dmldiagramenum
    list_items = value.split(dmldiagramenum.__list_separator)
    return [formatterpal.xml_to_int(item) for item in list_items]


def dml_to_model_id(value: str) -> DmlModelId:
    if not stringutil.has_chars(value):
        return None
    int_value = formatterpal.try_parse_int(value)
    if int_value == -2147483648:
        return DmlModelIdGuid(value)
    return DmlModelIdInteger(int_value)


def dml_to_point_type(value: str) -> DmlPointType:
    from aspose.words_foss.rw.dml import dmldiagramenum
    return DmlPointType(dmldiagramenum.__point_type_map.get_value(value, int(DmlPointType.Node)))


def element_type_list_to_dml(value: list[DmlElementType]) -> str:
    from aspose.words_foss.rw.dml import dmldiagramenum
    builder = StringBuilder()
    for item in value:
        builder.append(element_type_to_dml(item))
        builder.append(dmldiagramenum.__list_separator)
    return builder.to_string().strip()


def element_type_to_dml(value: DmlElementType) -> str:
    from aspose.words_foss.rw.dml import dmldiagramenum
    return dmldiagramenum.__element_type_map.get_value(int(value), "")


def int_list_to_dml(value: list[int]) -> str:
    from aspose.words_foss.rw.dml import dmldiagramenum
    builder = StringBuilder()
    for item in value:
        builder.append(item)
        builder.append(dmldiagramenum.__list_separator)
    return builder.to_string().strip()


def is_direction(value: str) -> bool:
    from aspose.words_foss.rw.dml import dmldiagramenum
    return not StringToIntBidirectionalMap.is_null_substitute(
        dmldiagramenum.__direction_map.try_get_value(value))


def model_id_to_dml(value: DmlModelId) -> str:
    if isinstance(value, DmlModelIdInteger):
        return value.to_string()
    if isinstance(value, DmlModelIdGuid):
        return "{" + value.to_string().upper() + "}"
    return ""


def point_type_to_dml(value: DmlPointType) -> str:
    from aspose.words_foss.rw.dml import dmldiagramenum
    return dmldiagramenum.__point_type_map.get_value(int(value), "")
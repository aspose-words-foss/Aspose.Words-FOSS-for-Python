from __future__ import annotations
from aspose.words_foss.model.document.saveformat import SaveFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.document.visitoraction import VisitorAction
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')


class OfficeMathToShapeConverter:
    def __init__(self, document: "Document", saveFormat: SaveFormat) -> None:
        self.__document: "Document" = document
        self.__save_format: SaveFormat = saveFormat
        self.__converted_office_math_to_shape: "dict[OfficeMath, Shape]" = {}
        self.__shape_to_converted_office_math: "dict[ShapeBase, OfficeMath]" = {}

    def apply_special_preserve_attribute(self, officeMath: "OfficeMath", mathShape: "Shape") -> None:
        # Do nothing.
        pass

    @property
    def converted_office_math_to_shape(self) -> "dict[OfficeMath, Shape]":
        return self.__converted_office_math_to_shape

    def insert_shape_at_compatible_tree_level(self, officeMath: "OfficeMath", mathShape: "Shape") -> None:
        officeMath.set_document(self.__document)
        nodeutil.insert_shape_at_compatible_tree_level(officeMath, mathShape)

    def revert(self) -> None:
        # Office Math is converted to shape with special attribute when document is saved
        # to DOC or WML or RTF formats. Reverts these changes back to get original Model.
        for office_math, math_shape in self.__converted_office_math_to_shape.items():
            self.insert_shape_at_compatible_tree_level(office_math, math_shape)
            math_shape.remove()

    @property
    def shape_to_converted_office_math(self) -> "dict[ShapeBase, OfficeMath]":
        return self.__shape_to_converted_office_math

    def visit_office_math_end(self, officeMath: "OfficeMath", validator: "DocumentValidator") -> VisitorAction:
        return VisitorAction.Continue

    def visit_office_math_start(self, officeMath: "OfficeMath", validator: "DocumentValidator") -> VisitorAction:
        return VisitorAction.Continue

    def warn(self, type: WarningType, source: WarningSource, description: str) -> None:
        warning_callback = self.__document.warning_callback
        if warning_callback is not None:
            warning_callback.warning(WarningInfo(type, source, description))
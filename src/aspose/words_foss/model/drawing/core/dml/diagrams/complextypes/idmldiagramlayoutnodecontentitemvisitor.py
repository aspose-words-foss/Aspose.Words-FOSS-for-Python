from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlalgorithm import DmlAlgorithm
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlchoose import DmlChoose
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlconstraintlist import DmlConstraintList
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlforeach import DmlForEach
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnode import DmlDiagramLayoutNode
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmllayoutvariablepropertyset import DmlLayoutVariablePropertySet
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlpresentationof import DmlPresentationOf
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlnumericrulelist import DmlNumericRuleList
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramshape import DmlDiagramShape


class IDmlDiagramLayoutNodeContentItemVisitor(ABC):
    @abstractmethod
    def visit_algorithm(self, algorithm: "DmlAlgorithm") -> None:
        raise NotImplementedError

    @abstractmethod
    def visit_choose(self, choose: "DmlChoose") -> None:
        raise NotImplementedError

    @abstractmethod
    def visit_constraint_list(self, constraintList: "DmlConstraintList") -> None:
        raise NotImplementedError

    @abstractmethod
    def visit_for_each(self, forEach: "DmlForEach") -> None:
        raise NotImplementedError

    @abstractmethod
    def visit_layout_node(self, layoutNode: "DmlDiagramLayoutNode") -> None:
        raise NotImplementedError

    @abstractmethod
    def visit_layout_variable_property_set(self, layoutVariablePropertySet: "DmlLayoutVariablePropertySet") -> None:
        raise NotImplementedError

    @abstractmethod
    def visit_presentation_of(self, presentationOf: "DmlPresentationOf") -> None:
        raise NotImplementedError

    @abstractmethod
    def visit_rule_list(self, ruleList: "DmlNumericRuleList") -> None:
        raise NotImplementedError

    @abstractmethod
    def visit_shape(self, shape: "DmlDiagramShape") -> None:
        raise NotImplementedError
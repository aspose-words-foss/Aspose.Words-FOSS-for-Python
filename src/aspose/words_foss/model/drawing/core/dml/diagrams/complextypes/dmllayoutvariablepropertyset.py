from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitem import DmlDiagramLayoutNodeContentItem
from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybagparentprovider import IDmlHierarchicalPropertyBagParentProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlanimlevel import DmlAnimLevel
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlanimone import DmlAnimOne
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmldiagramdirection import DmlDiagramDirection
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitemtype import DmlDiagramLayoutNodeContentItemType
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmldiagramnodecount import DmlDiagramNodeCount
    from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag import DmlHierarchicalPropertyBag
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlhierbranchstyle import DmlHierBranchStyle
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmllayoutvariableattr import DmlLayoutVariableAttr
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlresizehandles import DmlResizeHandles
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.idmldiagramlayoutnodecontentitemvisitor import IDmlDiagramLayoutNodeContentItemVisitor
    from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybag import IDmlHierarchicalPropertyBag
else:
    DmlAnimLevel = _lazy_import(globals(), 'DmlAnimLevel', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlanimlevel', 'DmlAnimLevel')
    DmlAnimOne = _lazy_import(globals(), 'DmlAnimOne', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlanimone', 'DmlAnimOne')
    DmlDiagramDirection = _lazy_import(globals(), 'DmlDiagramDirection', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmldiagramdirection', 'DmlDiagramDirection')
    DmlDiagramLayoutNodeContentItemType = _lazy_import(globals(), 'DmlDiagramLayoutNodeContentItemType', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitemtype', 'DmlDiagramLayoutNodeContentItemType')
    DmlDiagramNodeCount = _lazy_import(globals(), 'DmlDiagramNodeCount', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmldiagramnodecount', 'DmlDiagramNodeCount')
    DmlHierarchicalPropertyBag = _lazy_import(globals(), 'DmlHierarchicalPropertyBag', 'aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag', 'DmlHierarchicalPropertyBag')
    DmlHierBranchStyle = _lazy_import(globals(), 'DmlHierBranchStyle', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlhierbranchstyle', 'DmlHierBranchStyle')
    DmlLayoutVariableAttr = _lazy_import(globals(), 'DmlLayoutVariableAttr', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmllayoutvariableattr', 'DmlLayoutVariableAttr')
    DmlResizeHandles = _lazy_import(globals(), 'DmlResizeHandles', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlresizehandles', 'DmlResizeHandles')


class DmlLayoutVariablePropertySet(DmlDiagramLayoutNodeContentItem):
    __default_pr: DmlLayoutVariablePropertySet = None

    class DmlLayoutVariablePropertySetParentBagProvider(IDmlHierarchicalPropertyBagParentProvider):
        def __init__(self, parentPr: DmlLayoutVariablePropertySet) -> None:
            super().__init__()
            self.__parent_pr: DmlLayoutVariablePropertySet = parentPr

        def clone(self) -> IDmlHierarchicalPropertyBagParentProvider:
            lhs = copy.copy(self)
            if self.__parent_pr is not None:
                lhs.__parent_pr = self.__parent_pr.clone()
            return lhs

        @property
        def parent_bag(self) -> IDmlHierarchicalPropertyBag:
            if self.__parent_pr is not None:
                return self.__parent_pr._DmlLayoutVariablePropertySet__pr_bag
            return None

    @classmethod
    def _static_init(cls) -> None:
        default_pr = DmlLayoutVariablePropertySet()
        cls.__default_pr = default_pr
        default_pr.set_property(DmlLayoutVariableAttr.OrgChart, False)
        default_pr.set_property(DmlLayoutVariableAttr.ChildMax, DmlDiagramNodeCount(-1))
        default_pr.set_property(DmlLayoutVariableAttr.ChildPref, DmlDiagramNodeCount(-1))
        default_pr.set_property(DmlLayoutVariableAttr.BulletEnabled, False)
        default_pr.set_property(DmlLayoutVariableAttr.Direction, DmlDiagramDirection.Normal)
        default_pr.set_property(DmlLayoutVariableAttr.HierBranchStyle, DmlHierBranchStyle.Standard)
        default_pr.set_property(DmlLayoutVariableAttr.AnimOne, DmlAnimOne.One)
        default_pr.set_property(DmlLayoutVariableAttr.AnimLevel, DmlAnimLevel.None_)
        default_pr.set_property(DmlLayoutVariableAttr.ResizeHandles, DmlResizeHandles.Relative)

    def __init__(self) -> None:
        super().__init__()
        self.__pr_bag: IDmlHierarchicalPropertyBag = DmlHierarchicalPropertyBag()
        self.__pr_bag.parent_bag_provider = (
            DmlLayoutVariablePropertySet.DmlLayoutVariablePropertySetParentBagProvider(
                DmlLayoutVariablePropertySet.__default_pr
            )
        )

    def accept(self, visitor: IDmlDiagramLayoutNodeContentItemVisitor) -> None:
        visitor.visit_layout_variable_property_set(self)

    @property
    def anim_level(self) -> DmlAnimLevel:
        return DmlAnimLevel(self.get_property(DmlLayoutVariableAttr.AnimLevel))

    @anim_level.setter
    def anim_level(self, value: DmlAnimLevel) -> None:
        self.set_property(DmlLayoutVariableAttr.AnimLevel, value)

    @property
    def anim_one(self) -> DmlAnimOne:
        return DmlAnimOne(self.get_property(DmlLayoutVariableAttr.AnimOne))

    @anim_one.setter
    def anim_one(self, value: DmlAnimOne) -> None:
        self.set_property(DmlLayoutVariableAttr.AnimOne, value)

    @property
    def bullet_enabled(self) -> bool:
        return bool(self.get_property(DmlLayoutVariableAttr.BulletEnabled))

    @bullet_enabled.setter
    def bullet_enabled(self, value: bool) -> None:
        self.set_property(DmlLayoutVariableAttr.BulletEnabled, value)

    @property
    def child_max(self) -> DmlDiagramNodeCount:
        return self.get_property(DmlLayoutVariableAttr.ChildMax)

    @child_max.setter
    def child_max(self, value: DmlDiagramNodeCount) -> None:
        self.set_property(DmlLayoutVariableAttr.ChildMax, value)

    @property
    def child_pref(self) -> DmlDiagramNodeCount:
        return self.get_property(DmlLayoutVariableAttr.ChildPref)

    @child_pref.setter
    def child_pref(self, value: DmlDiagramNodeCount) -> None:
        self.set_property(DmlLayoutVariableAttr.ChildPref, value)

    def clone(self) -> DmlLayoutVariablePropertySet:
        lhs = copy.copy(self)
        lhs.__pr_bag = self.__pr_bag.clone()
        if self.has_extensions:
            lhs.extensions = self.clone_extensions()
        return lhs

    @property
    def content_item_type(self) -> DmlDiagramLayoutNodeContentItemType:
        return DmlDiagramLayoutNodeContentItemType.LayoutVariablePropertySet

    def deep_copy(self) -> DmlDiagramLayoutNodeContentItem:
        return self.clone()

    @property
    def direction(self) -> DmlDiagramDirection:
        return DmlDiagramDirection(self.get_property(DmlLayoutVariableAttr.Direction))

    @direction.setter
    def direction(self, value: DmlDiagramDirection) -> None:
        self.set_property(DmlLayoutVariableAttr.Direction, value)

    def get_direct_property(self, attr: DmlLayoutVariableAttr) -> object:
        return self.__pr_bag.get_direct_property(int(attr))

    def get_property(self, attr: DmlLayoutVariableAttr) -> object:
        return self.__pr_bag.get_property(int(attr))

    @property
    def hier_branch(self) -> DmlHierBranchStyle:
        return DmlHierBranchStyle(self.get_property(DmlLayoutVariableAttr.HierBranchStyle))

    @hier_branch.setter
    def hier_branch(self, value: DmlHierBranchStyle) -> None:
        self.set_property(DmlLayoutVariableAttr.HierBranchStyle, value)

    def is_property_specified(self, attr: DmlLayoutVariableAttr) -> bool:
        return self.__pr_bag.is_property_specified(int(attr))

    @property
    def org_chart(self) -> bool:
        return bool(self.get_property(DmlLayoutVariableAttr.OrgChart))

    @org_chart.setter
    def org_chart(self, value: bool) -> None:
        self.set_property(DmlLayoutVariableAttr.OrgChart, value)

    @property
    def resize_handles(self) -> DmlResizeHandles:
        return DmlResizeHandles(self.get_property(DmlLayoutVariableAttr.ResizeHandles))

    @resize_handles.setter
    def resize_handles(self, value: DmlResizeHandles) -> None:
        self.set_property(DmlLayoutVariableAttr.ResizeHandles, value)

    def set_parent(self, parent: DmlLayoutVariablePropertySet) -> None:
        self.__pr_bag.parent_bag_provider = (
            DmlLayoutVariablePropertySet.DmlLayoutVariablePropertySetParentBagProvider(parent)
        )

    def set_property(self, attr: DmlLayoutVariableAttr, value: object) -> None:
        self.__pr_bag.set_property(int(attr), value)


DmlLayoutVariablePropertySet._static_init()
from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybagparentprovider import IDmlHierarchicalPropertyBagParentProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs import DmlChartDataLabelAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmarkerattr import DmlChartMarkerAttr
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
    from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag import DmlHierarchicalPropertyBag
    from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybag import IDmlHierarchicalPropertyBag
    from aspose.words_foss.model.drawing.charts.markersymbol import MarkerSymbol
else:
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    DmlChartDataLabelAttrs = _lazy_import(globals(), 'DmlChartDataLabelAttrs', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs', 'DmlChartDataLabelAttrs')
    DmlChartMarkerAttr = _lazy_import(globals(), 'DmlChartMarkerAttr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmarkerattr', 'DmlChartMarkerAttr')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlExtensionListSource = _lazy_import(globals(), 'DmlExtensionListSource', 'aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource', 'DmlExtensionListSource')
    DmlHierarchicalPropertyBag = _lazy_import(globals(), 'DmlHierarchicalPropertyBag', 'aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag', 'DmlHierarchicalPropertyBag')
    MarkerSymbol = _lazy_import(globals(), 'MarkerSymbol', 'aspose.words_foss.model.drawing.charts.markersymbol', 'MarkerSymbol')


class DmlChartMarkerPr:
    __defaults: DmlChartMarkerPr = None

    class DmlChartMarkerPrParentBagProvider(IDmlHierarchicalPropertyBagParentProvider):
        def __init__(self, parentPr: DmlChartMarkerPr) -> None:
            self.__parent_pr: DmlChartMarkerPr = parentPr

        def clone(self) -> IDmlHierarchicalPropertyBagParentProvider:
            clone = copy.copy(self)
            if self.__parent_pr is not None:
                clone.__parent_pr = self.__parent_pr.clone()
            return clone

        @property
        def parent_bag(self) -> IDmlHierarchicalPropertyBag:
            if self.__parent_pr is not None:
                return self.__parent_pr._DmlChartMarkerPr__property_bag
            return None

    @classmethod
    def _static_init(cls) -> None:
        cls.__defaults = DmlChartMarkerPr()
        cls.__defaults.set_property(DmlChartMarkerAttr.Symbol, MarkerSymbol.Default)
        cls.__defaults.set_property(DmlChartMarkerAttr.Size, 7)
        cls.__defaults.set_property(DmlChartMarkerAttr.SpPr, DmlChartSpPr())
        cls.__defaults.set_property(DmlChartMarkerAttr.Extensions, None)

    def __init__(self) -> None:
        self.__property_bag: IDmlHierarchicalPropertyBag = DmlHierarchicalPropertyBag()
        self.set_parent(DmlChartMarkerPr.__defaults)

    def clear(self) -> None:
        self.__property_bag.remove_all()
        self.__property_bag.extension_properties = None

    def clone(self) -> DmlChartMarkerPr:
        lhs = copy.copy(self)
        lhs.__property_bag = self.__property_bag.clone()

        sp_pr = self.get_direct_property(DmlChartMarkerAttr.SpPr)
        if sp_pr is not None:
            lhs.set_property(DmlChartMarkerAttr.SpPr, sp_pr.clone())

        extensions = self.get_direct_property(DmlChartMarkerAttr.Extensions)
        if extensions is not None:
            lhs.set_property(
                DmlChartMarkerAttr.Extensions,
                DmlExtensionListSource.clone_extensions(extensions),
            )

        return lhs

    @property
    def count(self) -> int:
        return self.__property_bag.count

    def get_direct_property(self, attr: DmlChartMarkerAttr) -> object:
        return self.__property_bag.get_direct_property(int(attr))

    def get_property(self, attr: DmlChartMarkerAttr) -> object:
        return self.__property_bag.get_property(int(attr))

    @property
    def has_non_default_formatting(self) -> bool:
        attributes_to_ignore = IntList()

        # Ignore empty SpPr properties.
        sp_pr = self.get_direct_property(DmlChartMarkerAttr.SpPr)
        if sp_pr is None or sp_pr.is_empty:
            attributes_to_ignore.add(int(DmlChartDataLabelAttrs.SpPr))

        return self.__property_bag.has_non_default_formatting(
            attributes_to_ignore.to_array(), None
        )

    def is_property_specified(self, attr: DmlChartMarkerAttr) -> bool:
        return self.__property_bag.is_property_specified(int(attr))

    def remove_property(self, attr: DmlChartMarkerAttr) -> None:
        self.__property_bag.remove(int(attr))

    def set_parent(self, parentBag: DmlChartMarkerPr) -> None:
        self.__property_bag.parent_bag_provider = (
            DmlChartMarkerPr.DmlChartMarkerPrParentBagProvider(parentBag)
        )

    def set_property(self, attr: DmlChartMarkerAttr, value: object) -> None:
        self.__property_bag.set_property(int(attr), value)


DmlChartMarkerPr._static_init()
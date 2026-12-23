from __future__ import annotations

import copy
from typing import overload

from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatapointattr import DmlChartDataPointAttr
from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybagparentprovider import IDmlHierarchicalPropertyBagParentProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.words_foss.model.drawing.charts.chartmarker import ChartMarker
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
    from aspose.words_foss.model.drawing.core.dml import dmlextensionuri
    from aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag import DmlHierarchicalPropertyBag
    from aspose.words_foss.model.drawing.core.dml.common.idmlhierarchicalpropertybag import IDmlHierarchicalPropertyBag
    from aspose.words_foss.model.drawing.charts.core import dmlchartutil
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    StringToObjDictionary = _lazy_import(globals(), 'StringToObjDictionary', 'aspose.foundation.collections.auto.stringtoobjdictionary', 'StringToObjDictionary')
    DmlExtensionListSource = _lazy_import(globals(), 'DmlExtensionListSource', 'aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource', 'DmlExtensionListSource')
    dmlextensionuri = _lazy_import(globals(), 'dmlextensionuri', 'aspose.words_foss.model.drawing.core.dml', 'dmlextensionuri')
    DmlHierarchicalPropertyBag = _lazy_import(globals(), 'DmlHierarchicalPropertyBag', 'aspose.words_foss.model.drawing.core.dml.common.dmlhierarchicalpropertybag', 'DmlHierarchicalPropertyBag')
    dmlchartutil = _lazy_import(globals(), 'dmlchartutil', 'aspose.words_foss.model.drawing.charts.core', 'dmlchartutil')


class DmlChartDataPointPr:

    class DmlChartDataPointPrParentBagProvider(IDmlHierarchicalPropertyBagParentProvider):
        def __init__(self, parentPr: DmlChartDataPointPr) -> None:
            self.__parent_pr = parentPr

        def clone(self) -> IDmlHierarchicalPropertyBagParentProvider:
            result = copy.copy(self)
            if self.__parent_pr is not None:
                result.__parent_pr = self.__parent_pr.clone()
            return result

        @property
        def parent_bag(self) -> IDmlHierarchicalPropertyBag:
            parent = self.__parent_pr
            if parent is None:
                return None
            return parent._DmlChartDataPointPr__property_bag

    @overload
    def __init__(self, isDefaultTag: bool, /) -> None: ...
    @overload
    def __init__(self, doc: DocumentBase, /) -> None: ...
    def __init__(self, isDefaultTag: bool | DocumentBase, /) -> None:
        self.__property_bag = DmlHierarchicalPropertyBag()
        self.__parent_pr = None
        if isinstance(isDefaultTag, bool):
            # WORDSNET-12521
            # Because unexpected behaviour while in multi-threading mode
            # We have to create DEFAULTS every time when DmlChartDataPointPr is created.
            # It helps to avoid changing of DEFAULT tags.
            # It will be removed after the issue is fixed.
            return
        self.set_parent(DmlChartDataPointPr.get_defaults(isDefaultTag))

    def clear(self) -> None:
        self.__property_bag.remove_all()
        self.__property_bag.extension_properties = None

    def clone(self) -> DmlChartDataPointPr:
        lhs = copy.copy(self)
        lhs.__property_bag = self.__property_bag.clone()

        marker = self.get_direct_property(DmlChartDataPointAttr.Marker)
        if marker is not None:
            lhs.set_property(DmlChartDataPointAttr.Marker, marker.clone())

        sp_pr = self.get_direct_property(DmlChartDataPointAttr.SpPr)
        if sp_pr is not None:
            lhs.set_property(DmlChartDataPointAttr.SpPr, sp_pr.clone())

        options = self.get_direct_property(DmlChartDataPointAttr.PictureOptions)
        if options is not None:
            lhs.set_property(DmlChartDataPointAttr.PictureOptions, options.clone())

        extensions = self.get_direct_property(DmlChartDataPointAttr.Extensions)
        if extensions is not None:
            lhs.set_property(
                DmlChartDataPointAttr.Extensions,
                DmlExtensionListSource.clone_extensions(extensions),
            )

        return lhs

    def copy_direct_properties_from(self, pointPr: DmlChartDataPointPr) -> None:
        for attribute in DmlChartDataPointAttr:
            if not pointPr.is_property_specified(attribute) or attribute == DmlChartDataPointAttr.Index:
                continue

            value = pointPr.get_direct_property(attribute)

            if attribute == DmlChartDataPointAttr.Marker:
                if value is not None:
                    value = value.clone()
            elif attribute == DmlChartDataPointAttr.SpPr:
                if value is not None:
                    value = value.clone()
            elif attribute == DmlChartDataPointAttr.PictureOptions:
                if value is not None:
                    value = value.clone()
            elif attribute == DmlChartDataPointAttr.Extensions:
                self.copy_extensions_from(value)
                continue

            self.set_property(attribute, value)

    def copy_extensions_from(self, source: StringToObjDictionary[DmlExtension]) -> None:
        if source is None:
            return

        extensions = self.get_direct_property(DmlChartDataPointAttr.Extensions)
        if extensions is None:
            extensions = StringToObjDictionary(False)

        are_extensions_copied = False

        for ext in source.values:
            # Let's skip copying unique ID.
            if stringutil.equals_ordinal_ignore_case(ext.uri, dmlextensionuri.UniqueId):
                continue

            extensions[ext.uri] = ext.clone()
            are_extensions_copied = True

        if are_extensions_copied:
            self.set_property(DmlChartDataPointAttr.Extensions, extensions)

    @staticmethod
    def get_defaults(doc: DocumentBase) -> DmlChartDataPointPr:
        # WORDSNET-24940 The defaults depend on the document version (7.2.2.2 AppVersion (Application Version)).
        is_2007_or_lower = dmlchartutil.is_ms_word_2007_or_lower(doc)

        defaults = DmlChartDataPointPr(True)
        defaults.set_property(DmlChartDataPointAttr.Index, 0)
        defaults.set_property(DmlChartDataPointAttr.Explosion, -1)
        defaults.set_property(DmlChartDataPointAttr.InvertIfNegative, not is_2007_or_lower)
        defaults.set_property(DmlChartDataPointAttr.Bubble3D, False)
        defaults.set_property(DmlChartDataPointAttr.Marker, None)
        defaults.set_property(DmlChartDataPointAttr.SpPr, None)
        defaults.set_property(DmlChartDataPointAttr.PictureOptions, None)
        defaults.set_property(DmlChartDataPointAttr.Extensions, None)
        return defaults

    def get_direct_property(self, attr: DmlChartDataPointAttr) -> object:
        return self.__property_bag.get_direct_property(int(attr))

    def get_inherited_property(self, attr: DmlChartDataPointAttr) -> object:
        return self.__property_bag.parent_bag_provider.parent_bag.get_property(int(attr))

    def get_property(self, attr: DmlChartDataPointAttr) -> object:
        return self.__property_bag.get_property(int(attr))

    @property
    def has_non_default_formatting(self) -> bool:
        marker = self.get_direct_property(DmlChartDataPointAttr.Marker)
        if marker is not None and marker.has_non_default_formatting:
            return True

        attributes_to_ignore = IntList()

        # Ignore since each point has its own index.
        attributes_to_ignore.add(int(DmlChartDataPointAttr.Index))
        attributes_to_ignore.add(int(DmlChartDataPointAttr.Marker))  # Already checked.
        attributes_to_ignore.add(int(DmlChartDataPointAttr.Extensions))  # Checked separately below.

        # Ignore empty SpPr properties.
        sp_pr = self.get_direct_property(DmlChartDataPointAttr.SpPr)
        if sp_pr is None or sp_pr.is_empty:
            attributes_to_ignore.add(int(DmlChartDataPointAttr.SpPr))

        if self.__property_bag.has_non_default_formatting(attributes_to_ignore.to_array(), None):
            return True

        extensions = self.get_direct_property(DmlChartDataPointAttr.Extensions)

        if extensions is not None:
            for uri in extensions.keys:
                # Ignore UniqueId since it seems it has no any useful information.
                # If another extension exists, just consider that the extensions are different (no way to
                # compare them now).
                if not stringutil.equals_ordinal_ignore_case(uri, dmlextensionuri.UniqueId):
                    return True

        return False

    def is_property_specified(self, attr: DmlChartDataPointAttr) -> bool:
        return self.__property_bag.is_property_specified(int(attr))

    def remove_property(self, attr: DmlChartDataPointAttr) -> None:
        self.__property_bag.remove(int(attr))

    def set_marker_parent(self, marker: ChartMarker) -> None:
        if marker is None:
            return

        parent_marker = self.__parent_pr.get_direct_property(DmlChartDataPointAttr.Marker)
        if parent_marker is not None:
            marker.marker_pr.set_parent(parent_marker.marker_pr)

    def set_parent(self, parentBag: DmlChartDataPointPr) -> None:
        self.__property_bag.parent_bag_provider = DmlChartDataPointPr.DmlChartDataPointPrParentBagProvider(parentBag)
        self.__parent_pr = parentBag

        self.set_marker_parent(self.get_direct_property(DmlChartDataPointAttr.Marker))

    def set_property(self, attr: DmlChartDataPointAttr, value: object) -> None:
        self.__property_bag.set_property(int(attr), value)

        if attr == DmlChartDataPointAttr.Marker:
            self.set_marker_parent(value)
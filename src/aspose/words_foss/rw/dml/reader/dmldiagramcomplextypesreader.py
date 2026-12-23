from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlcolortransformcategory import DmlColorTransformCategory
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_anim_level
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_anim_one
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_direction
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_hier_branch_style
    from aspose.words_foss.rw.dml.dmldiagramenum import dml_to_resize_handles
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmldiagramnodecount import DmlDiagramNodeCount
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramstring import DmlDiagramString
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmllayoutvariablepropertyset import DmlLayoutVariablePropertySet
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    DmlColorTransformCategory = _lazy_import(globals(), 'DmlColorTransformCategory', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlcolortransformcategory', 'DmlColorTransformCategory')
    dml_to_anim_level = _lazy_import(globals(), 'dml_to_anim_level', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_anim_level')
    dml_to_anim_one = _lazy_import(globals(), 'dml_to_anim_one', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_anim_one')
    dml_to_direction = _lazy_import(globals(), 'dml_to_direction', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_direction')
    dml_to_hier_branch_style = _lazy_import(globals(), 'dml_to_hier_branch_style', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_hier_branch_style')
    dml_to_resize_handles = _lazy_import(globals(), 'dml_to_resize_handles', 'aspose.words_foss.rw.dml.dmldiagramenum', 'dml_to_resize_handles')
    DmlDiagramNodeCount = _lazy_import(globals(), 'DmlDiagramNodeCount', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmldiagramnodecount', 'DmlDiagramNodeCount')
    DmlDiagramString = _lazy_import(globals(), 'DmlDiagramString', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramstring', 'DmlDiagramString')
    DmlLayoutVariablePropertySet = _lazy_import(globals(), 'DmlLayoutVariablePropertySet', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmllayoutvariablepropertyset', 'DmlLayoutVariablePropertySet')


class DmlDiagramComplexTypesReader(DmlReaderBase):

    def __init__(self, reader: NrxXmlReader) -> None:
        super().__init__()
        self.__reader: NrxXmlReader = reader

    @staticmethod
    def read_categories(reader: NrxXmlReader) -> list[DmlColorTransformCategory]:
        complex_types_reader = DmlDiagramComplexTypesReader(reader)
        categories: list[DmlColorTransformCategory] = []
        while reader.read_child("catLst"):
            local_name = reader.local_name
            if local_name == "cat":
                categories.append(complex_types_reader.read_category())
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(reader)
        return categories

    def read_category(self) -> DmlColorTransformCategory:
        category = DmlColorTransformCategory()
        # Two-argument ReadAttribute is the overload inherited from AnyXmlReader.
        category.category_type = AnyXmlReader.read_attribute(self.__reader, "type", "")
        category.priority = formatterpal.parse_int(
            AnyXmlReader.read_attribute(self.__reader, "pri", "0")
        )
        return category

    @staticmethod
    def read_layout_variable_list(reader: NrxXmlReader) -> DmlLayoutVariablePropertySet:
        var_list = DmlLayoutVariablePropertySet()
        tag_name = reader.local_name
        while reader.read_child(tag_name):
            local_name = reader.local_name
            if local_name == "orgChart":
                var_list.org_chart = reader.read_bool_attribute(False)
            elif local_name == "chMax":
                var_list.child_max = DmlDiagramNodeCount(reader.read_int_attribute(-1))
            elif local_name == "chPref":
                var_list.child_pref = DmlDiagramNodeCount(reader.read_int_attribute(-1))
            elif local_name == "bulletEnabled":
                var_list.bullet_enabled = reader.read_bool_attribute(False)
            elif local_name == "dir":
                var_list.direction = dml_to_direction(reader.read_attribute("norm"))
            elif local_name == "hierBranch":
                var_list.hier_branch = dml_to_hier_branch_style(reader.read_attribute("norm"))
            elif local_name == "animOne":
                var_list.anim_one = dml_to_anim_one(reader.read_attribute("one"))
            elif local_name == "animLvl":
                var_list.anim_level = dml_to_anim_level(reader.read_attribute("none"))
            elif local_name == "resizeHandles":
                var_list.resize_handles = dml_to_resize_handles(reader.read_attribute("rel"))
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(reader)
        return var_list

    @staticmethod
    def read_string(reader: NrxXmlReader) -> DmlDiagramString:
        dml_string = DmlDiagramString()
        dml_string.language = AnyXmlReader.read_attribute(reader, "lang", "")
        dml_string.value = reader.read_attribute("")
        return dml_string
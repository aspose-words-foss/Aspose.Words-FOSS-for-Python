from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.core.diagramnoderelation import DiagramNodeRelation
    from aspose.words_foss.model.drawing.core.editas import EditAs
    from aspose.words_foss.rw.vml.ivmlshapewritercontext import IVmlShapeWriterContext
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.rw.vml import vmlenum
    from aspose.words_foss.rw.vml import vmlutil
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    EditAs = _lazy_import(globals(), 'EditAs', 'aspose.words_foss.model.drawing.core.editas', 'EditAs')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    vmlenum = _lazy_import(globals(), 'vmlenum', 'aspose.words_foss.rw.vml', 'vmlenum')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')


class VmlDiagramWriter:
    def __init__(self, context: IVmlShapeWriterContext, builder: NrxXmlBuilder) -> None:
        self.__builder: NrxXmlBuilder = builder
        self.__context: IVmlShapeWriterContext = context
        self.__edit_as: str = None
        self.__attr_count: int = 0
        self.__style: str = None
        self.__scale_x: str = None
        self.__scale_y: str = None
        self.__font_size: str = None
        self.__constrain_bounds: str = None
        self.__autoformat: str = None
        self.__reverse: str = None
        self.__relations: list[DiagramNodeRelation] = None

    def add_attribute(self, key: int, value: object) -> None:
        self.__attr_count += 1

        if key == shapeattr.PseudoInline:
            # PseudoInline property is supported for DOC/RTF only.
            self.__attr_count -= 1
        elif key == shapeattr.EditAs:
            self.__edit_as = vmlenum.edit_as_to_vml(EditAs(value))
            self.__attr_count -= 1
        elif key == shapeattr.DiagramStyle:
            self.__style = formatterpal.int_to_xml(int(value))
        elif key == shapeattr.DiagramScaleX:
            self.__scale_x = formatterpal.int_to_xml(int(value))
        elif key == shapeattr.DiagramScaleY:
            self.__scale_y = formatterpal.int_to_xml(int(value))
        elif key == shapeattr.DiagramFontSize:
            self.__font_size = formatterpal.int_to_xml(int(value))
        elif key == shapeattr.DiagramConstrainBounds:
            self.__constrain_bounds = nrxxmlutil.int_array_to_xml(value)
        elif key == shapeattr.DiagramAutoFormat:
            self.__autoformat = vmlutil.bool_to_vml(value)
        elif key == shapeattr.DiagramReverse:
            self.__reverse = vmlutil.bool_to_vml(value)
        elif key == shapeattr.DiagramRelationsTable:
            self.__relations = value

    @property
    def edit_as(self) -> str:
        return self.__edit_as

    def write_diagram_element(self) -> None:
        # Example:
        # <o:diagram v:ext="edit" dgmstyle="12" dgmscalex="31402" dgmscaley="25941" dgmfontsize="4" constrainbounds="2374,2279,9718,9623" autoformat="t" reverse="t">
        #   <o:relationtable v:ext="edit">
        #     <o:rel v:ext="edit" idsrc="#_s1036" iddest="#_s1036" />
        #   </o:relationtable>
        if self.__attr_count > 0:
            self.__builder.start_element("o:diagram")

            self.__builder.write_attribute("v:ext", "edit")
            self.__builder.write_attribute("dgmstyle", self.__style)
            self.__builder.write_attribute("dgmscalex", self.__scale_x)
            self.__builder.write_attribute("dgmscaley", self.__scale_y)
            self.__builder.write_attribute("dgmfontsize", self.__font_size)
            self.__builder.write_attribute("constrainbounds", self.__constrain_bounds)
            self.__builder.write_attribute("autoformat", self.__autoformat)
            self.__builder.write_attribute("reverse", self.__reverse)

            if self.__relations is not None and len(self.__relations) > 0:
                self.__builder.start_element("o:relationtable")
                self.__builder.write_attribute("v:ext", "edit")

                for relation in self.__relations:
                    self.__builder.start_element("o:rel")
                    self.__builder.write_attribute("v:ext", "edit")
                    self.__builder.write_attribute("idsrc", self.__context.get_diagram_member_name(relation.A))
                    self.__builder.write_attribute("iddest", self.__context.get_diagram_member_name(relation.B))
                    self.__builder.write_attribute("idcntr", self.__context.get_diagram_member_name(relation.C))
                    self.__builder.end_element()  # o:rel

                self.__builder.end_element()  # o:relationtable

            self.__builder.end_element()  # o:diagram
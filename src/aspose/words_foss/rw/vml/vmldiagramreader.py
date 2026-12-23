from __future__ import annotations
from aspose.words_foss.rw.vml.vmlshapereaderbase import VmlShapeReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.diagramnoderelation import DiagramNodeRelation
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.rw.vml import vmlutil
    from aspose.words_foss.model.document import warningsource
    from aspose.words_foss.model.document import warningtype
else:
    DiagramNodeRelation = _lazy_import(globals(), 'DiagramNodeRelation', 'aspose.words_foss.model.drawing.core.diagramnoderelation', 'DiagramNodeRelation')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')
    warningsource = _lazy_import(globals(), 'warningsource', 'aspose.words_foss.model.document', 'warningsource')
    warningtype = _lazy_import(globals(), 'warningtype', 'aspose.words_foss.model.document', 'warningtype')


class VmlDiagramReader(VmlShapeReaderBase):

    @staticmethod
    def read_diagram(shape: ShapeBase, reader: NrxXmlReader) -> None:
        while reader.move_to_next_attribute():
            name = reader.local_name
            if name == "ext":
                # Always "edit", ignore.
                pass
            elif name == "dgmstyle":
                shape.set_shape_attr_internal(shapeattr.DiagramStyle, reader.value_as_int)
            elif name == "dgmscalex":
                shape.set_shape_attr_internal(shapeattr.DiagramScaleX, reader.value_as_int)
            elif name == "dgmscaley":
                shape.set_shape_attr_internal(shapeattr.DiagramScaleY, reader.value_as_int)
            elif name == "dgmfontsize":
                shape.set_shape_attr_internal(shapeattr.DiagramFontSize, reader.value_as_int)
            elif name == "constrainbounds":
                shape.set_shape_attr_internal(
                    shapeattr.DiagramConstrainBounds,
                    vmlutil.vml_to_int_array(reader.value),
                )
            elif name == "autoformat":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.DiagramAutoFormat, reader.value)
            elif name == "reverse":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.DiagramReverse, reader.value)
            else:
                reader.warn(
                    warningtype.WarningType.MinorFormattingLoss,
                    warningsource.WarningSource.Shapes,
                    VmlShapeReaderBase.WarningMessageFormat.format(name),
                )

        while reader.read_child("diagram"):
            if reader.local_name == "relationtable":  # o:relationtable
                VmlDiagramReader.read_diagram_relation_table(shape, reader)

    @staticmethod
    def read_diagram_node_relation(reader: NrxXmlReader) -> DiagramNodeRelation:
        relation = DiagramNodeRelation()

        while reader.move_to_next_attribute():
            value = reader.value

            name = reader.local_name
            if name == "ext":
                # Always "edit", ignore.
                pass
            elif name == "idsrc":
                relation.A = vmlutil.calculate_diagram_hash(value)
            elif name == "iddest":
                relation.B = vmlutil.calculate_diagram_hash(value)
            elif name == "idcntr":
                relation.C = vmlutil.calculate_diagram_hash(value)
            else:
                # Ignore other attributes.
                pass

        return relation

    @staticmethod
    def read_diagram_relation_table(shape: ShapeBase, reader: NrxXmlReader) -> None:
        # Attribute "v:ext" is always "edit", ignore.

        # Read "o:rel" child elements.

        relations_list: list[DiagramNodeRelation] = []

        while reader.read_child("relationtable"):
            if reader.local_name == "rel":  # o:rel
                relations_list.append(VmlDiagramReader.read_diagram_node_relation(reader))

        relations: list[DiagramNodeRelation] = list(relations_list)
        shape.set_shape_attr_internal(shapeattr.DiagramRelationsTable, relations)
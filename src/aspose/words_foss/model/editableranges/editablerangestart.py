from __future__ import annotations
from typing import overload

from aspose.words_foss.model.text.comment import Comment
from aspose.words_foss.model.nodes.idisplaceablebycustomxml import IDisplaceableByCustomXml
from aspose.words_foss.model.text.inodewithannotationid import INodeWithAnnotationId
from aspose.words_foss.model.nodes.node import Node
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.revisions.displacedbytype import DisplacedByType
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.editableranges.editortype import EditorType
else:
    DisplacedByType = _lazy_import(globals(), 'DisplacedByType', 'aspose.words_foss.model.revisions.displacedbytype', 'DisplacedByType')
    EditorType = _lazy_import(globals(), 'EditorType', 'aspose.words_foss.model.editableranges.editortype', 'EditorType')


class EditableRangeStart(Node, IDisplaceableByCustomXml, INodeWithAnnotationId):

    @overload
    def __init__(self, doc: DocumentBase, /) -> None: ...

    @overload
    def __init__(self, doc: DocumentBase, id: int, /) -> None: ...

    @overload
    def __init__(self, doc: DocumentBase, id: int, ed: str, edGrp: EditorType, /) -> None: ...

    @overload
    def __init__(self, doc: DocumentBase, id: int, ed: str, edGrp: EditorType, flags: int, /) -> None: ...

    def __init__(self, doc: DocumentBase, id: int = ..., ed: str = ..., edGrp: EditorType = ..., flags: int = ..., /) -> None:
        if id is ...:
            id = doc.get_next_annotation_id()
        if ed is ...:
            ed = ''
        if edGrp is ...:
            edGrp = EditorType(0)
        if flags is ...:
            flags = 0
        super().__init__(doc)
        self.__id: int = id
        self.__flags: int = flags
        self.__ed: str = ed
        self.__ed_grp: EditorType = edGrp
        self.__displaced_by: DisplacedByType = DisplacedByType.Unspecified

    def accept(self, visitor: DocumentVisitor) -> bool:
        return Node.visitor_action_to_bool(visitor.visit_editable_range_start(self))

    @property
    def displaced_by(self) -> DisplacedByType:
        return self.__displaced_by

    @displaced_by.setter
    def displaced_by(self, value: DisplacedByType) -> None:
        self.__displaced_by = value

    @property
    def displaced_by_custom_xml(self) -> DisplacedByType:
        return self.__displaced_by

    @displaced_by_custom_xml.setter
    def displaced_by_custom_xml(self, value: DisplacedByType) -> None:
        self.__displaced_by = value

    @property
    def editable_range(self) -> 'EditableRange':
        from aspose.words_foss.model.editableranges.editablerange import EditableRange

        return EditableRange(self)

    @property
    def editor_group(self) -> EditorType:
        return self.__ed_grp

    @editor_group.setter
    def editor_group(self, value: EditorType) -> None:
        self.__ed_grp = value

    @property
    def first_column(self) -> int:
        return self.__flags & 0x007F

    @first_column.setter
    def first_column(self, value: int) -> None:
        new_value = self.__flags
        new_value &= ~0x007F
        new_value |= (value & 0x007F)
        # Sets the flag indicating this is a table column editable range.
        new_value |= 0x8000
        self.__flags = new_value

    @property
    def flags(self) -> int:
        return self.__flags

    @property
    def id(self) -> int:
        return self.__id

    @id.setter
    def id(self, value: int) -> None:
        self.__id = value

    @property
    def id_internal(self) -> int:
        return self.id

    @id_internal.setter
    def id_internal(self, value: int) -> None:
        self.__id = value

    @property
    def is_column(self) -> bool:
        return (self.__flags & 0x8000) == 0x8000

    @property
    def last_column(self) -> int:
        # The flags contains the zero-based index of the first column beyond the end of the table column range
        # associated with the editable range.
        return ((self.__flags & 0x7F00) >> 8) - 1

    @last_column.setter
    def last_column(self, value: int) -> None:
        new_value = self.__flags
        new_value &= ~0x7F00
        # Put value + 1, i.e. index of a column beyond the last column of the column range associated with
        # the editable range.
        new_value |= (((value + 1) & 0x007F) << 8)
        # Sets the flag indicating this is a table column editable range.
        new_value |= 0x8000
        self.__flags = new_value

    @property
    def node_type(self) -> NodeType:
        return NodeType.EditableRangeStart

    @property
    def parent_id_internal(self) -> int:
        return Comment.NoParent

    @parent_id_internal.setter
    def parent_id_internal(self, value: int) -> None:
        pass

    @property
    def single_user(self) -> str:
        return self.__ed

    @single_user.setter
    def single_user(self, value: str) -> None:
        self.__ed = value


from inspect import getattr_static as _static

EditableRangeStart.__init__ = _api.keywords(_static(EditableRangeStart, '__init__'), False, [['doc'], ['doc', 'id'], ['doc', 'id', 'ed', 'edGrp'], ['doc', 'id', 'ed', 'edGrp', 'flags']])

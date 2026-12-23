from __future__ import annotations
from typing import overload

from aspose.words_foss.model.text.specialchar import SpecialChar
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.runpr import RunPr
else:
    Node = _lazy_import(globals(), 'Node', 'aspose.words_foss.model.nodes.node', 'Node')


class FieldChar(SpecialChar):
    def __init__(self, doc: DocumentBase, fieldChar: str, runPr: RunPr, type: FieldType) -> None:
        self.__is_dirty = False
        self.__is_locked = False
        self.__is_private = False
        SpecialChar.__init__(self, doc, fieldChar, runPr)
        self.__field_type = type

    @property
    def field_type(self) -> FieldType:
        return self.__field_type

    @field_type.setter
    def field_type(self, value: FieldType) -> None:
        self.__field_type = value

    def get_field(self) -> 'Field':
        from aspose.words_foss.model.fields.nodes.fieldbundle import FieldBundle
        return FieldBundle.get_field_bundle(self).get_field()

    @property
    def is_dirty(self) -> bool:
        return self.__is_dirty

    @is_dirty.setter
    def is_dirty(self, value: bool) -> None:
        self.__is_dirty = value

    @property
    def is_locked(self) -> bool:
        return self.__is_locked

    @is_locked.setter
    def is_locked(self, value: bool) -> None:
        self.__is_locked = value

    @property
    def is_private(self) -> bool:
        return self.__is_private

    @is_private.setter
    def is_private(self, value: bool) -> None:
        self.__is_private = value

    @overload
    def to_string(self) -> str: ...
    @overload
    def to_string(self, saveFormat: 'SaveFormat', /) -> str: ...
    @overload
    def to_string(self, saveOptions: 'SaveOptions', /) -> str: ...
    def to_string(self, saveFormat: 'SaveFormat | SaveOptions' = ..., /) -> str:
        if saveFormat is not ...:
            return Node.to_string(self, saveFormat)
        return '{} {}{}{}'.format(
            Node.to_string(self),
            self.field_type.name,
            ' [locked]' if self.is_locked else '',
            ' [dirty]' if self.is_dirty else '',
        )

    def __str__(self) -> str:
        return self.to_string()


from inspect import getattr_static as _static

FieldChar.__init__ = _api.keywords(_static(FieldChar, '__init__'), False, [['doc', 'fieldChar', 'runPr', 'type']])
FieldChar.to_string = _api.keywords(_static(FieldChar, 'to_string'), False, [[], ['saveFormat'], ['saveOptions']])

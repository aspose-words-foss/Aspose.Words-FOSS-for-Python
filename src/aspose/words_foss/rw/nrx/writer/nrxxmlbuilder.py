from __future__ import annotations
from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder_partial_part_1 import NrxXmlBuilder_partial_part_1
import typing
from typing import TYPE_CHECKING, overload

from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
    from dotnet.exceptions import NotImplementedException
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.revisions.fieldnumberrevision import FieldNumberRevision
    from aspose.words_foss.model.revisions.formatrevision import FormatRevision
    from aspose.words_foss.model.revisions.moverevision.moverevision import MoveRevision
else:
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')

if TYPE_CHECKING:
    from aspose.words_foss.model.revisions.paragraphnumberrevision import ParagraphNumberRevision


class NrxXmlBuilder(NrxXmlBuilder_partial_part_1, AnyXmlBuilder):
    def __init__(self, stream: typing.IO[bytes], encoding: Encoding, isPrettyFormat: bool, useOnOff: bool) -> None:
        super().__init__(stream, encoding, isPrettyFormat)
        self.__use_on_off: bool = useOnOff
        self.__math_nested_level: int = 0

    def end_math(self) -> None:
        self.__math_nested_level -= 1

    @property
    def is_in_math(self) -> bool:
        return self.__math_nested_level > 0

    @property
    def is_styles_builder(self) -> bool:
        return False

    def start_math(self) -> None:
        self.__math_nested_level += 1

    def write_cell_revision(self, revision: EditRevision, id: int) -> None:
        raise NotImplementedException("Concrete classes should implement.")

    @overload
    def write_revision(self, revision: "ParagraphNumberRevision", id: int, /) -> None: ...
    @overload
    def write_revision(self, revision: FieldNumberRevision, id: int, /) -> None: ...
    @overload
    def write_revision(self, revision: EditRevision, id: int, /) -> None: ...
    @overload
    def write_revision(self, revision: MoveRevision, id: int, /) -> None: ...
    def write_revision(self, revision: "ParagraphNumberRevision | FieldNumberRevision | EditRevision | MoveRevision", id: int, /) -> None:
        raise NotImplementedException("Concrete classes should implement.")

    def write_revision_end(self) -> None:
        raise NotImplementedException("Concrete classes should implement.")

    @overload
    def write_revision_start(self, revision: FormatRevision, elementName: str, id: int, /) -> None: ...
    @overload
    def write_revision_start(self, revision: EditRevision, id: int, /) -> None: ...
    @overload
    def write_revision_start(self, revision: MoveRevision, id: int, /) -> None: ...
    def write_revision_start(self, revision: FormatRevision | EditRevision | MoveRevision, elementName: str | int, id: int = ..., /) -> None:
        raise NotImplementedException("Concrete classes should implement.")

    @overload
    def write_sdt_revision_end(self, revision: EditRevision, id: int, /) -> None: ...
    @overload
    def write_sdt_revision_end(self, revision: MoveRevision, id: int, /) -> None: ...
    def write_sdt_revision_end(self, revision: EditRevision | MoveRevision, id: int, /) -> None:
        raise NotImplementedException("Concrete classes should implement.")

    @overload
    def write_sdt_revision_start(self, revision: EditRevision, id: int, /) -> None: ...
    @overload
    def write_sdt_revision_start(self, revision: MoveRevision, id: int, /) -> None: ...
    def write_sdt_revision_start(self, revision: EditRevision | MoveRevision, id: int, /) -> None:
        raise NotImplementedException("Concrete classes should implement.")
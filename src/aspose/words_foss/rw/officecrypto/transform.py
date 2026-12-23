from __future__ import annotations

import typing
from abc import ABC, abstractmethod
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import InvalidOperationException
else:
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class Transform(ABC):
    @abstractmethod
    def apply(self, xml: typing.IO[bytes]) -> MemoryStream:
        raise NotImplementedError

    @overload
    @staticmethod
    def create(alg: str, /) -> Transform: ...

    @overload
    @staticmethod
    def create(reader: AnyXmlReader, /) -> Transform: ...

    @staticmethod
    def create(alg: str | AnyXmlReader, /) -> Transform:
        if isinstance(alg, AnyXmlReader):
            reader = alg
            transform = Transform.create(reader.read_attribute("Algorithm", None))
            transform.read(reader)
            return transform
        from aspose.words_foss.rw.officecrypto.c14transform import C14Transform
        from aspose.words_foss.rw.officecrypto.relationshiptransform import RelationshipTransform

        if alg == C14Transform.Algorithm:
            return C14Transform()
        if alg == RelationshipTransform.Algorithm:
            return RelationshipTransform()
        raise InvalidOperationException(
            "Unknown transform algorithm '" + ("" if alg is None else alg) + "'"
        )

    @abstractmethod
    def read(self, reader: AnyXmlReader) -> None:
        raise NotImplementedError

    @abstractmethod
    def write(self, writer: AnyXmlBuilder) -> None:
        raise NotImplementedError
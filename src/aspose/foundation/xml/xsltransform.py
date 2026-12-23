from __future__ import annotations
import typing
from typing import Any

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.xml import xmlutilpal
    from dotnet.encoding import MemoryStream
else:
    xmlutilpal = _lazy_import(globals(), 'xmlutilpal', 'aspose.foundation.xml', 'xmlutilpal')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')


class XslTransform:
    def __init__(self) -> None:
        # System.Xml.Xsl.XslCompiledTransform is Any in this port: the port ships
        # no XSLT engine, so the field holds None and construction does not fail.
        self.__native_xsl_transform: Any = None

    def load(self, stylesheet: typing.IO[bytes]) -> None:
        native_stylesheet = xmlutilpal.load_xml(stylesheet, True)
        if self.__native_xsl_transform is None:
            raise NotImplementedError(
                "XslCompiledTransform.Load is not available in this port")
        self.__native_xsl_transform.load(native_stylesheet)

    def transform(self, input: typing.IO[bytes]) -> typing.IO[bytes]:
        result: typing.IO[bytes] = MemoryStream()
        self.transform_to(input, result)
        return result

    def transform_to(self, input: typing.IO[bytes], result: typing.IO[bytes]) -> None:
        native_input = xmlutilpal.load_xml(input, True)
        if self.__native_xsl_transform is None:
            raise NotImplementedError(
                "XslCompiledTransform.Transform is not available in this port")
        self.__native_xsl_transform.transform(native_input, None, result)
        result.seek(0)
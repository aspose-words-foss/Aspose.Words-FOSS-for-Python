from __future__ import annotations

import copy
import datetime
import threading
import typing

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.common import compresseddata
    from aspose.foundation.io import streamutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.opcpackaging.opcrelationship import OpcRelationship
    from aspose.foundation.opcpackaging.opcrelationshipcollection import OpcRelationshipCollection
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    compresseddata = _lazy_import(globals(), 'compresseddata', 'aspose.foundation.common', 'compresseddata')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    OpcRelationshipCollection = _lazy_import(globals(), 'OpcRelationshipCollection', 'aspose.foundation.opcpackaging.opcrelationshipcollection', 'OpcRelationshipCollection')


class OpcPackagePart:
    def __init__(self, partName: str, contentType: str) -> None:
        argumentutil.check_has_chars(partName, "partName")

        self.__locker: threading.RLock = threading.RLock()
        self.__name: str = partName
        self.__content_type: str = contentType
        self.__stream: typing.IO[bytes] = MemoryStream()
        self.__rels: OpcRelationshipCollection = OpcRelationshipCollection(partName)
        self.__zip_entry_last_modified: datetime.datetime = datetime.datetime.min

    def clone(self) -> OpcPackagePart:
        lhs: OpcPackagePart = copy.copy(self)

        lhs.__rels = self.__rels.clone()

        # The same stream is used upon cloning in multiple threads, which gives an
        # incorrect theme part when written; the lock keeps the copy consistent.
        with self.__locker:
            lhs.stream = MemoryStream()
            self.stream.seek(0)
            streamutil.copy_stream(self.stream, lhs.stream)

            lhs.__locker = threading.RLock()

            return lhs

    @property
    def content_type(self) -> str:
        return self.__content_type

    @content_type.setter
    def content_type(self, value: str) -> None:
        self.__content_type = value

    @property
    def extension(self) -> str:
        # Path.GetExtension(name).TrimStart('.'): the text after the last dot of the
        # last segment of the name, where '/' is the only separator.
        name = self.__name
        base = name[name.rfind("/") + 1 :]
        dot = base.rfind(".")
        return base[dot + 1 :] if dot >= 0 else ""

    def get_as_memory_stream(self) -> MemoryStream:
        self.__stream.seek(0)

        stream = compresseddata.get_stream(self.__stream)

        return streamutil.copy_stream_if_not_memory(stream)

    def get_related_part_name(self, rel: OpcRelationship) -> str:
        if rel.is_external:
            raise InvalidOperationException("An internal target is expected here.")

        from aspose.foundation.opcpackaging.opcpackagebase import OpcPackageBase

        return OpcPackageBase.make_absolute(self.__name, rel.target)

    def get_relationship_target(self, relId: str) -> str:
        if not stringutil.has_chars(relId):
            return ""

        rel = self.__rels.get_by_id(relId)
        if rel is None:
            return ""

        if rel.is_external:
            target = rel.target
            # RK File paths are stored with the protocol prefix in DOCX, but without it
            # in the model and other formats, therefore it is best to remove it.
            if uriutil.has_file_scheme(target):
                target = uriutil.remove_file_scheme_prefix(target)
                target = uriutil.unescape_href(target)
            return target
        else:
            # An internal relationship.
            if uriutil.is_sub_address_only(rel.target):
                # This is used when the target is a bookmark: return the name as is.
                return rel.target
            else:
                # The target is another part: return its absolute name.
                return self.get_related_part_name(rel)

    @property
    def name(self) -> str:
        return self.__name

    @property
    def rels(self) -> OpcRelationshipCollection:
        return self.__rels

    @property
    def stream(self) -> typing.IO[bytes]:
        return self.__stream

    @stream.setter
    def stream(self, value: typing.IO[bytes]) -> None:
        self.__stream = value

    @property
    def zip_entry_last_modified(self) -> datetime.datetime:
        return self.__zip_entry_last_modified

    @zip_entry_last_modified.setter
    def zip_entry_last_modified(self, value: datetime.datetime) -> None:
        self.__zip_entry_last_modified = value
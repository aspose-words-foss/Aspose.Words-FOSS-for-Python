from __future__ import annotations

import copy
from typing import Iterator, overload

from aspose.foundation.collections.dictionaryextension import get_value_or_null
from aspose.foundation import _fast_paths
from operator import attrgetter
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.opcpackaging.opcrelationship import OpcRelationship
    from aspose.foundation.collections.generic.sortedstringlistgeneric import SortedStringListGeneric
    from aspose.foundation.collections.generic.stringlistgeneric import StringListGeneric
    from aspose.foundation.base.uriutil import add_file_scheme_prefix
    from aspose.foundation.base.uriutil import escape_href_anyway
    from aspose.foundation.base.uriutil import has_file_scheme
    from aspose.foundation.base.uriutil import is_file_path
    from aspose.foundation.base.uriutil import unescape_href
else:
    OpcRelationship = _lazy_import(globals(), 'OpcRelationship', 'aspose.foundation.opcpackaging.opcrelationship', 'OpcRelationship')
    SortedStringListGeneric = _lazy_import(globals(), 'SortedStringListGeneric', 'aspose.foundation.collections.generic.sortedstringlistgeneric', 'SortedStringListGeneric')
    StringListGeneric = _lazy_import(globals(), 'StringListGeneric', 'aspose.foundation.collections.generic.stringlistgeneric', 'StringListGeneric')
    add_file_scheme_prefix = _lazy_import(globals(), 'add_file_scheme_prefix', 'aspose.foundation.base.uriutil', 'add_file_scheme_prefix')
    escape_href_anyway = _lazy_import(globals(), 'escape_href_anyway', 'aspose.foundation.base.uriutil', 'escape_href_anyway')
    has_file_scheme = _lazy_import(globals(), 'has_file_scheme', 'aspose.foundation.base.uriutil', 'has_file_scheme')
    is_file_path = _lazy_import(globals(), 'is_file_path', 'aspose.foundation.base.uriutil', 'is_file_path')
    unescape_href = _lazy_import(globals(), 'unescape_href', 'aspose.foundation.base.uriutil', 'unescape_href')


class OpcRelationshipCollection:
    def __init__(self, partName: str) -> None:
        self.__part_name: str = partName
        self.create_tables()

    @overload
    def add(self, relType: str, absoluteTarget: str, isExternal: bool, /) -> str: ...
    @overload
    def add(self, relId: str, relType: str, absoluteTarget: str, isExternal: bool, /) -> None: ...
    @overload
    def add(self, rel: OpcRelationship, /) -> None: ...
    def add(self, relType: str | OpcRelationship, absoluteTarget: str = ..., isExternal: bool | str = ..., isExternal_4: bool = ..., /) -> str | None:
        if absoluteTarget is ...:
            # Add(OpcRelationship rel)
            rel = relType
            self.__id_to_rel_table[rel.id] = rel
            self.__target_to_rel_table.add(self.get_typed_target(rel.target, rel.type_), rel)
            return None
        if isExternal_4 is not ...:
            # Add(relId, relType, absoluteTarget, isExternal); the positional slots
            # hold relId, relType, absoluteTarget and isExternal in that order.
            rel_id = relType
            rel_type = absoluteTarget
            target = isExternal
            is_external = isExternal_4
            # WORDSNET-15049 Replace back slash in the target path with slash ("/") for internal package parts.
            if not is_external:
                target = target.replace("\\", "/")
            rel = OpcRelationship(rel_id, rel_type, target, is_external)
            self.add(rel)
            return None
        # Add(relType, absoluteTarget, isExternal), which returns the relationship id
        target = absoluteTarget
        if isExternal:
            # RK It looks like MS Word writes full URL with protocol for file paths.
            if is_file_path(target):
                target = escape_href_anyway(add_file_scheme_prefix(target))
            elif has_file_scheme(target):
                target = escape_href_anyway(unescape_href(target))
        else:
            from aspose.foundation.opcpackaging.opcpackagebase import OpcPackageBase
            target = OpcPackageBase.make_relative(self.__part_name, target)
        rel = self.__target_to_rel_table[self.get_typed_target(target, relType)]
        # WORDSNET-27535 Write separate relationship for external file links.
        # WORDSNET-27670 Write all external links as separate relationships.
        if rel is not None and not isExternal:
            # RK We are returning the existing relationship id and it is a good thing for OOXML files.
            return rel.id
        count = self.__target_to_rel_table.count + 1
        rel_id = f"rId{count}"
        self.add(rel_id, relType, target, isExternal)
        return rel_id

    def clone(self) -> OpcRelationshipCollection:
        lhs = copy.copy(self)
        lhs.create_tables()
        for rel in self.__id_to_rel_table.values:
            lhs.add(rel.clone())
        return lhs

    @property
    def count(self) -> int:
        return self.__id_to_rel_table.count

    def create_tables(self) -> None:
        self.__id_to_rel_table: SortedStringListGeneric[OpcRelationship] = SortedStringListGeneric(True)
        self.__target_to_rel_table: StringListGeneric[OpcRelationship] = StringListGeneric()

    def get_by_id(self, id: str) -> OpcRelationship:
        return get_value_or_null(self.__id_to_rel_table, id)

    def get_enumerator(self) -> Iterator[OpcRelationship]:
        return iter(self.__id_to_rel_table.values)

    def __iter__(self) -> Iterator[OpcRelationship]:
        return iter(self.get_enumerator())

    def get_first_by_type(self, type: str) -> OpcRelationship:
        table = self.__id_to_rel_table
        if not _fast_paths.ENABLED or type.__class__ is not str:
            return self._get_first_by_type_port(type)
        cache = vars(self).get("_first_by_type")
        if cache is None or cache[0] is not table or cache[1] != table._version:
            values = table._values
            types = list(map(attrgetter("type_"), values))
            # why: dict lookup equals the scan's == only for str types; otherwise the port scans.
            index = (dict(zip(reversed(types), reversed(values)))
                     if set(map(attrgetter("__class__"), types)) <= {str} else None)
            cache = self._first_by_type = (table, table._version, index)
        if cache[2] is None:
            return self._get_first_by_type_port(type)
        return cache[2].get(type)

    def _get_first_by_type_port(self, type: str) -> OpcRelationship:
        for pair in self.__id_to_rel_table:
            if pair.value.type_ == type:
                return pair.value
        return None

    @staticmethod
    def get_typed_target(target: str, type: str) -> str:
        return ("" if target is None else str(target)) + ("" if type is None else str(type))

    @property
    def part_name(self) -> str:
        return self.__part_name

    def remove(self, relId: str) -> None:
        rel = self.get_by_id(relId)
        self.__id_to_rel_table.remove(rel.id)
        self.__target_to_rel_table.remove(rel.target)
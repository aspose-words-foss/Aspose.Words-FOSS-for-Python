from __future__ import annotations

import os
import typing
from typing import overload

from aspose.foundation.base.stringutil import has_chars
from aspose.foundation import _fast_paths
from aspose.foundation import _fast_package
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.collections import IComparer
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.foundation.opcpackaging.opcpackagepartcollection import OpcPackagePartCollection
    from aspose.foundation.opcpackaging.opcrelationshipcollection import OpcRelationshipCollection
    from aspose.foundation.base.stringutil import equals_ignore_case
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    OpcPackagePart = _lazy_import(globals(), 'OpcPackagePart', 'aspose.foundation.opcpackaging.opcpackagepart', 'OpcPackagePart')
    OpcPackagePartCollection = _lazy_import(globals(), 'OpcPackagePartCollection', 'aspose.foundation.opcpackaging.opcpackagepartcollection', 'OpcPackagePartCollection')
    OpcRelationshipCollection = _lazy_import(globals(), 'OpcRelationshipCollection', 'aspose.foundation.opcpackaging.opcrelationshipcollection', 'OpcRelationshipCollection')
    equals_ignore_case = _lazy_import(globals(), 'equals_ignore_case', 'aspose.foundation.base.stringutil', 'equals_ignore_case')


class OpcPackageBase:
    __rel_ext: str = "rels"
    __root_part_name: str = "/"
    __step_up_segment: str = "../"
    __rel_ext_f: str = ".rels"
    __rel_path_l: str = "/_rels"
    __rel_path_r: str = "_rels/"

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, comparer: IComparer[str], /) -> None: ...
    def __init__(self, comparer: IComparer[str] = ..., /) -> None:
        self.__rels: OpcRelationshipCollection = OpcRelationshipCollection(
            OpcPackageBase.__root_part_name)
        if comparer is ...:
            self.__parts: OpcPackagePartCollection = OpcPackagePartCollection()
        else:
            self.__parts = OpcPackagePartCollection(comparer)

    @overload
    def create_child_part(self, parentPart: OpcPackagePart, childPartName: str, contentType: str, relType: str, /) -> OpcPackagePart: ...
    @overload
    def create_child_part(self, parentPart: OpcPackagePart, childPartName: str, contentType: str, relType: str, /) -> tuple[OpcPackagePart, str]: ...
    def create_child_part(self, parentPart: OpcPackagePart, childPartName: str, contentType: str, relType: str, relId: str = ..., /) -> OpcPackagePart:
        if parentPart is not None:
            childPartName = OpcPackageBase.make_absolute(parentPart.name, childPartName)

        child_part = OpcPackagePart(childPartName, contentType)
        self.__parts.add(child_part)

        rels = parentPart.rels if parentPart is not None else self.__rels
        rel_id = rels.add(relType, child_part.name, False)

        if relId is ...:
            return child_part
        return child_part, rel_id

    def exists(self, relType: str) -> bool:
        return self.__rels.get_first_by_type(relType) is not None

    def fetch_part_by_name(self, name: str) -> OpcPackagePart:
        result = self.get_part_by_name(name)
        if result is None:
            raise InvalidOperationException(f"Cannot find part '{name}'.")
        return result

    def fetch_part_by_relationship_type(self, parentPart: OpcPackagePart, relType: str) -> OpcPackagePart:
        result = self.get_part_by_relationship_type(parentPart, relType)
        if result is None:
            raise InvalidOperationException(f"Cannot find target of relationship '{relType}'")
        return result

    def get_part_by_name(self, name: str) -> OpcPackagePart:
        return self.__parts[name]

    def get_part_by_relationship_type(self, parentPart: OpcPackagePart, relType: str) -> OpcPackagePart:
        if parentPart is None:
            rels = self.__rels
            root_name = OpcPackageBase.__root_part_name
        else:
            rels = parentPart.rels
            root_name = parentPart.name

        rel = rels.get_first_by_type(relType)
        if rel is not None:
            return self.get_part_by_name(OpcPackageBase.make_absolute(root_name, rel.target))
        return None

    def load_relationships(self) -> None:
        # WORDSNET-13471 Resilience fix to avoid exception upon loading when original part in package
        # is missing while relationship part exists.
        for part in self.__parts:
            o_part_name = os.path.basename(part.name)

            # Relationship parts will have names like "/word/_rels/document.xml.rels" or "/_rels/.rels"
            if part.extension == OpcPackageBase.__rel_ext:
                # Remove "/_rels" and ".rels" and we end up with the name of the source part.
                source_part_name = part.name.replace(OpcPackageBase.__rel_path_l, "").replace(
                    OpcPackageBase.__rel_ext_f, "")

                if source_part_name == OpcPackageBase.__root_part_name:
                    OpcPackageBase.read_relationships(part, self.__rels)
            # Some created parts have only folder path in the name and do not contain data.
            # As example check test "TestDmlTextBox.TestDmlListsBulletFont".
            elif has_chars(o_part_name):
                # Append "/_rels" and ".rels" and we end up with the name of the relationship part.
                r_part_name = part.name.replace(
                    o_part_name,
                    OpcPackageBase.__rel_path_r + o_part_name + OpcPackageBase.__rel_ext_f)

                if self.__parts.contains(r_part_name):
                    r_part = self.fetch_part_by_name(r_part_name)
                    OpcPackageBase.read_relationships(r_part, part.rels)

    @staticmethod
    def make_absolute(parentPartName: str, targetName: str) -> str:
        if targetName.startswith("/"):
            return targetName

        # WORDSNET-8253 In some cases rels Target can be equals "NULL" or "null"
        # MS Word does not throws when encounters such target as image uri, so we should not throw as well
        # such resource is not reachable anyway, so return an empty string
        if equals_ignore_case(targetName, "NULL"):
            return ""

        result = OpcPackageBase.remove_last_segment(parentPartName)

        pos = 0
        while True:
            new_pos = targetName.find(OpcPackageBase.__step_up_segment, pos)
            if new_pos >= pos:
                # This code is for an unlikely case when the target name contains /../ in the middle,
                # for example "aaa/../bbb". It will copy "aaa/" to the output.
                if new_pos > pos:
                    result += targetName[pos:new_pos]

                # Execute the step up.
                result = OpcPackageBase.remove_last_segment(result)
                pos = new_pos + len(OpcPackageBase.__step_up_segment)
            else:
                # Flush the remainder of the target name to the result.
                result += targetName[pos:]
                return result

    @staticmethod
    def make_relative(parentPartName: str, targetName: str) -> str:
        if not targetName.startswith("/"):
            return targetName

        # Find the position where the difference starts.
        last_slash_idx = 0
        max_idx = min(len(parentPartName), len(targetName))
        for i in range(max_idx):
            if parentPartName[i] == "/":
                last_slash_idx = i
            if parentPartName[i] != targetName[i]:
                break

        # Add enough ../ to cover for the remaning segments in the parent part name.
        diff_start_idx = last_slash_idx + 1
        result = StringBuilder()
        for i in range(diff_start_idx, len(parentPartName)):
            if parentPartName[i] == "/":
                result.append(OpcPackageBase.__step_up_segment)

        # Add the remainder of the target name.
        result.append(targetName, diff_start_idx, len(targetName) - diff_start_idx)

        return result.to_string()

    @property
    def parts(self) -> OpcPackagePartCollection:
        return self.__parts

    @staticmethod
    def read_relationships(part: OpcPackagePart, rels: OpcRelationshipCollection) -> None:
        if _fast_paths.ENABLED:
            if _fast_package.read_relationships(part, rels) is not _fast_paths.DECLINED:
                return
        OpcPackageBase._read_relationships_port(part, rels)

    @staticmethod
    def _read_relationships_port(part: OpcPackagePart, rels: OpcRelationshipCollection) -> None:
        part_reader = AnyXmlReader(part.stream)
        while part_reader.read_child("Relationships"):
            if part_reader.local_name == "Relationship":
                # Example:
                #   <Relationship Id="rId1" Type="http://.../attachedTemplate" Target="file:///C:\...\template1.dot" TargetMode="External"/>
                id_ = None
                type_ = None
                target = None
                is_external = False

                while part_reader.move_to_next_attribute():
                    attr = part_reader.local_name
                    if attr == "Id":
                        id_ = part_reader.value
                    elif attr == "Type":
                        type_ = part_reader.value
                    elif attr == "Target":
                        target = part_reader.value
                    elif attr == "TargetMode":
                        is_external = (part_reader.value == "External")
                    else:
                        # Ignore.
                        pass

                # WORDSNET-9113 Ignore relationships with an empty target.
                if has_chars(target):
                    rels.add(id_, type_, target, is_external)
            else:
                part_reader.ignore_element()

    @property
    def rels(self) -> OpcRelationshipCollection:
        return self.__rels

    @staticmethod
    def remove_last_segment(s: str) -> str:
        if not has_chars(s):
            return s

        if s == OpcPackageBase.__root_part_name:
            return s

        start_idx = len(s) - 1
        for i in range(start_idx, -1, -1):
            if s[i] == "/" and i < start_idx:
                return s[:i + 1]

        return ""

    def save(self, stream: typing.IO[bytes]) -> None:
        # No default implementation.
        pass
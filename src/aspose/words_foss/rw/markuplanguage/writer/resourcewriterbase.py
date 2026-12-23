from __future__ import annotations

import os
import re
import uuid

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.markuplanguage.writer.subsidiarycontentpartcollector import SubsidiaryContentPartCollector
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


def _has_chars(value: str | None) -> bool:
    # StringUtil.HasChars: false for null, for an empty or for a blank string.
    return value is not None and stringutil.has_chars(value)


def _path_combine(path1: str | None, path2: str | None) -> str | None:
    # Path.Combine: an empty part gives the other part; a rooted second part wins.
    if path1 == "":
        return path2
    if path2 == "":
        return path1
    return os.path.join(path1, path2)


def _get_directory_name(path: str) -> str | None:
    # Path.GetDirectoryName: the parent directory, or null for a root.
    parent = os.path.dirname(path)
    return None if parent == path else parent


def _get_file_name_without_extension(path: str) -> str:
    # Path.GetFileNameWithoutExtension: the last name cut at its last dot;
    # a leading dot does not start an extension.
    name = os.path.basename(path)
    dot = name.rfind(".")
    return name if dot < 0 else name[:dot]


class ResourceWriterBase:
    __match_dot_slashes: re.Pattern[str] = re.compile(r"^\.($|[/\\])")

    def __init__(self, fileName: str, subsidiaryContentPartCollector: SubsidiaryContentPartCollector, exportResourceFolder: str, exportResourceFolderAlias: str, messageWhenNoOutputFolder: str, doNotUseResourceFolderForResourceUri: bool, isMakeResourceFolderAbsolute: bool) -> None:
        self.__subsidiary_content_part_collector: SubsidiaryContentPartCollector = subsidiaryContentPartCollector
        self.__message_when_no_output_folder: str = messageWhenNoOutputFolder

        if self.__subsidiary_content_part_collector is not None:
            # In this mode we just collect subsidiary parts not writing them anywhere. File paths are empty.
            resource_folder = ""
            resource_folder_alias = ""
            resource_base_name = ""
        else:
            # Whether to write document to stream (fileNameSpecified==false) or to file
            file_name_specified = _has_chars(fileName)
            export_folder_specified = _has_chars(exportResourceFolder)
            export_alias_specified = _has_chars(exportResourceFolderAlias)

            # If exportResourceFolder is specified then always use it, it has priority over current document file name.
            # Next, when file name is available, resources will be saved in the same folder as the document.
            if export_folder_specified:
                resource_folder = exportResourceFolder
                if not os.path.isabs(resource_folder) and isMakeResourceFolderAbsolute:
                    save_file_directory_name = (
                        _get_directory_name(os.path.abspath(fileName))
                        if file_name_specified
                        else ""
                    )
                    if _has_chars(save_file_directory_name):
                        resource_folder = _path_combine(save_file_directory_name, resource_folder)
            elif file_name_specified:
                resource_folder = _get_directory_name(os.path.abspath(fileName))
            else:
                resource_folder = ""

            # If alias is specified then use it. Alias can consist of one dot ('.') or start with dot+slash. Remove this.
            # Next, when exportResourceFolder is specified explicitly write the same.
            if not doNotUseResourceFolderForResourceUri and export_alias_specified:
                resource_folder_alias = ResourceWriterBase.__match_dot_slashes.sub("", exportResourceFolderAlias)
            elif not doNotUseResourceFolderForResourceUri and export_folder_specified:
                resource_folder_alias = exportResourceFolder
            else:
                resource_folder_alias = ""

            # The resources will be named after the document file name if available.
            # Otherwise they are named after a new GUID.
            resource_base_name = (
                _get_file_name_without_extension(fileName)
                if file_name_specified
                else "Aspose.Words." + str(uuid.uuid4())
            )

        self.__resource_folder: str = resource_folder
        self.__resource_folder_alias: str = resource_folder_alias
        self.__resource_base_name: str = resource_base_name

    def create_folder_if_needed(self) -> None:
        if not _has_chars(self.__resource_folder):
            raise InvalidOperationException(self.__message_when_no_output_folder)

        # WORDSNET-14590 Create folder if it doesn't exist.
        if not os.path.isdir(self.__resource_folder):
            os.makedirs(self.__resource_folder, exist_ok=True)

    def get_full_file_name(self, fileName: str) -> str:
        return _path_combine(self.__resource_folder, fileName)

    def map_resource_file_name(self, fileName: str) -> str:
        if uriutil.is_href_with_scheme(fileName):
            return fileName

        # Do not prepend file://: it would turn images in email into attachments.
        return uriutil.combine_href(self.__resource_folder_alias, os.path.basename(fileName))

    @property
    def resource_base_name(self) -> str:
        return self.__resource_base_name

    @property
    def subsidiary_content_part_collector(self) -> SubsidiaryContentPartCollector:
        return self.__subsidiary_content_part_collector
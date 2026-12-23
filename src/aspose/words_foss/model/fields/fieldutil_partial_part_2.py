from __future__ import annotations
import os
import typing
from typing import overload

from aspose.words_foss.model.fields.fieldtype import FieldType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import uriutil
    from aspose.foundation.common import systempal
    from dotnet.encoding import File
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from dotnet.xml import Uri
    from aspose.words_foss.model.loading.iresourceloadingcallback import IResourceLoadingCallback
    from aspose.words_foss.model.loading.resourceloadingaction import ResourceLoadingAction
    from aspose.words_foss.model.loading.resourceloadingargs import ResourceLoadingArgs
    from aspose.words_foss.model.loading.resourcetype import ResourceType
else:
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    systempal = _lazy_import(globals(), 'systempal', 'aspose.foundation.common', 'systempal')
    File = _lazy_import(globals(), 'File', 'dotnet.encoding', 'File')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    ResourceLoadingAction = _lazy_import(globals(), 'ResourceLoadingAction', 'aspose.words_foss.model.loading.resourceloadingaction', 'ResourceLoadingAction')
    ResourceLoadingArgs = _lazy_import(globals(), 'ResourceLoadingArgs', 'aspose.words_foss.model.loading.resourceloadingargs', 'ResourceLoadingArgs')
    ResourceType = _lazy_import(globals(), 'ResourceType', 'aspose.words_foss.model.loading.resourcetype', 'ResourceType')


def can_have_private_data(fieldType: FieldType) -> bool:
    return fieldType == FieldType.FieldAddin or fieldType == FieldType.FieldPrivate


def disable_result_spell_checking(fieldType: FieldType) -> bool:
    return fieldType == FieldType.FieldMergeField or fieldType == FieldType.FieldFormTextInput


def fetch_field_code(fieldType: FieldType) -> str:
    from aspose.words_foss.model.fields import fieldutil

    field_code = fieldutil.fetch_field_code_safe(fieldType)
    if field_code is not None:
        return field_code
    raise InvalidOperationException(
        f"Field type '{field_type_to_string(fieldType)}' is invalid or not supported."
    )


def field_type_to_string(value: FieldType) -> str:
    for member in FieldType:
        if member == value:
            return member.name
    raise InvalidOperationException(
        "Unknown FieldType: '" + str(int(value)) + "'. Please use TestFieldTypes.GenerateFieldTypeToString()"
        + " to update FieldUtil.FieldTypeToString()"
    )


def get_local_path_safely(uri: Uri) -> str:
    if uri is None:
        return None
    try:
        # WORDSNET-9570 Handle an exception thrown when the source path is invalid.
        return uri.local_path
    except Exception:
        return None


@overload
def get_verbatim_argument_index(fieldCode: str, /) -> int: ...
@overload
def get_verbatim_argument_index(fieldType: FieldType, /) -> int: ...
def get_verbatim_argument_index(fieldCode: str | FieldType, /) -> int:
    if isinstance(fieldCode, str):
        from aspose.words_foss.model.fields import fieldutil

        return get_verbatim_argument_index(fieldutil.get_field_type(fieldCode))
    if fieldCode in (FieldType.FieldGoToButton, FieldType.FieldMacroButton):
        return 1
    if fieldCode == FieldType.FieldEquation:
        return 0
    return -1


@overload
def ignore_switches_in_field_type(fieldType: FieldType, /) -> bool: ...
@overload
def ignore_switches_in_field_type(fieldCode: str, /) -> bool: ...
def ignore_switches_in_field_type(fieldType: FieldType | str, /) -> bool:
    if isinstance(fieldType, str):
        from aspose.words_foss.model.fields import fieldutil

        return ignore_switches_in_field_type(fieldutil.get_field_type(fieldType))
    return fieldType != FieldType.FieldFormula


@overload
def ignore_symbolic_quotes(fieldType: FieldType, switchName: str, /) -> bool: ...
@overload
def ignore_symbolic_quotes(fieldType: FieldType, argumentIndex: int, /) -> bool: ...
def ignore_symbolic_quotes(fieldType: FieldType, switchName: str | int, /) -> bool:
    if isinstance(switchName, str):
        if fieldType != FieldType.FieldTOAEntry:
            return False
        from aspose.words_foss.model.fields.fields.indexandtables import fieldta

        return switchName == fieldta.FieldTA.LongCitationSwitch
    argument_index = switchName
    if fieldType == FieldType.FieldTOCEntry:
        from aspose.words_foss.model.fields.fields.indexandtables import fieldtc

        return argument_index == fieldtc.FieldTC.TextArgumentIndex
    if fieldType == FieldType.FieldIndexEntry:
        from aspose.words_foss.model.fields.fields.indexandtables import fieldxe

        return argument_index == fieldxe.FieldXE.TextArgumentIndex
    return False


def is_image_field_result(type: FieldType) -> bool:
    return type == FieldType.FieldIncludePicture or type == FieldType.FieldImport


def is_uri_http_or_https(uri: Uri) -> bool:
    if uri is None or not uri.is_absolute_uri:
        return False
    scheme = uri.scheme.lower()
    return scheme == "http" or scheme == "https"


@overload
def open_stream(fileName: str, resourceLoadingCallback: IResourceLoadingCallback, /) -> typing.IO[bytes]: ...
@overload
def open_stream(fileName: str, /) -> typing.IO[bytes]: ...
def open_stream(fileName: str, resourceLoadingCallback: IResourceLoadingCallback = ..., /) -> typing.IO[bytes]:
    if resourceLoadingCallback is not None and resourceLoadingCallback is not ...:
        args = ResourceLoadingArgs("", fileName, ResourceType.Document)
        action = resourceLoadingCallback.resource_loading(args)
        if action == ResourceLoadingAction.Skip:
            return None
        if action == ResourceLoadingAction.UserProvided:
            return MemoryStream(args.get_data())
        if action != ResourceLoadingAction.Default:
            raise ArgumentOutOfRangeException()

    # WORDSNET-4608 We try to create Uri safely. If unsuccessful we check file existence in addition
    # because an invalid uri might be a valid file path.
    uri = uriutil.create_uri_safely(fileName)
    is_http_or_https_link = is_uri_http_or_https(uri)

    if is_http_or_https_link:
        return systempal.open_stream_from_href(uri.absolute_uri)

    path = get_local_path_safely(uri)
    if path is None:
        path = fileName

    if not os.path.isfile(path):
        return None

    return File.open_read(path)


def requires_update_fields_in_result(fieldType: FieldType) -> bool:
    return fieldType in (
        FieldType.FieldIncludeText,
        FieldType.FieldInclude,
        FieldType.FieldTOC,
        FieldType.FieldHyperlink,
        FieldType.FieldIncludePicture,
        FieldType.FieldImport,
        FieldType.FieldAutoText,
        FieldType.FieldFormTextInput,
    )
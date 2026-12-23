from __future__ import annotations
import typing
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import uriutil
    from aspose.foundation.common import systempal
    from aspose.foundation.images import imageutil
    from aspose.foundation.io import streamutil
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.model.loading.resourceloadingaction import ResourceLoadingAction
    from aspose.words_foss.model.loading.resourceloadingargs import ResourceLoadingArgs
    from aspose.words_foss.model.loading.resourcetype import ResourceType
else:
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    systempal = _lazy_import(globals(), 'systempal', 'aspose.foundation.common', 'systempal')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ResourceLoadingAction = _lazy_import(globals(), 'ResourceLoadingAction', 'aspose.words_foss.model.loading.resourceloadingaction', 'ResourceLoadingAction')
    ResourceLoadingArgs = _lazy_import(globals(), 'ResourceLoadingArgs', 'aspose.words_foss.model.loading.resourceloadingargs', 'ResourceLoadingArgs')
    ResourceType = _lazy_import(globals(), 'ResourceType', 'aspose.words_foss.model.loading.resourcetype', 'ResourceType')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document


def calc_text_ids(value: int) -> int:
    # C# int arithmetic is unchecked and wraps to 32 bits.
    shifted = ((value + 1) << 16) & 0xFFFFFFFF
    return shifted - 0x100000000 if shifted >= 0x80000000 else shifted


def load_image_bytes(fileName: str, doc: DocumentBase) -> list[int]:
    image_bytes = None

    if (doc is not None) and (doc.resource_loading_callback is not None):
        args = ResourceLoadingArgs("", fileName, ResourceType.Image)
        action = doc.resource_loading_callback.resource_loading(args)
        if action == ResourceLoadingAction.UserProvided:
            image_bytes = args.get_data()
        elif action == ResourceLoadingAction.Default:
            image_bytes = load_image_bytes_core(fileName, doc)
        elif action == ResourceLoadingAction.Skip:
            # If customer would like to skip loading external image, we should show NoImage cross.
            image_bytes = imageutil.get_no_image_bytes()
    else:
        image_bytes = load_image_bytes_core(fileName, doc)

    return image_bytes


def load_image_bytes_core(fileName: str, doc: DocumentBase) -> list[int]:
    from aspose.words_foss.model.document.document import Document

    # WORDSNET-9480 The problem occurred because ImageData.ToByteArray method throws when it cannot read an image bytes.
    # Made code resilient. No-image is returned in case of some problems.
    image_bytes = None
    source_document = doc if isinstance(doc, Document) else None
    try:
        with open_stream_unsafe(fileName, source_document) as stream:
            image_bytes = streamutil.copy_stream_to_byte_array(stream)
    except Exception:
        # Mute exception
        pass
    return image_bytes


def open_stream(fileName: str, doc: DocumentBase) -> typing.IO[bytes]:
    image_bytes = load_image_bytes(fileName, doc)
    if image_bytes is None:
        raise ArgumentNullException("buffer")
    return MemoryStream(image_bytes)


def open_stream_unsafe(href: str, document: "Document") -> typing.IO[bytes]:
    if (document is not None) and not uriutil.is_href_with_scheme(href):
        href = document.map_file_name(uriutil.unescape_href(href))

    return systempal.open_stream_from_href(href)
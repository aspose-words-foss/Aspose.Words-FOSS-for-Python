"""Default image policy of the Markdown reader: only files inside the document's folder, no network.

A Markdown image ``![alt](uri)`` is embedded when ``uri`` is a relative path that stays inside the folder of the
document (``LoadOptions.base_uri`` or the folder of the opened file). Anything else (http/https/file/ftp, an absolute
path, a way out of the folder, a stream without a base folder, a missing or non-image file) stays a link with a
DataLoss warning. A ``LoadOptions.resource_loading_callback`` set by the user replaces this policy entirely.
"""
# not-module-names: has_file_scheme
from __future__ import annotations

import ntpath
import os
from urllib.parse import unquote

from aspose.foundation.base import uriutil
from aspose.foundation.images import imageutil
from aspose.words_foss.model.document.warninginfo import WarningInfo
from aspose.words_foss.model.document.warningsource import WarningSource
from aspose.words_foss.model.document.warningtype import WarningType
from aspose.words_foss.model.drawing.core.imagedatacore import ImageDataCore
from aspose.words_foss.model.loading.iresourceloadingcallback import IResourceLoadingCallback
from aspose.words_foss.model.loading.resourceloadingaction import ResourceLoadingAction

NOT_LOCAL = "only relative paths inside the document folder are loaded"
NOT_READABLE = "the file is missing or is not a readable image"


def base_folder(doc) -> str | None:
    """Local folder of *doc*, or None (a stream without a base, or a remote base)."""
    base = doc.base_uri
    if not base:
        # why: a bare file name has an empty directory name; its folder is the current one
        return os.path.realpath(os.curdir) if doc.original_file_name else None
    if uriutil.has_file_scheme(base):
        from urllib.request import url2pathname
        base = url2pathname(base[len("file:"):])
    elif uriutil.is_href_with_scheme(base):
        return None
    return os.path.realpath(base)


def is_relative_path(path: str) -> bool:
    """True for a plain relative path: no scheme, no root, no drive, no UNC share."""
    return bool(path) and path[0] not in "/\\" and not uriutil.is_href_with_scheme(path) \
        and not ntpath.splitdrive(path)[0]


def is_inside(base: str, path: str) -> bool:
    """Whether *path* is below *base* (both absolute)."""
    return os.path.commonpath([base, path]) == base


def resolve(base: str | None, uri: str) -> str | None:
    """Real path of *uri* inside *base*, or None if it is not allowed; the file itself may be missing."""
    # why: checked after unescaping too, "%2F" and "%5C" are separators once decoded
    path = unquote(uri)  # why: the escaped bytes are UTF-8; unescape_href takes each for a character
    if base is None or not is_relative_path(uri) or not is_relative_path(path):
        return None
    path = os.path.normpath(os.path.join(base, path))
    if not is_inside(base, path):  # why: before realpath, which looks at the files on the way
        return None
    path = os.path.realpath(path)
    return path if is_inside(base, path) else None  # a symlink may lead out


def image_bytes(path: str) -> list[int] | None:
    """Bytes of the image file as the model stores them, or None if it is not an image."""
    if not os.path.isfile(path):  # why: also keeps away from pipes and devices
        return None
    with open(path, "rb") as f:
        data = ImageDataCore.get_image_bytes(list(f.read()))
    imageutil.get_image_size(data)
    return data


class LocalImagesOnly(IResourceLoadingCallback):
    """resource_loading: UserProvided with the file's bytes for an allowed image, else Skip with a warning."""

    def __init__(self, doc) -> None:
        self.__doc = doc

    def resource_loading(self, args) -> ResourceLoadingAction:
        reason = NOT_LOCAL
        try:
            path = resolve(base_folder(self.__doc), args.original_uri)
            if path is not None:
                reason = NOT_READABLE
                data = image_bytes(path)
                if data:
                    args.set_data(data)
                    return ResourceLoadingAction.UserProvided
        except Exception:  # noqa: BLE001  a bad path or a broken image must not stop the load
            pass
        if self.__doc.warning_callback is not None:
            self.__doc.warning_callback.warning(WarningInfo(
                WarningType.DataLoss, WarningSource.Markdown,
                f"Image '{args.original_uri}' is kept as a link: {reason}."))
        return ResourceLoadingAction.Skip

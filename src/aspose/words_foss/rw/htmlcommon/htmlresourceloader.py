from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from aspose.foundation.common import systempal
    from aspose.foundation.images import imageutil
    from aspose.foundation.io import streamutil
    from dotnet.encoding import Encoding
    from dotnet.encoding import streams
    from aspose.words_foss.rw.htmlcommon.dataurl import DataUrl
    from aspose.words_foss.model.loading.iresourceloadingcallback import IResourceLoadingCallback
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.loading.resourceloadingaction import ResourceLoadingAction
    from aspose.words_foss.model.loading.resourceloadingargs import ResourceLoadingArgs
    from aspose.words_foss.rw.htmlcommon.resourceloadresult import ResourceLoadResult
    from aspose.words_foss.model.loading.resourcetype import ResourceType
    from aspose.words_foss.model.document.warninginfo import WarningInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.document import convertutil
    from aspose.words_foss.rw.htmlcommon import htmlimageutil
    from aspose.words_foss.rw.vml import vmlutil
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    systempal = _lazy_import(globals(), 'systempal', 'aspose.foundation.common', 'systempal')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    DataUrl = _lazy_import(globals(), 'DataUrl', 'aspose.words_foss.rw.htmlcommon.dataurl', 'DataUrl')
    ResourceLoadingAction = _lazy_import(globals(), 'ResourceLoadingAction', 'aspose.words_foss.model.loading.resourceloadingaction', 'ResourceLoadingAction')
    ResourceLoadingArgs = _lazy_import(globals(), 'ResourceLoadingArgs', 'aspose.words_foss.model.loading.resourceloadingargs', 'ResourceLoadingArgs')
    ResourceLoadResult = _lazy_import(globals(), 'ResourceLoadResult', 'aspose.words_foss.rw.htmlcommon.resourceloadresult', 'ResourceLoadResult')
    ResourceType = _lazy_import(globals(), 'ResourceType', 'aspose.words_foss.model.loading.resourcetype', 'ResourceType')
    WarningInfo = _lazy_import(globals(), 'WarningInfo', 'aspose.words_foss.model.document.warninginfo', 'WarningInfo')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    convertutil = _lazy_import(globals(), 'convertutil', 'aspose.words_foss.model.document', 'convertutil')
    htmlimageutil = _lazy_import(globals(), 'htmlimageutil', 'aspose.words_foss.rw.htmlcommon', 'htmlimageutil')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')


class HtmlResourceLoader:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, resourceLoadingCallback: IResourceLoadingCallback, warningCallback: IWarningCallback, /) -> None: ...
    def __init__(self, resourceLoadingCallback: IResourceLoadingCallback = ..., warningCallback: IWarningCallback = ..., /) -> None:
        self.__warning_callback: IWarningCallback = None
        self.__resource_loading_callback: IResourceLoadingCallback = None
        self.__external_resource_cache: dict[str, list[int]] = {}
        self.__embedded_resource_cache: dict[str, list[int]] = {}
        self.__web_request_timeout: int = 100000
        if resourceLoadingCallback is not ...:
            self.__resource_loading_callback = resourceLoadingCallback
        if warningCallback is not ...:
            self.__warning_callback = warningCallback

    def cache_embedded_resource(self, originalUri: str, data: list[int]) -> None:
        self.__embedded_resource_cache[originalUri] = data

    def load(self, baseUri: str, originalUri: str, resourceType: ResourceType) -> ResourceLoadResult:

        # WORDSNET-23677 Empty URIs cannot reference anything and we shouldn't process them.
        if not stringutil.has_chars(originalUri):
            return ResourceLoadResult(None, ResourceLoadingAction.Default)

        # Data URLs are not external; they are processed internally.
        dataUrlLoadResult = self.parse_data_url(originalUri, resourceType)
        if dataUrlLoadResult is not None:
            return dataUrlLoadResult

        absoluteUri = uriutil.construct_unescaped_absolute_uri(baseUri, originalUri)

        resourceBytes = None
        action = ResourceLoadingAction.Default

        # Invoke the resource loading callback, if provided by the user.
        if self.__resource_loading_callback is not None:
            args = ResourceLoadingArgs(absoluteUri, originalUri, resourceType)
            action = self.__resource_loading_callback.resource_loading(args)

            # The user could change args.Uri in his callback.
            if args.uri != absoluteUri:
                absoluteUri = args.uri

                # The new URI provided by the user may be a data URL.
                if action == ResourceLoadingAction.Default:
                    dataUrlLoadResult = self.parse_data_url(args.uri, resourceType)
                    if dataUrlLoadResult is not None:
                        return dataUrlLoadResult

            if action == ResourceLoadingAction.UserProvided:
                resourceBytes = args.get_data()

        if action == ResourceLoadingAction.Default:
            resourceBytes = self.load_from_cache_or_uri(originalUri, absoluteUri, resourceType)

        # If loading of the resource has been skipped, the resource data array must be null.

        # WORDSNET-15038 Try to unzip an image blob, as it can come in a zip-archived format.
        if resourceType == ResourceType.Image:
            resourceBytes = vmlutil.unpack_image(resourceBytes)

        return ResourceLoadResult(resourceBytes, action)

    def load_bytes_by_uri(self, uri: str) -> list[int]:
        loadedData = None
        try:
            with systempal.open_stream_from_href(uri, self.__web_request_timeout) as stream:
                if streams.length(stream) > 0:
                    loadedData = streamutil.copy_stream_to_byte_array(stream)
        except Exception:
            # Suppress data loading exceptions.
            pass

        # WORDSNET-14515 Issue a WarningType.DataLoss warning in case a resource is not loaded.
        if loadedData is None:
            self.warn_about_resource_loading_error(uri)

        return loadedData

    def load_css(self, baseUri: str, originalUri: str) -> str:
        result = self.load(baseUri, originalUri, ResourceType.CssStyleSheet)
        return Encoding.UTF8.get_string(result.resource_bytes) if result.resource_bytes is not None else None

    def load_font(self, baseUri: str, originalUri: str) -> list[int]:
        result = self.load(baseUri, originalUri, ResourceType.Font)
        return result.resource_bytes

    def load_from_cache_or_uri(self, originalUri: str, absoluteUri: str, resourceType: ResourceType) -> list[int]:
        if originalUri in self.__embedded_resource_cache:
            return self.__embedded_resource_cache[originalUri]

        if absoluteUri in self.__external_resource_cache:
            return self.__external_resource_cache[absoluteUri]

        data = self.load_resource_by_uri(absoluteUri, resourceType)
        self.__external_resource_cache[absoluteUri] = data
        return data

    def load_html_document(self, baseUri: str, originalUri: str) -> list[int]:
        result = self.load(baseUri, originalUri, ResourceType.Document)
        return result.resource_bytes

    @overload
    def load_image(self, baseUri: str, originalUri: str, /) -> list[int]: ...
    @overload
    def load_image(self, baseUri: str, originalUri: str, returnNoImageIfMissing: bool, /) -> list[int]: ...
    def load_image(self, baseUri: str, originalUri: str, returnNoImageIfMissing: bool = ..., /) -> list[int]:
        if returnNoImageIfMissing is ...:
            returnNoImageIfMissing = True

        result = self.load(baseUri, originalUri, ResourceType.Image)

        # Skipped images will be interpreted as external links.
        if result.loading_action == ResourceLoadingAction.Skip:
            return None

        if htmlimageutil.is_insertable_image(result.resource_bytes):
            return result.resource_bytes

        # WORDSNET-2579 Try to load using the direct link for corrupted images.
        if result.loading_action == ResourceLoadingAction.Default:
            reloadedImageBytes = self.reload_embedded_image(baseUri, originalUri)
            if htmlimageutil.is_insertable_image(reloadedImageBytes):
                return reloadedImageBytes

        return imageutil.get_no_image_bytes() if returnNoImageIfMissing else None

    def load_resource_by_uri(self, uri: str, resourceType: ResourceType) -> list[int]:
        if resourceType in (ResourceType.CssStyleSheet, ResourceType.Document, ResourceType.Font):
            canLoad = True
        elif resourceType == ResourceType.Image:
            canLoad = not uriutil.is_cid(uri)
        else:
            canLoad = False

        return self.load_bytes_by_uri(uri) if canLoad else None

    def parse_data_url(self, uri: str, resourceType: ResourceType) -> ResourceLoadResult:
        # From the calling code's point of view, data embedded as data URLs are similar to
        # data provided by user code: they are not loaded from external resources.
        dataUrlAction = ResourceLoadingAction.UserProvided

        dataUrl = DataUrl.parse(uri)

        # An instance with no data means the URI was recognized as a data URL but could not
        # be parsed further. A None result means the URI is not a data URL.
        if dataUrl is not None:
            if len(dataUrl.data) == 0:
                self.warn_about_resource_loading_error(uri)
                return ResourceLoadResult(None, dataUrlAction)

            # Image resources are binary, except SVG images, which are textual.
            # WORDSNET-19654 Added support for SVG embedded in data URLs.
            dataInUtf8 = dataUrl.get_data_in_utf_8()
            dataBytes = (
                dataUrl.data
                if (resourceType == ResourceType.Image and not imageutil.is_svg(dataInUtf8))
                else dataInUtf8
            )

            return ResourceLoadResult(dataBytes, dataUrlAction)

        return None

    def reload_embedded_image(self, baseUri: str, originalUri: str) -> list[int]:
        if originalUri in self.__embedded_resource_cache:
            del self.__embedded_resource_cache[originalUri]
            loadResult = self.load(baseUri, originalUri, ResourceType.Image)
            return loadResult.resource_bytes
        return None

    def update_shape(self, shape: Shape) -> None:
        if not shape.image_data.is_link_only:
            return

        baseUri = ""
        originalUri = shape.image_data.source_full_name

        result = self.load(baseUri, originalUri, ResourceType.Image)
        if not arrayutil.has_data(result.resource_bytes):
            return

        if result.loading_action == ResourceLoadingAction.UserProvided:
            # The customer has provided an image or the image is embedded as a data URL,
            # so insert it into the shape.
            shape.image_data.image_bytes = result.resource_bytes
        elif result.loading_action == ResourceLoadingAction.Default:
            # By default leave the shape image as an external link and only update its size.
            pass
        elif result.loading_action == ResourceLoadingAction.Skip:
            # The customer wants to skip loading the image, so do nothing.
            return
        else:
            return

        size = imageutil.get_image_size(result.resource_bytes)
        # WORDSNET-22219 The ImageSizeCore.Width/Height are in pixels, but in shape they should be in points.
        widthInPoints = convertutil.pixel_to_point(size.width, size.horizontal_resolution)
        heightInPoints = convertutil.pixel_to_point(size.height, size.vertical_resolution)
        shape.set_size_safe(widthInPoints, heightInPoints)

    def warn_about_resource_loading_error(self, uri: str) -> None:
        if self.__warning_callback is not None:
            # URIs may be very long (especially data URLs), so keep warning messages short.
            # The limit counts UTF-16 code units, as the C# Length does.
            uriLengthLimit = 256
            units = uri.encode("utf-16-le", "surrogatepass")
            if len(units) > uriLengthLimit * 2:
                uri = units[: uriLengthLimit * 2].decode("utf-16-le", "surrogatepass") + "..."

            self.__warning_callback.warning(WarningInfo(
                WarningType.DataLoss,
                WarningSource.Html,
                "Couldn't load a resource from '" + uri + "'.",
            ))

    @property
    def web_request_timeout(self) -> int:
        return self.__web_request_timeout

    @web_request_timeout.setter
    def web_request_timeout(self, value: int) -> None:
        self.__web_request_timeout = value
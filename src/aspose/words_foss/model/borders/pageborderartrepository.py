from __future__ import annotations
import threading

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import imageconstants
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.images import imageutil
    from aspose.foundation.images.imagesizecore import ImageSizeCore
    from aspose.foundation.io import streamutil
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.model.borders.bordertype import BorderType
    from dotnet.exceptions import InvalidOperationException
    from dotnet.globalization import NumberParsing
    from dotnet.globalization import NumberStyles
    from aspose.words_foss.model.borders.pageborderart import PageBorderArt
    from aspose.words_foss.model.borders.pageborderartelementposition import PageBorderArtElementPosition
    from aspose.words_foss.model.borders.pageborderartinfo import PageBorderArtInfo
    from aspose.words_foss.resourceutil import fetch_resource_stream
else:
    imageconstants = _lazy_import(globals(), 'imageconstants', 'aspose.foundation.base', 'imageconstants')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    ImageSizeCore = _lazy_import(globals(), 'ImageSizeCore', 'aspose.foundation.images.imagesizecore', 'ImageSizeCore')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    BorderType = _lazy_import(globals(), 'BorderType', 'aspose.words_foss.model.borders.bordertype', 'BorderType')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NumberParsing = _lazy_import(globals(), 'NumberParsing', 'dotnet.globalization', 'NumberParsing')
    NumberStyles = _lazy_import(globals(), 'NumberStyles', 'dotnet.globalization', 'NumberStyles')
    PageBorderArt = _lazy_import(globals(), 'PageBorderArt', 'aspose.words_foss.model.borders.pageborderart', 'PageBorderArt')
    PageBorderArtElementPosition = _lazy_import(globals(), 'PageBorderArtElementPosition', 'aspose.words_foss.model.borders.pageborderartelementposition', 'PageBorderArtElementPosition')
    PageBorderArtInfo = _lazy_import(globals(), 'PageBorderArtInfo', 'aspose.words_foss.model.borders.pageborderartinfo', 'PageBorderArtInfo')
    fetch_resource_stream = _lazy_import(globals(), 'fetch_resource_stream', 'aspose.words_foss.resourceutil', 'fetch_resource_stream')


__cache_sync_root: threading.RLock = threading.RLock()
__page_border_art_info_cache: IntToObjDictionary[PageBorderArtInfo] = None


def get_ecma_376_border_art(pageBorderArt: PageBorderArt) -> PageBorderArt:
    if pageBorderArt == PageBorderArt.Earth3:
        # Experiments show that this value is not accessible via MS Word GUI,
        # and no border art is rendered for this value if specified directly in document.
        # Let's assign it Earth2 value, according to the legacy code in Iso29500ComplianceEnforcer.
        return PageBorderArt.Earth2
    elif pageBorderArt == PageBorderArt.Triangle1:
        return PageBorderArt.Tribal1
    elif pageBorderArt == PageBorderArt.Triangle2:
        return PageBorderArt.Tribal2
    elif pageBorderArt == PageBorderArt.TriangleCircle1:
        return PageBorderArt.Tribal3
    elif pageBorderArt == PageBorderArt.TriangleCircle2:
        return PageBorderArt.Tribal4
    elif pageBorderArt == PageBorderArt.Shapes1:
        return PageBorderArt.Tribal5
    elif pageBorderArt == PageBorderArt.Shapes2:
        return PageBorderArt.Tribal6

    # MS-OI29500/[MS-OI29500].pdf / 2.1.528 Part 1 Section 17.18.2, ST_Border (Border Styles):
    # The standard states that custom is a valid enumeration value, however in MS Word,
    # if the enumeration value of an ST_Border simple type is custom, then the file is considered corrupt.
    return pageBorderArt


def get_element_bytes(elementName: str) -> list[int]:
    try:
        with fetch_resource_stream("Aspose.Words.Resources.PageBorderArt." + elementName) as stream:
            # Some images for border art don't appear correctly if they don't have
            # placeable header. To solve this problem we add the code below.
            # In this case, width and height in imageSizeCore can have any values,
            # but they should be greater than zero.
            imageSizeCore = ImageSizeCore.create_with_resolution(
                1, 1, imageconstants.StandardResolution)

            return imageutil.prepend_wmf_placeable_header(
                streamutil.copy_stream_to_byte_array(stream), imageSizeCore)
    except Exception:
        return []


def get_iso_29500_border_art(pageBorderArt: PageBorderArt) -> PageBorderArt:
    # Experiments with MS Word 2016 show that there's a mutual correspondence
    # between Tribal* border art styles and ISO29500 border art styles,
    # in range from Triangle1 to Shapes2.
    if pageBorderArt == PageBorderArt.Tribal1:
        return PageBorderArt.Triangle1
    elif pageBorderArt == PageBorderArt.Tribal2:
        return PageBorderArt.Triangle2
    elif pageBorderArt == PageBorderArt.Tribal3:
        return PageBorderArt.TriangleCircle1
    elif pageBorderArt == PageBorderArt.Tribal4:
        return PageBorderArt.TriangleCircle2
    elif pageBorderArt == PageBorderArt.Tribal5:
        return PageBorderArt.Shapes1
    elif pageBorderArt == PageBorderArt.Tribal6:
        return PageBorderArt.Shapes2
    else:
        return pageBorderArt


def get_page_border_art_info(pageBorderArt: PageBorderArt) -> PageBorderArtInfo:
    # Only ECMA376 border art graphics information is available.
    pageBorderArt = get_ecma_376_border_art(pageBorderArt)

    info = page_border_art_info_cache()[int(pageBorderArt)]
    if info is not None:
        return info

    raise InvalidOperationException("Unknown border art.")


def load_page_border_art_xml() -> IntToObjDictionary[PageBorderArtInfo]:
    resourceName = "Aspose.Words.Resources.PageBorderArt.Definitions.xml"

    result = IntToObjDictionary()

    with fetch_resource_stream(resourceName) as stream:
        xr = AnyXmlReader(stream)

        while xr.read_child("BorderArtDefinitions"):
            pageBorderArtInfo = PageBorderArtInfo(
                0 if (text := xr.read_attribute("id", "-1")) is None
                else NumberParsing.parse_int32(text, NumberStyles.Integer, None),
                0 if (text := xr.read_attribute("contraction", "0")) is None
                else NumberParsing.parse_int32(text, NumberStyles.Integer, None),
                0 if (text := xr.read_attribute("hexpansion", "0")) is None
                else NumberParsing.parse_int32(text, NumberStyles.Integer, None),
                0 if (text := xr.read_attribute("vexpansion", "0")) is None
                else NumberParsing.parse_int32(text, NumberStyles.Integer, None),
            )

            pageBorderArtInfo.set_element(BorderType.Top, PageBorderArtElementPosition.First,
                                          get_element_bytes(xr.read_attribute("tl", "")))
            pageBorderArtInfo.set_element(BorderType.Top, PageBorderArtElementPosition.Middle,
                                          get_element_bytes(xr.read_attribute("t", "")))
            pageBorderArtInfo.set_element(BorderType.Top, PageBorderArtElementPosition.Last,
                                          get_element_bytes(xr.read_attribute("tr", "")))

            pageBorderArtInfo.set_element(BorderType.Left, PageBorderArtElementPosition.Middle,
                                          get_element_bytes(xr.read_attribute("l", "")))
            pageBorderArtInfo.set_element(BorderType.Right, PageBorderArtElementPosition.Middle,
                                          get_element_bytes(xr.read_attribute("r", "")))

            pageBorderArtInfo.set_element(BorderType.Bottom, PageBorderArtElementPosition.First,
                                          get_element_bytes(xr.read_attribute("bl", "")))
            pageBorderArtInfo.set_element(BorderType.Bottom, PageBorderArtElementPosition.Middle,
                                          get_element_bytes(xr.read_attribute("b", "")))
            pageBorderArtInfo.set_element(BorderType.Bottom, PageBorderArtElementPosition.Last,
                                          get_element_bytes(xr.read_attribute("br", "")))

            result.add(pageBorderArtInfo.id, pageBorderArtInfo)

    return result


def page_border_art_info_cache() -> IntToObjDictionary[PageBorderArtInfo]:
    global __page_border_art_info_cache

    # double-checked locking pattern.
    if __page_border_art_info_cache is None:
        with __cache_sync_root:
            if __page_border_art_info_cache is None:
                __page_border_art_info_cache = load_page_border_art_xml()

    return __page_border_art_info_cache
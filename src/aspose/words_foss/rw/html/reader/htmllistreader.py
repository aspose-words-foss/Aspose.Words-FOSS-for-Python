from __future__ import annotations
from aspose.words_foss.rw.html.reader.htmllistreader_partial_part_1 import HtmlListReader_partial_part_1
import math
import struct

from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections import stackextension
    from aspose.words_foss.rw.html.css.boxmodel.csslength import CssLength
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.rw.html.css.documentstyleresolver.documentformatter import DocumentFormatter
    from aspose.words_foss.rw.html import htmlconstants
    from aspose.words_foss.rw.html.reader.htmlbulletlistitem import HtmlBulletListItem
    from aspose.words_foss.rw.html.reader.htmllistitembase import HtmlListItemBase
    from aspose.words_foss.rw.html.reader.htmllistiteminfo import HtmlListItemInfo
    from aspose.words_foss.rw.html.htmllist.htmllistitemmarker import HtmlListItemMarker
    from aspose.words_foss.rw.html.reader.htmllistlevelid import HtmlListLevelId
    from aspose.words_foss.rw.html.reader.htmllistlevelinfo import HtmlListLevelInfo
    from aspose.words_foss.rw.html.reader.htmlmarkertype import HtmlMarkerType
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellistmanager import HtmlModelListManager
    from aspose.words_foss.rw.html.reader.htmlnumberlistitem import HtmlNumberListItem
    from aspose.words_foss.rw.html.reader.htmlpicturebulletlistitem import HtmlPictureBulletListItem
    from aspose.words_foss.rw.html.reader.htmlpicturebulletloader import HtmlPictureBulletLoader
    from aspose.words_foss.rw.htmlcommon.htmlresourceloader import HtmlResourceLoader
    from aspose.words_foss.model.lists.listlevel import ListLevel
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')
    HtmlBulletListItem = _lazy_import(globals(), 'HtmlBulletListItem', 'aspose.words_foss.rw.html.reader.htmlbulletlistitem', 'HtmlBulletListItem')
    HtmlListLevelId = _lazy_import(globals(), 'HtmlListLevelId', 'aspose.words_foss.rw.html.reader.htmllistlevelid', 'HtmlListLevelId')
    HtmlMarkerType = _lazy_import(globals(), 'HtmlMarkerType', 'aspose.words_foss.rw.html.reader.htmlmarkertype', 'HtmlMarkerType')
    HtmlModelListManager = _lazy_import(globals(), 'HtmlModelListManager', 'aspose.words_foss.rw.html.reader.modellist.htmlmodellistmanager', 'HtmlModelListManager')
    HtmlNumberListItem = _lazy_import(globals(), 'HtmlNumberListItem', 'aspose.words_foss.rw.html.reader.htmlnumberlistitem', 'HtmlNumberListItem')
    HtmlPictureBulletListItem = _lazy_import(globals(), 'HtmlPictureBulletListItem', 'aspose.words_foss.rw.html.reader.htmlpicturebulletlistitem', 'HtmlPictureBulletListItem')
    HtmlPictureBulletLoader = _lazy_import(globals(), 'HtmlPictureBulletLoader', 'aspose.words_foss.rw.html.reader.htmlpicturebulletloader', 'HtmlPictureBulletLoader')
    ListLevel = _lazy_import(globals(), 'ListLevel', 'aspose.words_foss.model.lists.listlevel', 'ListLevel')


def _cast_double_to_int32(value: float) -> int:
    # C# (int) of a double: truncates toward zero, saturates, and NaN gives 0.
    if math.isnan(value):
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return math.trunc(value)


def _to_single(value: float) -> float:
    # C# (float) of a double: rounds to 32-bit precision.
    try:
        return struct.unpack("<f", struct.pack("<f", value))[0]
    except OverflowError:
        return math.copysign(math.inf, value)


def _double_divide(numerator: float, denominator: float) -> float:
    # C# double division does not raise: a zero divisor gives an infinity or NaN.
    if denominator == 0.0:
        if numerator == 0.0 or math.isnan(numerator):
            return math.nan
        return math.copysign(math.inf, numerator) * math.copysign(1.0, denominator)
    return numerator / denominator


class HtmlListReader(HtmlListReader_partial_part_1):
    def __init__(self, builder: DocumentBuilder, documentFormatter: DocumentFormatter, htmlResourceLoader: HtmlResourceLoader, baseUri: str, defaultWholeListLeftIndent: float, adjustMarkerPositions: bool) -> None:

        self.__builder: DocumentBuilder = builder
        self.__document_formatter: DocumentFormatter = documentFormatter
        self.__html_resource_loader: HtmlResourceLoader = htmlResourceLoader
        self.__base_uri: str = baseUri

        self.__picture_bullet_loader: HtmlPictureBulletLoader = HtmlPictureBulletLoader(
            self.__builder.document,
            self.__html_resource_loader,
            self.__base_uri)
        self.__list_level_infos: list[HtmlListLevelInfo] = []
        self.__adjust_marker_positions: bool = adjustMarkerPositions
        self.__default_whole_list_left_indent: float = defaultWholeListLeftIndent
        self.__whole_list_left_indent: float = 0.0
        self.__item: HtmlListItemInfo = None
        self.__opened_list_item_count: int = 0

        self.__model_list_manager: HtmlModelListManager = HtmlModelListManager(self.__builder.document)
        self.__is_last_list_item_paragraph_list_item: bool = False

    def calculate_whole_list_left_indent(self) -> None:
        # We only apply left indent value from the document builder to list elements only if elements don't have
        # custom left position.

        # We cannot just use the current 'left' value returned by our CSS box model, because it also includes the padding
        # of the list element. The left padding on list elements shouldn't be taken into account when deciding
        # whether a list has custom (non-default) left indent.

        is_rtl = self.__document_formatter.is_block_rtl()

        if is_rtl:
            parent_box_has_custom_left = self.__document_formatter.box_model.has_custom_parent_right()
        else:
            parent_box_has_custom_left = self.__document_formatter.box_model.has_custom_parent_left()

        left_margin_property = "margin-right" if is_rtl else "margin-left"
        list_has_custom_left_margin = self.__document_formatter.element_declarations[left_margin_property] is not None

        if parent_box_has_custom_left or list_has_custom_left_margin:
            self.__whole_list_left_indent = 0.0
        else:
            self.__whole_list_left_indent = self.__default_whole_list_left_indent

    @property
    def current_level_number(self) -> int:
        list_level_info = self.current_list_level_info
        return list_level_info.list_level_number if list_level_info is not None else -1

    @property
    def current_list_level_info(self) -> HtmlListLevelInfo:
        return stackextension.top(self.__list_level_infos)

    def end_level(self) -> None:
        if len(self.__list_level_infos) > 0:
            self.__list_level_infos.pop()

        if len(self.__list_level_infos) == 0:
            # Reset the value so it cannot accidentally be used from outside the list.
            self.__whole_list_left_indent = 0.0

            if not self.__is_last_list_item_paragraph_list_item:
                self.__model_list_manager.delete_all_lists()

    @staticmethod
    def get_corrected_picture_bullet_height_in_points(pictureBullet: Shape) -> float:
        # Seems like we should always add this value to image's height to make it have same size as in browsers.
        picture_bullet_height_correction_value_in_points = 2.0
        original_height_in_points = pictureBullet.image_data.image_size.height_points
        return original_height_in_points + picture_bullet_height_correction_value_in_points

    def get_current_element_left_indent(self) -> CssLength:
        if self.__document_formatter.is_block_rtl():
            return self.__document_formatter.box_model.right
        return self.__document_formatter.box_model.left

    def get_html_list_item(self, listLevelInfo: HtmlListLevelInfo, listItemMarker: HtmlListItemMarker, imageUrl: str, generatedContent: str, isListItemNoneListStyle: bool, isParagraphListItem: bool) -> HtmlListItemBase:
        list_level_number = self.__document_formatter.element_declarations.get_number(
            htmlconstants.ListLevelNumber)
        if not mathutil.is_min_value(list_level_number):
            html_list_level_number = _cast_double_to_int32(list_level_number)
        else:
            html_list_level_number = listLevelInfo.list_level_number

        picture_bullet_id = self.__picture_bullet_loader.get_picture_bullet_id(imageUrl)
        if picture_bullet_id >= 0:
            picture_bullet = self.__builder.document.lists.get_picture_bullet(picture_bullet_id)
            corrected_height_in_points = self.get_corrected_picture_bullet_height_in_points(picture_bullet)
            picture_bullet_height = convertutilcore.point_to_half_point(corrected_height_in_points)

            return HtmlPictureBulletListItem(
                HtmlListLevelId(html_list_level_number),
                picture_bullet_id,
                picture_bullet_height)

        if isParagraphListItem:
            list_number_format_value = self.__document_formatter.element_declarations.get_string(
                htmlconstants.ListNumberFormat)
            list_number_values_value = self.__document_formatter.element_declarations.get_string(
                htmlconstants.ListNumberValues)
            list_number_styles_value = self.__document_formatter.element_declarations.get_string(
                htmlconstants.ListNumberStyles)

            paragraph_list_item = HtmlNumberListItem.create(
                list_number_format_value,
                list_number_values_value,
                list_number_styles_value,
                html_list_level_number)

            if paragraph_list_item is not None:
                return paragraph_list_item
        elif stringutil.has_chars(generatedContent):
            generated_content_list_item = HtmlNumberListItem.create(
                self.__document_formatter,
                generatedContent,
                html_list_level_number)

            if generated_content_list_item is not None:
                return generated_content_list_item

        if listItemMarker.is_bullet:
            number_format = self.__document_formatter.element_declarations.get_string(
                htmlconstants.ListLabelNumberFormat)
            font_family = self.__document_formatter.element_declarations.get_string(
                htmlconstants.OriginalFontFamily)
            if self.is_valid_number_format_for_bullet(number_format) and stringutil.has_chars(font_family):
                return HtmlBulletListItem(
                    HtmlListLevelId(html_list_level_number),
                    HtmlMarkerType.Aw,
                    self.__builder,
                    self.__document_formatter,
                    number_format,
                    listItemMarker.number_style,
                    font_family)

            content_as_string = self.__document_formatter.before_pseudo_element_declarations.get_string("content")

            # WORDSNET-14766 Import custom list markers from pseudo-elements.
            # If li element has no roundtrip information about marker, we can import it from
            # pseudo-element. Depending on the direction we should import marker info
            # not only from ::before but also ::after pseudo-element.
            if (not self.__document_formatter.is_block_rtl()
                    and isListItemNoneListStyle
                    and self.is_valid_number_format_for_bullet(content_as_string)):
                return HtmlBulletListItem(
                    HtmlListLevelId(listLevelInfo.list_level_number),
                    HtmlMarkerType.PseudoElement,
                    self.__builder,
                    self.__document_formatter,
                    content_as_string,
                    listItemMarker.number_style,
                    "")

            return HtmlBulletListItem(
                HtmlListLevelId(html_list_level_number),
                HtmlMarkerType.Html,
                self.__builder,
                self.__document_formatter,
                listItemMarker.bullet_format,
                listItemMarker.number_style,
                listItemMarker.bullet_font_name)

        return HtmlNumberListItem.create(
            html_list_level_number,
            listLevelInfo.list_level_number_value + 1,
            listItemMarker.number_style)

    def get_marker_text_width(self, htmlListItem: HtmlListItemBase, imageUrl: str) -> float:
        picture_bullet_id = self.__picture_bullet_loader.get_picture_bullet_id(imageUrl)
        if picture_bullet_id >= 0:
            picture_bullet = self.__builder.document.lists.get_picture_bullet(picture_bullet_id)
            original_height_in_points = picture_bullet.image_data.image_size.height_points
            corrected_height_in_points = self.get_corrected_picture_bullet_height_in_points(picture_bullet)

            return _double_divide(
                picture_bullet.image_data.image_size.width_points * corrected_height_in_points,
                original_height_in_points)

        list_label_font = self.__builder.current_paragraph.list_label.font
        draw_font = self.__builder.document.font_provider.fetch_dr_font(
            list_label_font.name,
            _to_single(list_label_font.size),
            list_label_font.font_style)

        return draw_font.get_text_width_points(htmlListItem.list_label_string)

    @staticmethod
    def is_valid_number_format_for_bullet(numberFormat: str) -> bool:
        # C# Length counts UTF-16 units: a single character outside the BMP has length 2.
        return (
            stringutil.has_chars(numberFormat)
            and len(numberFormat) == 1
            and ord(numberFormat) <= 0xFFFF
            and not ListLevel.is_placeholder(numberFormat[0])
        )
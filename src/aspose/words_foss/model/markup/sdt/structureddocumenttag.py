from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.text import controlchar
from aspose.words_foss.model.nodes.compositenode import CompositeNode
from aspose.words_foss.model.markup.imarkupnode import IMarkupNode
from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
from aspose.words_foss.model.markup.sdt.istructureddocumenttag import IStructuredDocumentTag
from aspose.words_foss.model.revisions.itrackablenode import ITrackableNode
from aspose.words_foss.model.markup.sdt.structureddocumenttag_partial_part_1 import StructuredDocumentTag_partial_part_1
from aspose.words_foss.model.markup.sdt.structureddocumenttag_partial_part_2 import StructuredDocumentTag_partial_part_2
from aspose.words_foss.model.markup.sdt.structureddocumenttag_partial_part_3 import StructuredDocumentTag_partial_part_3
from aspose.words_foss.model.markup.sdt.structureddocumenttag_partial_part_4 import StructuredDocumentTag_partial_part_4
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.markup.sdt.sdtappearance import SdtAppearance
    from aspose.words_foss.model.markup.sdt.sdtbuildingblockgallery import SdtBuildingBlockGallery
    from aspose.words_foss.model.markup.sdt.sdtcheckbox import SdtCheckBox
    from aspose.words_foss.model.markup.sdt.sdtcitation import SdtCitation
    from aspose.words_foss.model.markup.sdt.sdtcombobox import SdtComboBox
    from aspose.words_foss.model.markup.sdt.sdtdate import SdtDate
    from aspose.words_foss.model.markup.sdt.sdtdropdownlist import SdtDropDownList
    from aspose.words_foss.model.markup.sdt.sdtempty import SdtEmpty
    from aspose.words_foss.model.markup.sdt.sdtgroup import SdtGroup
    from aspose.words_foss.model.markup.sdt.sdtpicture import SdtPicture
    from aspose.words_foss.model.markup.sdt.sdttext import SdtText
    from aspose.words_foss.model.markup.sdt.sdtrepeatingsectionitem import SdtRepeatingSectionItem
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
    from aspose.words_foss.model.markup.sdt.sdtwebextensionrelationship import SdtWebExtensionRelationship
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    MarkupLevel = _lazy_import(globals(), 'MarkupLevel', 'aspose.words_foss.model.markup.markuplevel', 'MarkupLevel')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    SdtAppearance = _lazy_import(globals(), 'SdtAppearance', 'aspose.words_foss.model.markup.sdt.sdtappearance', 'SdtAppearance')
    SdtBuildingBlockGallery = _lazy_import(globals(), 'SdtBuildingBlockGallery', 'aspose.words_foss.model.markup.sdt.sdtbuildingblockgallery', 'SdtBuildingBlockGallery')
    SdtCheckBox = _lazy_import(globals(), 'SdtCheckBox', 'aspose.words_foss.model.markup.sdt.sdtcheckbox', 'SdtCheckBox')
    SdtCitation = _lazy_import(globals(), 'SdtCitation', 'aspose.words_foss.model.markup.sdt.sdtcitation', 'SdtCitation')
    SdtComboBox = _lazy_import(globals(), 'SdtComboBox', 'aspose.words_foss.model.markup.sdt.sdtcombobox', 'SdtComboBox')
    SdtDate = _lazy_import(globals(), 'SdtDate', 'aspose.words_foss.model.markup.sdt.sdtdate', 'SdtDate')
    SdtDropDownList = _lazy_import(globals(), 'SdtDropDownList', 'aspose.words_foss.model.markup.sdt.sdtdropdownlist', 'SdtDropDownList')
    SdtEmpty = _lazy_import(globals(), 'SdtEmpty', 'aspose.words_foss.model.markup.sdt.sdtempty', 'SdtEmpty')
    SdtGroup = _lazy_import(globals(), 'SdtGroup', 'aspose.words_foss.model.markup.sdt.sdtgroup', 'SdtGroup')
    SdtPicture = _lazy_import(globals(), 'SdtPicture', 'aspose.words_foss.model.markup.sdt.sdtpicture', 'SdtPicture')
    SdtText = _lazy_import(globals(), 'SdtText', 'aspose.words_foss.model.markup.sdt.sdttext', 'SdtText')
    SdtRepeatingSectionItem = _lazy_import(globals(), 'SdtRepeatingSectionItem', 'aspose.words_foss.model.markup.sdt.sdtrepeatingsectionitem', 'SdtRepeatingSectionItem')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')
    SdtWebExtensionRelationship = _lazy_import(globals(), 'SdtWebExtensionRelationship', 'aspose.words_foss.model.markup.sdt.sdtwebextensionrelationship', 'SdtWebExtensionRelationship')

if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.buildingblocks.buildingblock import BuildingBlock
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.markup.sdt.sdtcontrolproperties import SdtControlProperties
    from aspose.words_foss.model.markup.sdt.xmlmapping import XmlMapping


class StructuredDocumentTag(StructuredDocumentTag_partial_part_1, StructuredDocumentTag_partial_part_2, StructuredDocumentTag_partial_part_3, StructuredDocumentTag_partial_part_4, CompositeNode, IMarkupNode, ITrackableNode, IRunAttrSource, IStructuredDocumentTag):
    CoverPageBuildingBlockGallery: str = "Cover Pages"
    __unused_sdt_id: int = -1
    __sdt_type: str = " SDT type."
    __sdt_types: str = " SDT types."
    __accessible_for: str = " is only accessible for "
    __error_date: str = __accessible_for + "Date" + __sdt_type
    __error_checkbox: str = __accessible_for + "Checkbox" + __sdt_type
    __error_building_block: str = __accessible_for + "BuildingBlockGallery" + __sdt_type
    __error_full_date: str = "FullDate" + __error_date
    __error_calendar_type: str = "CalendarType" + __error_date
    __error_date_display_locale: str = "DateDisplayLocale" + __error_date
    __error_date_display_format: str = "DateDisplayFormat" + __error_date
    __error_date_storage_format: str = "DateStorageFormat" + __error_date
    __error_building_block_type: str = "BuildingBlockType" + __error_building_block
    __error_building_block_category: str = "BuildingBlockCategory" + __error_building_block
    __error_checkbox_checked: str = "Checked" + __error_checkbox
    __error_checkbox_content_checked: str = "ContentChecked" + __error_checkbox
    __error_checkbox_set_checked_symbol: str = "SetCheckedSymbol" + __error_checkbox
    __error_checkbox_set_unchecked_symbol: str = "SetUncheckedSymbol" + __error_checkbox
    __error_list_items: str = "ListItems" + __accessible_for + "ComboBox or DropDownList" + __sdt_types
    __error_multiline: str = "Multiline" + __accessible_for + "Richtext and Plaintext" + __sdt_types
    __error_please_report: str = "Please report exception."
    __breaks: list[str] = [controlchar.CellChar, controlchar.ParagraphBreakChar, controlchar.SectionBreakChar]

    @overload
    def __init__(self, doc: DocumentBase, type: SdtType, level: MarkupLevel, /) -> None: ...
    @overload
    def __init__(self, doc: DocumentBase, level: MarkupLevel, /) -> None: ...
    def __init__(self, doc: DocumentBase, type: SdtType | MarkupLevel, level: MarkupLevel = ..., /) -> None:
        from aspose.words_foss.model.markup.sdt.xmlmapping import XmlMapping
        from aspose.words_foss.model.markup.sdt import sdtcontenthelper

        if level is ...:
            markup_level = type
            sdt_type = None
        else:
            markup_level = level
            sdt_type = type
        CompositeNode.__init__(self, doc)
        self.__placeholder_name: str = None
        self.__label: int = 0
        self.__is_label_defined: bool = False
        self.__id: int = self.__unused_sdt_id
        self.__title: str = ""
        self.__is_showing_plc_hdr: bool = False
        self.__tab_index: int = 0
        self.__tag: str = ""
        self.__is_temporary: bool = False
        self.__placeholder: BuildingBlock = None
        self.__lock_content_control: bool = False
        self.__lock_contents: bool = False
        self.__contents_font: Font = None
        self.__end_character_font: Font = None
        self.__base_color: DrColor = None
        self.__theme_color: str = None
        self.__theme_shade: str = None
        self.__theme_tint: str = None
        self.__appearance: SdtAppearance = SdtAppearance(0)
        self.__web_extension_relationship: SdtWebExtensionRelationship = SdtWebExtensionRelationship(0)
        self.__level: MarkupLevel = markup_level
        self.__control_properties: SdtControlProperties = SdtEmpty()
        self.__contents_run_pr: RunPr = RunPr()
        self.__end_char_run_pr: RunPr = RunPr()
        self.__xml_mapping: XmlMapping = XmlMapping(self)
        if sdt_type is None:
            return
        self.control_properties = self.create(sdt_type, markup_level)
        self.create_placeholder_if_needed()
        sdtcontenthelper.insert_default_content(self, False)
        self.__id = doc.sdt_id_manager.get_unique_id()

    @property
    def control_properties(self) -> SdtControlProperties:
        return self.__control_properties

    @control_properties.setter
    def control_properties(self, value: SdtControlProperties) -> None:
        self.__control_properties = value

    def create(self, type: SdtType, level: MarkupLevel) -> SdtControlProperties:
        from aspose.words_foss.model.markup.sdt.sdtrepeatingsection import SdtRepeatingSection

        if not StructuredDocumentTag.is_type_allowed_for_creation(type):
            raise ArgumentException("Creation of such SdtType is not allowed.")

        if not StructuredDocumentTag.is_markup_level_allowed_for_creation(type, level):
            raise ArgumentException("Can not create such SdtType at this level.")

        if type == SdtType.Checkbox:
            return SdtCheckBox()
        if type in (SdtType.DropDownList, SdtType.ComboBox):
            control_properties = SdtDropDownList() if type == SdtType.DropDownList else SdtComboBox()
            control_properties.list_items.set_parent_sdt(self)
            return control_properties
        if type == SdtType.Date:
            return SdtDate()
        if type == SdtType.BuildingBlockGallery:
            return SdtBuildingBlockGallery()
        if type == SdtType.Group:
            return SdtGroup()
        if type == SdtType.Picture:
            return SdtPicture()
        if type == SdtType.RichText:
            return SdtText(True)
        if type == SdtType.PlainText:
            return SdtText(False)
        if type == SdtType.RepeatingSection:
            return SdtRepeatingSection()
        if type == SdtType.RepeatingSectionItem:
            return SdtRepeatingSectionItem()
        if type == SdtType.Citation:
            return SdtCitation()
        raise ArgumentOutOfRangeException("type")

    def create_placeholder_if_needed(self) -> None:
        placeholder = self.document.sdt_placeholder_manager.fetch_placeholder_by_type(self.sdt_type)
        if placeholder is not None:
            self.__placeholder = placeholder
            self.__placeholder_name = placeholder.name

            if self.__level != MarkupLevel.Row:
                self.__is_showing_plc_hdr = True

    @staticmethod
    def is_markup_level_allowed_for_creation(type: SdtType, level: MarkupLevel) -> bool:
        if level == MarkupLevel.Inline:
            result = (type != SdtType.RepeatingSection) and (type != SdtType.RepeatingSectionItem)
        elif level == MarkupLevel.Block or level == MarkupLevel.Cell:
            result = True
        elif level == MarkupLevel.Row:
            result = (
                (type == SdtType.RichText)
                or (type == SdtType.RepeatingSection)
                or (type == SdtType.RepeatingSectionItem)
                or (type == SdtType.Group)
            )
        else:
            raise ArgumentOutOfRangeException("level")

        return result

    @staticmethod
    def is_type_allowed_for_creation(type: SdtType) -> bool:
        return type in (
            SdtType.Checkbox,
            SdtType.DropDownList,
            SdtType.ComboBox,
            SdtType.Date,
            SdtType.BuildingBlockGallery,
            SdtType.Group,
            SdtType.Picture,
            SdtType.RichText,
            SdtType.PlainText,
            SdtType.RepeatingSection,
            SdtType.RepeatingSectionItem,
            SdtType.Citation,
        )

    @property
    def sdt_type(self) -> SdtType:
        return self.control_properties.type_


from inspect import getattr_static as _static

StructuredDocumentTag.__init__ = _api.keywords(_static(StructuredDocumentTag, '__init__'), False, [['doc', 'type', 'level'], ['doc', 'level']])

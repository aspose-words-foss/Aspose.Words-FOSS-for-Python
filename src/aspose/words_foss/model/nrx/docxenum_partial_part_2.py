from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text.absolutepositiontabalignment import AbsolutePositionTabAlignment
    from aspose.words_foss.model.text.absolutepositiontableaderchar import AbsolutePositionTabLeaderChar
    from aspose.words_foss.model.text.absolutepositiontabpositioningbase import AbsolutePositionTabPositioningBase
    from aspose.words_foss.model.buildingblocks.buildingblockgallery import BuildingBlockGallery
    from aspose.words_foss.model.buildingblocks.buildingblocktype import BuildingBlockType
    from aspose.words_foss.model.document.contactidentityprovider import ContactIdentityProvider
    from aspose.words_foss.model.math.mathbasejustification import MathBaseJustification
    from aspose.words_foss.model.math.mathdelimitershape import MathDelimiterShape
    from aspose.words_foss.model.math.mathfractiontype import MathFractionType
    from aspose.words_foss.model.math.mathlimitlocation import MathLimitLocation
    from aspose.words_foss.model.math.mathposition import MathPosition
    from aspose.words_foss.model.math.mathscript import MathScript
    from aspose.words_foss.model.math.mathstyle import MathStyle
    from aspose.words_foss.model.math.mathverticaljustification import MathVerticalJustification
    from aspose.words_foss.model.math.officemathjustification import OfficeMathJustification
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.markup.sdt.sdtappearance import SdtAppearance
    from aspose.words_foss.model.markup.sdt.sdtcalendartype import SdtCalendarType
    from aspose.words_foss.model.markup.sdt.sdtdatestorageformat import SdtDateStorageFormat
    from aspose.words_foss.model.markup.sdt.sdtlocktype import SdtLockType
    from aspose.words_foss.model.webextensions.enums.taskpanedockstate import TaskPaneDockState
    from aspose.words_foss.model.webextensions.enums.webextensionbindingtype import WebExtensionBindingType
    from aspose.words_foss.model.webextensions.enums.webextensionstoretype import WebExtensionStoreType
else:
    AbsolutePositionTabAlignment = _lazy_import(globals(), 'AbsolutePositionTabAlignment', 'aspose.words_foss.model.text.absolutepositiontabalignment', 'AbsolutePositionTabAlignment')
    AbsolutePositionTabLeaderChar = _lazy_import(globals(), 'AbsolutePositionTabLeaderChar', 'aspose.words_foss.model.text.absolutepositiontableaderchar', 'AbsolutePositionTabLeaderChar')
    AbsolutePositionTabPositioningBase = _lazy_import(globals(), 'AbsolutePositionTabPositioningBase', 'aspose.words_foss.model.text.absolutepositiontabpositioningbase', 'AbsolutePositionTabPositioningBase')
    BuildingBlockGallery = _lazy_import(globals(), 'BuildingBlockGallery', 'aspose.words_foss.model.buildingblocks.buildingblockgallery', 'BuildingBlockGallery')
    BuildingBlockType = _lazy_import(globals(), 'BuildingBlockType', 'aspose.words_foss.model.buildingblocks.buildingblocktype', 'BuildingBlockType')
    ContactIdentityProvider = _lazy_import(globals(), 'ContactIdentityProvider', 'aspose.words_foss.model.document.contactidentityprovider', 'ContactIdentityProvider')
    MathBaseJustification = _lazy_import(globals(), 'MathBaseJustification', 'aspose.words_foss.model.math.mathbasejustification', 'MathBaseJustification')
    MathDelimiterShape = _lazy_import(globals(), 'MathDelimiterShape', 'aspose.words_foss.model.math.mathdelimitershape', 'MathDelimiterShape')
    MathFractionType = _lazy_import(globals(), 'MathFractionType', 'aspose.words_foss.model.math.mathfractiontype', 'MathFractionType')
    MathLimitLocation = _lazy_import(globals(), 'MathLimitLocation', 'aspose.words_foss.model.math.mathlimitlocation', 'MathLimitLocation')
    MathPosition = _lazy_import(globals(), 'MathPosition', 'aspose.words_foss.model.math.mathposition', 'MathPosition')
    MathScript = _lazy_import(globals(), 'MathScript', 'aspose.words_foss.model.math.mathscript', 'MathScript')
    MathStyle = _lazy_import(globals(), 'MathStyle', 'aspose.words_foss.model.math.mathstyle', 'MathStyle')
    MathVerticalJustification = _lazy_import(globals(), 'MathVerticalJustification', 'aspose.words_foss.model.math.mathverticaljustification', 'MathVerticalJustification')
    OfficeMathJustification = _lazy_import(globals(), 'OfficeMathJustification', 'aspose.words_foss.model.math.officemathjustification', 'OfficeMathJustification')
    SdtAppearance = _lazy_import(globals(), 'SdtAppearance', 'aspose.words_foss.model.markup.sdt.sdtappearance', 'SdtAppearance')
    SdtCalendarType = _lazy_import(globals(), 'SdtCalendarType', 'aspose.words_foss.model.markup.sdt.sdtcalendartype', 'SdtCalendarType')
    SdtDateStorageFormat = _lazy_import(globals(), 'SdtDateStorageFormat', 'aspose.words_foss.model.markup.sdt.sdtdatestorageformat', 'SdtDateStorageFormat')
    SdtLockType = _lazy_import(globals(), 'SdtLockType', 'aspose.words_foss.model.markup.sdt.sdtlocktype', 'SdtLockType')
    TaskPaneDockState = _lazy_import(globals(), 'TaskPaneDockState', 'aspose.words_foss.model.webextensions.enums.taskpanedockstate', 'TaskPaneDockState')
    WebExtensionBindingType = _lazy_import(globals(), 'WebExtensionBindingType', 'aspose.words_foss.model.webextensions.enums.webextensionbindingtype', 'WebExtensionBindingType')
    WebExtensionStoreType = _lazy_import(globals(), 'WebExtensionStoreType', 'aspose.words_foss.model.webextensions.enums.webextensionstoretype', 'WebExtensionStoreType')


def absolute_position_tab_alignment_to_docx(value: AbsolutePositionTabAlignment) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__absolute_position_tab_alignment_map.get_value(int(value), "")


def absolute_position_tab_leader_char_to_docx(value: AbsolutePositionTabLeaderChar) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__absolute_position_tab_leader_char_map.get_value(int(value), "")


def absolute_position_tab_positioning_base_to_docx(value: AbsolutePositionTabPositioningBase) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__absolute_position_tab_relative_to_map.get_value(int(value), "")


def calendar_type_to_docx(value: SdtCalendarType) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__calendar_type_map.get_value(int(value), "")


def contact_identity_provider_to_docx(value: ContactIdentityProvider) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__contact_identity_provider_map.get_value(int(value), "None")


def doc_part_gallery_to_docx(value: BuildingBlockGallery) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__doc_part_gallery_map.get_value(int(value), "any")


def doc_part_type_to_docx(value: BuildingBlockType) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__doc_part_type_map.get_value(int(value), "")


def docx_to_absolute_position_tab_alignment(value: str) -> AbsolutePositionTabAlignment:
    from aspose.words_foss.model.nrx import docxenum
    return AbsolutePositionTabAlignment(docxenum.__absolute_position_tab_alignment_map.get_value(value, int(AbsolutePositionTabAlignment.Default)))


def docx_to_absolute_position_tab_leader_char(value: str) -> AbsolutePositionTabLeaderChar:
    from aspose.words_foss.model.nrx import docxenum
    return AbsolutePositionTabLeaderChar(docxenum.__absolute_position_tab_leader_char_map.get_value(value, int(AbsolutePositionTabLeaderChar.Default)))


def docx_to_absolute_position_tab_positioning_base(value: str) -> AbsolutePositionTabPositioningBase:
    from aspose.words_foss.model.nrx import docxenum
    return AbsolutePositionTabPositioningBase(docxenum.__absolute_position_tab_relative_to_map.get_value(value, int(AbsolutePositionTabPositioningBase.Default)))


def docx_to_caledar_type(value: str) -> SdtCalendarType:
    from aspose.words_foss.model.nrx import docxenum
    return SdtCalendarType(docxenum.__calendar_type_map.get_value(value, int(SdtCalendarType.None_)))


def docx_to_contact_identity_provider(value: str) -> ContactIdentityProvider:
    from aspose.words_foss.model.nrx import docxenum
    return ContactIdentityProvider(docxenum.__contact_identity_provider_map.get_value(value, int(ContactIdentityProvider.None_)))


def docx_to_doc_part_gallery(value: str) -> BuildingBlockGallery:
    from aspose.words_foss.model.nrx import docxenum
    return BuildingBlockGallery(docxenum.__doc_part_gallery_map.get_value(value, int(BuildingBlockGallery.All)))


def docx_to_doc_part_type(value: str) -> BuildingBlockType:
    from aspose.words_foss.model.nrx import docxenum
    return BuildingBlockType(docxenum.__doc_part_type_map.get_value(value, int(BuildingBlockType.None_)))


def docx_to_math_base_justification(value: str, complianceInfo: OoxmlComplianceInfo) -> MathBaseJustification:
    if value == "top":
        return MathBaseJustification.Top
    elif value == "bottom":
        if complianceInfo is not None:
            complianceInfo.mark_as_iso_transitional()
        return MathBaseJustification.Bottom
    elif value == "bot":
        return MathBaseJustification.Bottom
    elif value == "center":
        return MathBaseJustification.Center
    else:
        return MathBaseJustification.Default


def docx_to_math_delimiter_shape(value: str) -> MathDelimiterShape:
    from aspose.words_foss.model.nrx import docxenum
    return MathDelimiterShape(docxenum.__math_delimiter_shape_map.get_value(value, int(MathDelimiterShape.Default)))


def docx_to_math_fraction_type(value: str) -> MathFractionType:
    from aspose.words_foss.model.nrx import docxenum
    return MathFractionType(docxenum.__math_fraction_type_map.get_value(value, int(MathFractionType.Default)))


def docx_to_math_justification(value: str) -> OfficeMathJustification:
    from aspose.words_foss.model.nrx import docxenum
    return OfficeMathJustification(docxenum.__math_justification_map.get_value(value, int(OfficeMathJustification.Default)))


def docx_to_math_limit_location(value: str) -> MathLimitLocation:
    from aspose.words_foss.model.nrx import docxenum
    return MathLimitLocation(docxenum.__math_limit_location_map.get_value(value, int(MathLimitLocation.UnderOver)))


def docx_to_math_position_type(value: str) -> MathPosition:
    from aspose.words_foss.model.nrx import docxenum
    return MathPosition(docxenum.__math_position_map.get_value(value, int(MathPosition.Default)))


def docx_to_math_script_type(value: str) -> MathScript:
    from aspose.words_foss.model.nrx import docxenum
    return MathScript(docxenum.__math_script_map.get_value(value, int(MathScript.Default)))


def docx_to_math_style_type(value: str) -> MathStyle:
    from aspose.words_foss.model.nrx import docxenum
    return MathStyle(docxenum.__math_style_map.get_value(value, int(MathStyle.Default)))


def docx_to_math_vertical_justification_type(value: str) -> MathVerticalJustification:
    from aspose.words_foss.model.nrx import docxenum
    return MathVerticalJustification(docxenum.__math_vertical_justification_type_map.get_value(value, int(MathVerticalJustification.Bottom)))


def docx_to_sdt_appearance(value: str) -> SdtAppearance:
    from aspose.words_foss.model.nrx import docxenum
    return SdtAppearance(docxenum.__sdt_appearance_map.get_value(value, int(SdtAppearance.Default)))


def docx_to_sdt_date_storage_format(value: str) -> SdtDateStorageFormat:
    from aspose.words_foss.model.nrx import docxenum
    return SdtDateStorageFormat(docxenum.__sdt_date_storage_format_map.get_value(value, int(SdtDateStorageFormat.Default)))


def docx_to_sdt_lock_type(value: str) -> SdtLockType:
    from aspose.words_foss.model.nrx import docxenum
    return SdtLockType(docxenum.__sdt_lock_type_map.get_value(value, int(SdtLockType.Unlocked)))


def docx_to_task_pane_dock_state(value: str) -> TaskPaneDockState:
    from aspose.words_foss.model.nrx import docxenum
    return TaskPaneDockState(docxenum.__task_pane_dock_state_map.get_value(value, int(TaskPaneDockState.Right)))


def docx_to_web_extension_binding_type(value: str) -> WebExtensionBindingType:
    from aspose.words_foss.model.nrx import docxenum
    return WebExtensionBindingType(docxenum.__web_extension_binding_type_map.get_value(value, int(WebExtensionBindingType.Default)))


def docx_to_web_extension_store_type(value: str) -> WebExtensionStoreType:
    from aspose.words_foss.model.nrx import docxenum
    return WebExtensionStoreType(docxenum.__web_extension_store_type_map.get_value(value, int(WebExtensionStoreType.Default)))


def math_base_justification_to_docx(value: MathBaseJustification, isIso29500: bool) -> str:
    if value == MathBaseJustification.Top:
        return "top"
    elif value == MathBaseJustification.Bottom:
        return "bottom" if isIso29500 else "bot"
    else:
        return "center"


def math_delimiter_shape_to_docx(value: MathDelimiterShape) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__math_delimiter_shape_map.get_value(int(value), "")


def math_fraction_type_to_docx(value: MathFractionType) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__math_fraction_type_map.get_value(int(value), "")


def math_justification_to_docx(value: OfficeMathJustification) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__math_justification_map.get_value(int(value), "")


def math_limit_location_to_docx(value: MathLimitLocation) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__math_limit_location_map.get_value(int(value), "")


def math_position_type_to_docx(value: MathPosition) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__math_position_map.get_value(int(value), "")


def math_script_type_to_docx(value: MathScript) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__math_script_map.get_value(int(value), "")


def math_style_type_to_docx(value: MathStyle) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__math_style_map.get_value(int(value), "")


def math_vertical_justification_type_to_docx(value: MathVerticalJustification) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__math_vertical_justification_type_map.get_value(int(value), "")


def sdt_appearance_to_docx(value: SdtAppearance) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__sdt_appearance_map.get_value(int(value), "boundingBox")


def sdt_date_storage_format_to_docx(value: SdtDateStorageFormat) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__sdt_date_storage_format_map.get_value(int(value), "dateTime")


def sdt_lock_type_to_docx(value: SdtLockType) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__sdt_lock_type_map.get_value(int(value), "")


def task_pane_dock_state_to_docx(dockState: TaskPaneDockState) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__task_pane_dock_state_map.get_value(int(dockState), "right")


def web_extension_binding_type_to_docx(bindingType: WebExtensionBindingType) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__web_extension_binding_type_map.get_value(int(bindingType), "matrix")


def web_extension_store_type_to_docx(storeType: WebExtensionStoreType) -> str:
    from aspose.words_foss.model.nrx import docxenum
    return docxenum.__web_extension_store_type_map.get_value(int(storeType), "spcatalog")
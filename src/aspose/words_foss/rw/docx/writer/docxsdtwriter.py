from __future__ import annotations
import datetime

from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.document import warningstrings
    from aspose.foundation.base import localeconverter
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.nrx.writer.docxbuilder import DocxBuilder
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.rw.docx.writer.docxrunprwriter import DocxRunPrWriter
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.revisions.itrackablenode import ITrackableNode
    from aspose.words_foss.model.revisions.moverevisiontype import MoveRevisionType
    from aspose.words_foss.model.markup.sdt.sdtappearance import SdtAppearance
    from aspose.words_foss.model.markup.sdt.sdtcheckbox import SdtCheckBox
    from aspose.words_foss.model.markup.sdt.sdtdate import SdtDate
    from aspose.words_foss.model.markup.sdt.sdtdocpart import SdtDocPart
    from aspose.words_foss.model.markup.sdt.sdtlistitemcollection import SdtListItemCollection
    from aspose.words_foss.model.markup.sdt.sdtlocktype import SdtLockType
    from aspose.words_foss.model.markup.sdt.sdtrepeatingsection import SdtRepeatingSection
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
    from aspose.words_foss.model.markup.sdt.sdtwebextensionrelationship import SdtWebExtensionRelationship
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    localeconverter = _lazy_import(globals(), 'localeconverter', 'aspose.foundation.base', 'localeconverter')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DocxRunPrWriter = _lazy_import(globals(), 'DocxRunPrWriter', 'aspose.words_foss.rw.docx.writer.docxrunprwriter', 'DocxRunPrWriter')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    MoveRevisionType = _lazy_import(globals(), 'MoveRevisionType', 'aspose.words_foss.model.revisions.moverevisiontype', 'MoveRevisionType')
    SdtAppearance = _lazy_import(globals(), 'SdtAppearance', 'aspose.words_foss.model.markup.sdt.sdtappearance', 'SdtAppearance')
    SdtDate = _lazy_import(globals(), 'SdtDate', 'aspose.words_foss.model.markup.sdt.sdtdate', 'SdtDate')
    SdtLockType = _lazy_import(globals(), 'SdtLockType', 'aspose.words_foss.model.markup.sdt.sdtlocktype', 'SdtLockType')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')
    SdtWebExtensionRelationship = _lazy_import(globals(), 'SdtWebExtensionRelationship', 'aspose.words_foss.model.markup.sdt.sdtwebextensionrelationship', 'SdtWebExtensionRelationship')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


def get_lock_type_from_bool_lock_values(isLockContentControl: bool, isLockContents: bool) -> SdtLockType:
    if isLockContentControl and isLockContents:
        return SdtLockType.SdtAndContentLocked
    elif isLockContentControl:
        return SdtLockType.SdtLocked
    elif isLockContents:
        return SdtLockType.ContentLocked
    else:
        return SdtLockType.Unlocked


def write_checkbox(checkbox: SdtCheckBox, builder: DocxBuilder) -> None:
    builder.start_element("w14:checkbox")

    builder.write_element_with_attributes("w14:checked", "w14:val", 1 if checkbox.checked else 0)
    builder.write_element_with_attributes(
        "w14:checkedState",
        "w14:val", format(checkbox.checked_state_info.character_code & 0xFFFFFFFF, "04x"),
        "w14:font", checkbox.checked_state_info.font_name,
    )
    builder.write_element_with_attributes(
        "w14:uncheckedState",
        "w14:val", format(checkbox.unchecked_state_info.character_code & 0xFFFFFFFF, "04x"),
        "w14:font", checkbox.unchecked_state_info.font_name,
    )

    builder.end_element()


def write_color(builder: DocxBuilder, sdt: StructuredDocumentTag) -> None:
    if sdt.base_color is not None or sdt.theme_color is not None:
        builder.write_element_with_attributes(
            "w15:color",
            "w:val", (nrxxmlutil.color_to_xml(sdt.base_color) if sdt.base_color is not None else None),
            "w:themeColor", sdt.theme_color,
            "w:themeShade", sdt.theme_shade,
            "w:themeTint", sdt.theme_tint,
        )


def write_date(date: SdtDate, builder: DocxBuilder) -> None:
    builder.start_element("w:date")
    if date.full_date != datetime.datetime.min:
        builder.write_attribute("w:fullDate", formatterpal.date_time_to_xml_utc(date.full_date))

    builder.write_val("w:dateFormat", date.date_format)

    if date.lid != SdtDate.EmptyLid:
        builder.write_val("w:lid", localeconverter.locale_to_docx_tag(date.lid))

    builder.write_val("w:storeMappedDataAs", docxenum.sdt_date_storage_format_to_docx(date.store_mapped_data_as))

    # RK Work seems to always write this, even if default. So do we.
    builder.write_val("w:calendar", docxenum.calendar_type_to_docx(date.calendar_type))

    builder.end_element()


def write_doc_part(tagName: str, docPart: SdtDocPart, builder: DocxBuilder) -> None:
    builder.start_element(tagName)
    builder.write_val("w:docPartCategory", docPart.building_block_category)
    builder.write_val("w:docPartGallery", docPart.building_block_type)

    if docPart.is_unique:
        builder.write_empty_element("w:docPartUnique")

    builder.end_element()


def write_drop_down_list_base(tagName: str, li: SdtListItemCollection, builder: DocxBuilder) -> None:
    builder.start_element(tagName)
    if li.selected_value is not None:
        builder.write_attribute("w:lastValue", li.selected_value.value)
    elif stringutil.has_chars(li.last_item_value):
        builder.write_attribute("w:lastValue", li.last_item_value)

    for item_idx in range(li.count):
        builder.start_element("w:listItem")

        item = li[item_idx]

        builder.write_attribute_string("w:value", item.value)

        # WORDSNET-4693 OOXML Spec says that if displayText is omitted, it is equal to w:val,
        # so we used to skip writing of displayText in case if item.DisplayText == item.Value
        #  But Word does not allow editing of such combo/listboxes. So we now always write displayText.
        builder.write_attribute("w:displayText", item.display_text)

        builder.end_element()

    builder.end_element()


def write_end(sdt: StructuredDocumentTag, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    revision_id = write_revision_start(sdt, writer)

    builder.end_element()  # w:sdtContent
    builder.end_element()  # w:sdt

    write_revision_end(sdt, builder, revision_id)


def write_optional_data_binding(builder: DocxBuilder, sdt: StructuredDocumentTag, compliance: OoxmlComplianceCore) -> None:
    if not sdt.xml_mapping.is_empty:
        if sdt.xml_mapping.is_docx_15_extension:
            if compliance != OoxmlComplianceCore.Ecma376:
                builder.start_element("w15:dataBinding")
            else:
                builder.warn(WarningType.DataLoss, warningstrings.Ecma376NotSupportedXmlMapping)
                return
        else:
            builder.start_element("w:dataBinding")

        builder.write_attribute("w:prefixMappings", sdt.xml_mapping.prefix_mappings)
        builder.write_attribute("w:xpath", sdt.xml_mapping.x_path)
        builder.write_attribute("w:storeItemID", sdt.xml_mapping.store_item_id)
        builder.write_attribute("w16sdtdh:storeItemChecksum", sdt.xml_mapping.store_item_checksum)
        builder.end_element()


def write_optional_placeholder(builder: DocxBuilder, sdt: StructuredDocumentTag) -> None:
    if sdt.placeholder is not None and stringutil.has_chars(sdt.placeholder_name):
        builder.start_element("w:placeholder")
        builder.write_val("w:docPart", sdt.placeholder_name)
        builder.end_element()


def write_revision_end(sdt: ITrackableNode, builder: DocxBuilder, id: int) -> None:
    edit_revision = sdt.insert_revision if sdt.insert_revision is not None else sdt.delete_revision
    if edit_revision is not None:
        builder.write_sdt_revision_end(edit_revision, id)
        return

    move_revision = sdt.move_from_revision if sdt.move_from_revision is not None else sdt.move_to_revision
    if move_revision is not None and move_revision.type_ != MoveRevisionType.None_:
        builder.write_sdt_revision_end(move_revision, id)


def write_revision_start(sdt: ITrackableNode, writer: DocxDocumentWriterBase) -> int:
    builder = writer.current_builder

    edit_revision = sdt.insert_revision if sdt.insert_revision is not None else sdt.delete_revision
    if edit_revision is not None:
        revision_id = writer.get_next_annotation_id()
        builder.write_sdt_revision_start(edit_revision, revision_id)
        return revision_id

    move_revision = sdt.move_from_revision if sdt.move_from_revision is not None else sdt.move_to_revision
    if move_revision is not None and move_revision.type_ != MoveRevisionType.None_:
        revision_id = writer.get_next_annotation_id()
        builder.write_sdt_revision_start(move_revision, revision_id)
        return revision_id

    return -1


def write_sdt_control_properties(builder: DocxBuilder, sdt: StructuredDocumentTag, isIso29500Up: bool) -> None:
    sdt_control_properties = sdt.control_properties
    kind = sdt_control_properties.type_

    if kind == SdtType.Bibliography:
        builder.write_empty_element("w:bibliography")
    elif kind == SdtType.Citation:
        builder.write_empty_element("w:citation")
    elif kind == SdtType.Equation:
        builder.write_empty_element("w:equation")
    elif kind == SdtType.DropDownList or kind == SdtType.ComboBox:
        write_drop_down_list_base(
            "w:dropDownList" if kind == SdtType.DropDownList else "w:comboBox",
            sdt_control_properties.list_items,
            builder,
        )
    elif kind == SdtType.Date:
        write_date(sdt_control_properties, builder)
    elif kind == SdtType.BuildingBlockGallery:
        write_doc_part("w:docPartList", sdt_control_properties, builder)
    elif kind == SdtType.DocPartObj:
        write_doc_part("w:docPartObj", sdt_control_properties, builder)
    elif kind == SdtType.Group:
        builder.write_empty_element("w:group")
    elif kind == SdtType.Picture:
        builder.write_empty_element("w:picture")
    elif kind == SdtType.RichText or kind == SdtType.PlainText:
        text = sdt_control_properties
        write_text(builder, text.type_ == SdtType.RichText, text.is_multiline)
    elif kind == SdtType.Checkbox:
        write_checkbox(sdt_control_properties, builder)
    elif kind == SdtType.RepeatingSection:
        # Do not write DOCX extensions elements if OoxmlCompliance.Ecma376_2006 is specified.
        if sdt.control_properties.type_ == SdtType.RepeatingSection and isIso29500Up:
            write_sdt_repeating_section(sdt.control_properties, builder)
    elif kind == SdtType.RepeatingSectionItem:
        # Do not write DOCX extensions elements if OoxmlCompliance.Ecma376_2006 is specified.
        if isIso29500Up:
            builder.write_empty_element("w15:repeatingSectionItem")
    elif kind == SdtType.EntityPicker:
        # Do not write DOCX extensions elements if OoxmlCompliance.Ecma376_2006 is specified.
        if isIso29500Up:
            builder.write_empty_element("w14:entityPicker")
    elif kind == SdtType.None_:
        # Do not write anything. sdt type unspecified.
        pass
    else:
        raise InvalidOperationException("Please report exception.")


def write_sdt_end_pr(sdt: StructuredDocumentTag, writer: DocxDocumentWriterBase) -> None:
    if sdt.end_character_run_pr.count != 0:
        builder = writer.current_builder
        builder.start_element("w:sdtEndPr")
        DocxRunPrWriter.instance().write_for_nodes(sdt.end_character_run_pr, None, False, writer)
        builder.end_element()


def write_sdt_pr(sdt: StructuredDocumentTag, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder
    is_iso29500_up = (writer.compliance != OoxmlComplianceCore.Ecma376)

    builder.start_element("w:sdtPr")

    if sdt.contents_run_pr.count != 0:
        DocxRunPrWriter.instance().write_for_nodes(sdt.contents_run_pr, None, False, writer)

    builder.write_val("w:alias", sdt.title)
    builder.write_val("w:tag", sdt.tag)
    builder.write_val("w:id", sdt.id)

    lock_type = get_lock_type_from_bool_lock_values(sdt.lock_content_control, sdt.lock_contents)
    if lock_type != SdtLockType.Unlocked:
        builder.write_val("w:lock", docxenum.sdt_lock_type_to_docx(lock_type))

    write_optional_placeholder(builder, sdt)

    force_showing_placeholder = (sdt.sdt_type == SdtType.PlainText) and writer.save_info.ForceShowingPlaceholder.contains(sdt)
    if sdt.is_showing_placeholder_text or force_showing_placeholder:
        builder.write_empty_element("w:showingPlcHdr")

    write_optional_data_binding(builder, sdt, writer.compliance)

    write_sdt_control_properties(builder, sdt, is_iso29500_up)

    if sdt.is_label_defined:
        builder.write_val("w:label", sdt.label)

    if sdt.tab_index != 0:
        builder.write_val("tabIndex", sdt.tab_index)

    if sdt.is_temporary:
        builder.write_empty_element("w:temporary")

    if is_iso29500_up:
        write_color(builder, sdt)

        if sdt.appearance != SdtAppearance.Default:
            builder.write_element_with_attributes(
                "w15:appearance",
                "w15:val", docxenum.sdt_appearance_to_docx(sdt.appearance),
            )

        write_web_extension_relationship(sdt, builder)

    builder.end_element()


def write_sdt_repeating_section(sdtRepeatingSection: SdtRepeatingSection, builder: DocxBuilder) -> None:
    builder.start_element("w15:repeatingSection")

    builder.write_element_with_attributes("w15:sectionTitle", "w:val", sdtRepeatingSection.section_title)
    if sdtRepeatingSection.do_not_allow_insert_delete_section:
        builder.write_element_with_attributes("w15:doNotAllowInsertDeleteSection", "w:val", 1)

    builder.end_element()


def write_start(sdt: StructuredDocumentTag, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    revision_id = write_revision_start(sdt, writer)

    builder.start_element("w:sdt")

    write_sdt_pr(sdt, writer)
    write_sdt_end_pr(sdt, writer)

    builder.start_element("w:sdtContent")

    write_revision_end(sdt, builder, revision_id)


def write_text(builder: DocxBuilder, isRichtext: bool, isMultiline: bool) -> None:
    builder.start_element("w:richText" if isRichtext else "w:text")
    builder.write_attribute_if_true("w:multiLine", isMultiline)
    builder.end_element()


def write_web_extension_relationship(sdt: StructuredDocumentTag, builder: DocxBuilder) -> None:
    relationship = sdt.web_extension_relationship
    if relationship == SdtWebExtensionRelationship.CreatedByWebExtension:
        builder.write_empty_element("w15:webExtensionCreated")
    elif relationship == SdtWebExtensionRelationship.LinkedToWebExtension:
        builder.write_empty_element("w15:webExtensionLinked")
    elif relationship == SdtWebExtensionRelationship.None_:
        pass
    else:
        raise InvalidOperationException(f"Unexpected WebExtensionRelationship value {relationship.name}.")
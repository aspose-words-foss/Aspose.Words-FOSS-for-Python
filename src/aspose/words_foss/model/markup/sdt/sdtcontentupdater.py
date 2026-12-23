from __future__ import annotations
import datetime

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import localeconverter
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import systempal
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper import insert_content
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper import replace_content_with_placeholder
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper import set_display_text
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper import update_checkbox_content
    from aspose.words_foss.model.markup.sdt.sdttype import SdtType
    from aspose.words_foss.model.document.wordutil import format_date_time
else:
    localeconverter = _lazy_import(globals(), 'localeconverter', 'aspose.foundation.base', 'localeconverter')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    systempal = _lazy_import(globals(), 'systempal', 'aspose.foundation.common', 'systempal')
    insert_content = _lazy_import(globals(), 'insert_content', 'aspose.words_foss.model.markup.sdt.sdtcontenthelper', 'insert_content')
    replace_content_with_placeholder = _lazy_import(globals(), 'replace_content_with_placeholder', 'aspose.words_foss.model.markup.sdt.sdtcontenthelper', 'replace_content_with_placeholder')
    set_display_text = _lazy_import(globals(), 'set_display_text', 'aspose.words_foss.model.markup.sdt.sdtcontenthelper', 'set_display_text')
    update_checkbox_content = _lazy_import(globals(), 'update_checkbox_content', 'aspose.words_foss.model.markup.sdt.sdtcontenthelper', 'update_checkbox_content')
    SdtType = _lazy_import(globals(), 'SdtType', 'aspose.words_foss.model.markup.sdt.sdttype', 'SdtType')
    format_date_time = _lazy_import(globals(), 'format_date_time', 'aspose.words_foss.model.document.wordutil', 'format_date_time')


def update_date_from_full_date(sdt: StructuredDocumentTag) -> None:
    if not sdt.control_properties.need_to_update_content:
        return

    field_update_culture_name = localeconverter.locale_to_docx_tag(sdt.date_display_locale)
    need_set_location = stringutil.has_chars(field_update_culture_name)

    try:
        if need_set_location:
            systempal.save_culture()
            systempal.set_culture(field_update_culture_name)

        if sdt.full_date != datetime.datetime.min:
            result = format_date_time(sdt.full_date, sdt.date_display_format, sdt.date_display_locale)
            set_display_text(sdt, result)
        else:
            replace_content_with_placeholder(sdt)
    finally:
        if need_set_location:
            systempal.restore_culture()


def update_non_bound_data_content(sdt: StructuredDocumentTag) -> None:
    if not sdt.xml_mapping.is_empty or (sdt.document.node_type == NodeType.GlossaryDocument):
        return

    sdt_type = sdt.sdt_type
    if sdt_type == SdtType.Date:
        update_date_from_full_date(sdt)
    elif sdt_type in (SdtType.DropDownList, SdtType.ComboBox):
        update_selected_item_content(sdt)
    elif sdt_type == SdtType.Checkbox:
        update_checkbox_content(sdt)
    else:
        # Do nothing.
        pass


def update_selected_item_content(sdt: StructuredDocumentTag) -> None:
    items = sdt.list_items
    if items.selected_value is not None:
        sdt.is_showing_placeholder_text = False
        insert_content(sdt, Run(sdt.fetch_document(), items.selected_value.display_text), True)
from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fieldfakeresultrunprprovider import FieldFakeResultRunPrProvider
    from aspose.words_foss.model.fields.fieldtexthelper import FieldTextHelper
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    FieldFakeResultRunPrProvider = _lazy_import(globals(), 'FieldFakeResultRunPrProvider', 'aspose.words_foss.model.fields.fieldfakeresultrunprprovider', 'FieldFakeResultRunPrProvider')
    FieldTextHelper = _lazy_import(globals(), 'FieldTextHelper', 'aspose.words_foss.model.fields.fieldtexthelper', 'FieldTextHelper')


class FieldFormDropDown(Field):
    def get_fake_result(self) -> NodeRange:
        # MF There is no way to get layout options here.
        # The one defined at the document level could be overridden by layout (e.g. in tests)
        # So this code assumes that layout will not invoke it if IsDontWrapDropDownFormFields is True.

        # No form field - no result.
        form_field = self.start.form_field
        if form_field is None:
            return None

        document = self.fetch_document()
        provider = FieldFakeResultRunPrProvider(self)
        is_rtl_embedding = False  # Be consistent with FieldFakeResultAppender.

        # FORMDROPDOWN items are always single-line.
        return FieldTextHelper.get_single_line_text_run_range_bidi_aware(form_field.result, document, provider, is_rtl_embedding)
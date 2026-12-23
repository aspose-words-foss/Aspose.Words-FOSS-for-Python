from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.transitional.barcodeparameters import BarcodeParameters
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.fields.fields.transitional import fieldbarcodeutil
else:
    BarcodeParameters = _lazy_import(globals(), 'BarcodeParameters', 'aspose.words_foss.model.fields.fields.transitional.barcodeparameters', 'BarcodeParameters')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    fieldbarcodeutil = _lazy_import(globals(), 'fieldbarcodeutil', 'aspose.words_foss.model.fields.fields.transitional', 'fieldbarcodeutil')


class FieldBarcode(Field, IFieldCodeTokenInfoProvider):
    __postal_address_argument_index: int = 0
    __is_bookmark_switch: str = "\\b"
    __facing_identification_mark_switch: str = "\\f"
    __is_us_postal_address_switch: str = "\\u"

    @property
    def facing_identification_mark(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__facing_identification_mark_switch)

    @facing_identification_mark.setter
    def facing_identification_mark(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__facing_identification_mark_switch, value)

    def get_barcode_parameters(self) -> BarcodeParameters:
        parameters = BarcodeParameters()
        parameters.postal_address = self.postal_address
        parameters.is_bookmark = self.is_bookmark
        parameters.facing_identification_mark = self.facing_identification_mark
        parameters.is_us_postal_address = self.is_us_postal_address
        return parameters

    def get_fake_result(self) -> NodeRange:
        return fieldbarcodeutil.get_fake_result(self.type_, self.fetch_document(), self.get_barcode_parameters())

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName == self.__is_bookmark_switch or switchName == self.__is_us_postal_address_switch:
            return FieldSwitchType.Flag
        if switchName == self.__facing_identification_mark_switch:
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @property
    def is_bookmark(self) -> bool:
        return self.field_code_cache.has_switch(self.__is_bookmark_switch)

    @is_bookmark.setter
    def is_bookmark(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__is_bookmark_switch, value)

    @property
    def is_us_postal_address(self) -> bool:
        return self.field_code_cache.has_switch(self.__is_us_postal_address_switch)

    @is_us_postal_address.setter
    def is_us_postal_address(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__is_us_postal_address_switch, value)

    @property
    def postal_address(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.__postal_address_argument_index)

    @postal_address.setter
    def postal_address(self, value: str) -> None:
        self.field_code_cache.set_argument(self.__postal_address_argument_index, value)
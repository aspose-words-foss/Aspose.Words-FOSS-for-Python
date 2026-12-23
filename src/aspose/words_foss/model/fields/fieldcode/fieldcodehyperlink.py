from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import uriutil
    from aspose.foundation.base.uri import URI
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.fields.nodes.fieldbundle import FieldBundle
    from aspose.words_foss.model.fields.fieldcode.fieldcode import FieldCode
    from aspose.words_foss.model.fields.fieldcode.fieldcodeupdater import encode_argument
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldhyperlink import FieldHyperlink
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.document.wordutil import encode_ms_word_uri
else:
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    URI = _lazy_import(globals(), 'URI', 'aspose.foundation.base.uri', 'URI')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    FieldCode = _lazy_import(globals(), 'FieldCode', 'aspose.words_foss.model.fields.fieldcode.fieldcode', 'FieldCode')
    encode_argument = _lazy_import(globals(), 'encode_argument', 'aspose.words_foss.model.fields.fieldcode.fieldcodeupdater', 'encode_argument')
    FieldHyperlink = _lazy_import(globals(), 'FieldHyperlink', 'aspose.words_foss.model.fields.fields.linksandreferences.fieldhyperlink', 'FieldHyperlink')
    encode_ms_word_uri = _lazy_import(globals(), 'encode_ms_word_uri', 'aspose.words_foss.model.document.wordutil', 'encode_ms_word_uri')


class FieldCodeHyperlink:
    __blank_target: str = "_blank"

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, address: str, subAddress: str, screenTip: str, target: str, docLocation: str, noHistory: bool, /) -> None: ...
    def __init__(self, address: str = ..., subAddress: str = ..., screenTip: str = ..., target: str = ..., docLocation: str = ..., noHistory: bool = ..., /) -> None:
        self.__address: str = ""
        self.__sub_address: str = ""
        self.__screen_tip: str = ""
        self.__target: str = ""
        self.__doc_location: str = ""
        self.__no_history: bool = False
        if address is ...:
            return
        self.address = address.replace('"', "%22")
        self.sub_address = subAddress
        self.screen_tip = screenTip
        self.target = target
        self.doc_location = docLocation
        self.no_history = noHistory

    @property
    def address(self) -> str:
        return self.__address

    @address.setter
    def address(self, value: str) -> None:
        self.__address = "" if value is None else value

    @staticmethod
    def append_switch(fieldCode: StringBuilder, switchName: str, switchValue: str) -> None:
        if not switchValue:
            return
        fieldCode.append_format("{0} {1} ", switchName, encode_argument(switchValue, True))

    @property
    def doc_location(self) -> str:
        return self.__doc_location

    @doc_location.setter
    def doc_location(self, value: str) -> None:
        self.__doc_location = "" if value is None else value

    @property
    def h_ref(self) -> URI:
        return URI(self.address, self.sub_address)

    @property
    def no_history(self) -> bool:
        return self.__no_history

    @no_history.setter
    def no_history(self, value: bool) -> None:
        self.__no_history = value

    def normalize_address_and_sub_address(self) -> None:
        if not self.address:
            return
        if "#" not in self.address:
            return
        self.sub_address = uriutil.get_sub_address(self.address)
        self.address = uriutil.get_address(self.address)

    @overload
    @staticmethod
    def parse(fieldCode: str, /) -> FieldCodeHyperlink: ...
    @overload
    @staticmethod
    def parse(fieldBundle: FieldBundle, /) -> FieldCodeHyperlink: ...
    @staticmethod
    def parse(fieldCode: str | FieldBundle, /) -> FieldCodeHyperlink:
        result = FieldCodeHyperlink()
        if isinstance(fieldCode, str):
            parser = FieldCode(fieldCode, FieldHyperlink())
            result.address = parser.get_argument_as_string(FieldHyperlink.AddressArgumentIndex, True, True)
            result.sub_address = parser.get_switch_argument_as_string(FieldHyperlink.SubAddressSwitch, True)
            if parser.has_switch(FieldHyperlink.OpenInNewWindowSwitch):
                result.target = FieldCodeHyperlink.__blank_target
            result.screen_tip = parser.get_switch_argument_as_string(FieldHyperlink.ScreenTipSwitch, True)
            result.target = parser.get_switch_argument_as_string(FieldHyperlink.TargetSwitch, True)
            result.doc_location = parser.get_switch_argument_as_string(FieldHyperlink.DocLocationSwitch, True)
            result.no_history = parser.has_switch(FieldHyperlink.NoHistorySwitch)
            return result
        field: FieldHyperlink = fieldCode.get_field()
        result.address = field.address
        result.sub_address = field.sub_address
        if field.open_in_new_window:
            result.target = FieldCodeHyperlink.__blank_target
        result.screen_tip = field.screen_tip
        result.target = field.target
        result.doc_location = field.doc_location
        result.no_history = field.no_history
        return result

    @property
    def screen_tip(self) -> str:
        return self.__screen_tip

    @screen_tip.setter
    def screen_tip(self, value: str) -> None:
        self.__screen_tip = "" if value is None else value

    @property
    def sub_address(self) -> str:
        return self.__sub_address

    @sub_address.setter
    def sub_address(self, value: str) -> None:
        self.__sub_address = "" if value is None else value

    @property
    def target(self) -> str:
        return self.__target

    @target.setter
    def target(self, value: str) -> None:
        self.__target = "" if value is None else value

    def to_field_code_string(self) -> str:
        field_code = StringBuilder()
        field_code.append(" HYPERLINK ")
        if self.address:
            field_code.append_format("{0} ", encode_ms_word_uri(self.address))
        FieldCodeHyperlink.append_switch(field_code, FieldHyperlink.SubAddressSwitch, self.sub_address)
        FieldCodeHyperlink.append_switch(field_code, FieldHyperlink.ScreenTipSwitch, self.screen_tip)
        FieldCodeHyperlink.append_switch(field_code, FieldHyperlink.TargetSwitch, self.target)
        FieldCodeHyperlink.append_switch(field_code, FieldHyperlink.DocLocationSwitch, self.doc_location)
        if self.no_history:
            field_code.append_format(" {0} ", FieldHyperlink.NoHistorySwitch)
        return field_code.to_string()
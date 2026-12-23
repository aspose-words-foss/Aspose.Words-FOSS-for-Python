from __future__ import annotations


from aspose.words_foss.model.formatting.attrcollectionextension import clone
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.formatting.fontattr import Istd
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss.model.fields.format.resultformat.ifieldresultformatapplier import IFieldResultFormatApplier
from aspose.words_foss.model.fields.format.resultformat.ifieldresultformatprovider import IFieldResultFormatProvider
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.base.uri import URI
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactiondonothing import FieldUpdateActionDoNothing
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.text.runpr import RunPr
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    URI = _lazy_import(globals(), 'URI', 'aspose.foundation.base.uri', 'URI')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    FieldUpdateActionDoNothing = _lazy_import(globals(), 'FieldUpdateActionDoNothing', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactiondonothing', 'FieldUpdateActionDoNothing')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')


class FieldHyperlink(Field, IFieldCodeTokenInfoProvider, IFieldResultFormatProvider):

    class HyperlinkStyleFormatApplier(IFieldResultFormatApplier):
        # Assigned right after the class body, as the C# static readonly initializer does.
        Instance: FieldHyperlink.HyperlinkStyleFormatApplier = None

        def __init__(self) -> None:
            pass

        def apply_format(self, result: NodeRange) -> None:
            for node in result:
                if not isinstance(node, Inline):
                    continue

                node.font.clear_formatting()
                node.font.style_identifier = StyleIdentifier.Hyperlink

    HyperlinkStyleFormatApplier.Instance = HyperlinkStyleFormatApplier()

    class RetainingFormatApplier(IFieldResultFormatApplier):

        def __init__(self, runPr: RunPr) -> None:
            self.__run_pr: RunPr = runPr

        def apply_format(self, result: NodeRange) -> None:
            if self.__run_pr is None:
                return

            for node in result:
                if not isinstance(node, Inline):
                    continue

                node.run_pr = clone(self.__run_pr)

        @staticmethod
        def get_format_applier(field: Field) -> FieldHyperlink.RetainingFormatApplier:
            result_range = field.get_field_result_range()
            run_pr = None
            for node in result_range:
                if not isinstance(node, Inline):
                    continue

                run_pr = node.run_pr

            return FieldHyperlink.RetainingFormatApplier(run_pr)

    AddressArgumentIndex: int = 0
    SubAddressSwitch: str = "\\l"
    IsImageMapSwitch: str = "\\m"
    OpenInNewWindowSwitch: str = "\\n"
    ScreenTipSwitch: str = "\\o"
    TargetSwitch: str = "\\t"
    NoHistorySwitch: str = "\\h"
    DocLocationSwitch: str = "\\s"

    @property
    def address(self) -> str:
        return self.field_code_cache.get_argument_as_string(FieldHyperlink.AddressArgumentIndex)

    @address.setter
    def address(self, value: str) -> None:
        self.field_code_cache.set_argument(FieldHyperlink.AddressArgumentIndex, value)

    def before_unlink(self) -> None:
        result_range = self.get_field_result_range()
        for node in result_range:
            if isinstance(node, Inline) and node.font.style_identifier == StyleIdentifier.Hyperlink:
                node.run_pr.remove(Istd)

    @property
    def doc_location(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(FieldHyperlink.DocLocationSwitch)

    @doc_location.setter
    def doc_location(self, value: str) -> None:
        self.field_code_cache.set_switch(FieldHyperlink.DocLocationSwitch, value)

    def get_address_scheme_aware(self) -> str:
        return FieldHyperlink.trim_address_scheme(self.address, "url")

    def get_format_applier(self) -> IFieldResultFormatApplier:
        # Retain original formatting from last inline node, when the field result is changed through the Field.Result property.
        # Mimic MS Word "Edit Hyperlink" dialog behaviour.
        if self.is_direct_result_update:
            return FieldHyperlink.RetainingFormatApplier.get_format_applier(self)

        # Otherwise, apply Hyperlink style.
        return FieldHyperlink.HyperlinkStyleFormatApplier.Instance

    def get_hyperlink_text(self) -> str:
        address = self.get_address_scheme_aware()
        sub_address = self.sub_address

        if stringutil.has_chars(address) and stringutil.has_chars(sub_address):
            return f"{address} - {sub_address}"

        if stringutil.has_chars(address):
            return address

        if stringutil.has_chars(sub_address):
            return sub_address

        return None

    def get_source_node(self) -> Inline:
        return None

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName in (
            FieldHyperlink.IsImageMapSwitch,
            FieldHyperlink.OpenInNewWindowSwitch,
            FieldHyperlink.NoHistorySwitch,
        ):
            return FieldSwitchType.Flag

        if switchName in (
            FieldHyperlink.SubAddressSwitch,
            FieldHyperlink.ScreenTipSwitch,
            FieldHyperlink.TargetSwitch,
            FieldHyperlink.DocLocationSwitch,
        ):
            return FieldSwitchType.HasArgument

        return FieldSwitchType.Unknown

    @property
    def h_ref(self) -> URI:
        return URI(self.get_address_scheme_aware(), self.sub_address)

    @property
    def is_direct_result_update(self) -> bool:
        return self.update_context is None

    @property
    def is_error_result(self) -> bool:
        return self.result.startswith("Error!")

    @property
    def is_image_map(self) -> bool:
        return self.field_code_cache.has_switch(FieldHyperlink.IsImageMapSwitch)

    @is_image_map.setter
    def is_image_map(self, value: bool) -> None:
        self.field_code_cache.set_switch(FieldHyperlink.IsImageMapSwitch, value)

    def need_store_old_result_nodes(self) -> bool:
        return self.is_direct_result_update or super().need_store_old_result_nodes()

    @property
    def no_history(self) -> bool:
        return self.field_code_cache.has_switch(FieldHyperlink.NoHistorySwitch)

    @no_history.setter
    def no_history(self, value: bool) -> None:
        self.field_code_cache.set_switch(FieldHyperlink.NoHistorySwitch, value)

    @property
    def open_in_new_window(self) -> bool:
        return self.field_code_cache.has_switch(FieldHyperlink.OpenInNewWindowSwitch)

    @open_in_new_window.setter
    def open_in_new_window(self, value: bool) -> None:
        self.field_code_cache.set_switch(FieldHyperlink.OpenInNewWindowSwitch, value)

    @property
    def screen_tip(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(FieldHyperlink.ScreenTipSwitch)

    @screen_tip.setter
    def screen_tip(self, value: str) -> None:
        self.field_code_cache.set_switch(FieldHyperlink.ScreenTipSwitch, value)

    @property
    def sub_address(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(FieldHyperlink.SubAddressSwitch)

    @sub_address.setter
    def sub_address(self, value: str) -> None:
        self.field_code_cache.set_switch(FieldHyperlink.SubAddressSwitch, value)

    @property
    def target(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(FieldHyperlink.TargetSwitch)

    @target.setter
    def target(self, value: str) -> None:
        self.field_code_cache.set_switch(FieldHyperlink.TargetSwitch, value)

    @staticmethod
    def trim_address_scheme(address: str, scheme: str) -> str:
        if address is None or address == "":
            return address

        if not address.startswith(scheme + ":"):
            return address

        return address[len(scheme) + 1:]

    def update_core(self) -> FieldUpdateAction:
        if self.has_result and not self.is_error_result:
            return FieldUpdateActionDoNothing(self)

        title = self.get_hyperlink_text()
        if title is not None:
            return FieldUpdateActionApplyResult(self, title)

        return FieldUpdateActionInsertErrorMessage(self, "Error! Hyperlink reference not valid.")
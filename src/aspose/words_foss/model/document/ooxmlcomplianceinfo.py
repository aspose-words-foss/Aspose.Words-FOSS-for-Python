from __future__ import annotations

import copy
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.model.saving.ooxmlsaveoptions import OoxmlSaveOptions
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document


class OoxmlComplianceInfo:
    def __init__(self) -> None:
        self.__compliance: OoxmlComplianceCore = OoxmlComplianceCore.Ecma376
        self.__is_drawing_extensions: bool = False
        self.__ms_word_extensions_version: MsWordVersionCore = MsWordVersionCore(0)
        self.__is_odt_former_text_wrapping: bool = False

    def clone(self) -> OoxmlComplianceInfo:
        return copy.copy(self)

    @property
    def compatible_compliance(self) -> OoxmlComplianceCore:
        return self.__compliance

    @property
    def compliance(self) -> OoxmlComplianceCore:
        return self.__compliance

    @compliance.setter
    def compliance(self, value: OoxmlComplianceCore) -> None:
        self.__compliance = value

    @staticmethod
    def get_compliance(cInfo: OoxmlComplianceInfo, options: OoxmlSaveOptions) -> OoxmlComplianceCore:
        # Note! ISO Strict format may be returned only if it is set in the options until the support of
        # ISO Strict is finished.
        if options is None:
            return OoxmlComplianceCore.Ecma376 if cInfo is None else cInfo.compatible_compliance
        result = (
            options.compliance_core
            if (options.user_set_compliance or cInfo is None)
            else cInfo.compatible_compliance
        )
        if cInfo is not None:
            # DD: It seems having these elements in the model, we always have to write transitional namespaces,
            # otherwise MS Word fails to open such files. Extra research required.
            # TODO: need to think what to do when user wants to save as ECMA386
            if ((cInfo.is_drawing_extensions or cInfo.is_docx_extensions)
                    and result < OoxmlComplianceCore.IsoTransitional):
                result = OoxmlComplianceCore.IsoTransitional
        return result

    @property
    def is_docx_extensions(self) -> bool:
        return self.__ms_word_extensions_version >= MsWordVersionCore.Word2010

    @is_docx_extensions.setter
    def is_docx_extensions(self, value: bool) -> None:
        if value:
            if self.__ms_word_extensions_version < MsWordVersionCore.Word2010:
                self.__ms_word_extensions_version = MsWordVersionCore.Word2010
            self.mark_as_iso_transitional()  # at least iso29500 transitional level
        else:
            if self.__ms_word_extensions_version >= MsWordVersionCore.Word2010:
                self.__ms_word_extensions_version = MsWordVersionCore.Word2007

    @property
    def is_drawing_extensions(self) -> bool:
        return self.__is_drawing_extensions

    @is_drawing_extensions.setter
    def is_drawing_extensions(self, value: bool) -> None:
        self.__is_drawing_extensions = value
        if self.__is_drawing_extensions:
            self.mark_as_iso_transitional()  # at least iso29500 transitional level

    @property
    def is_ecma_376(self) -> bool:
        return self.__compliance == OoxmlComplianceCore.Ecma376

    @property
    def is_iso_strict(self) -> bool:
        return self.__compliance == OoxmlComplianceCore.IsoStrict

    @property
    def is_iso_transitional(self) -> bool:
        return self.__compliance == OoxmlComplianceCore.IsoTransitional

    @property
    def is_odt_former_text_wrapping(self) -> bool:
        return self.__is_odt_former_text_wrapping

    @is_odt_former_text_wrapping.setter
    def is_odt_former_text_wrapping(self, value: bool) -> None:
        self.__is_odt_former_text_wrapping = value

    @staticmethod
    def mark_as_has_docx_extensions(document: "Document") -> None:
        if document.compliance_info is None:
            document.compliance_info = OoxmlComplianceInfo()
        document.compliance_info.is_docx_extensions = True

    @overload
    @staticmethod
    def mark_as_has_docx_extensions_of(document: "Document", version: MsWordVersionCore, /) -> None: ...

    @overload
    @staticmethod
    def mark_as_has_docx_extensions_of(self, version: MsWordVersionCore, /) -> None: ...

    # No @staticmethod on this implementation: as a plain def, x.mark_as_has_docx_extensions_of(version)
    # receives the instance as document, and OoxmlComplianceInfo.mark_as_has_docx_extensions_of(document, version)
    # receives the document; isinstance tells them apart.
    def mark_as_has_docx_extensions_of(document: "Document | MsWordVersionCore", version: MsWordVersionCore = ..., /) -> None:
        if isinstance(document, OoxmlComplianceInfo):
            info = document
            if info.__ms_word_extensions_version >= version:
                return
            info.__ms_word_extensions_version = version
            if info.is_docx_extensions:
                info.mark_as_iso_transitional()
        else:
            if document.compliance_info is None:
                document.compliance_info = OoxmlComplianceInfo()
            document.compliance_info.mark_as_has_docx_extensions_of(version)

    @staticmethod
    def mark_as_has_drawing_extensions(document: "Document") -> None:
        if document.compliance_info is None:
            document.compliance_info = OoxmlComplianceInfo()
        document.compliance_info.is_drawing_extensions = True

    def mark_as_iso_strict(self) -> None:
        # We can set IsoStrict if we have not yet determined higher version.
        if self.__compliance < OoxmlComplianceCore.IsoStrict:
            self.__compliance = OoxmlComplianceCore.IsoStrict

    def mark_as_iso_transitional(self) -> None:
        # We can set isoTransitional if we have not yet determined isoStrict.
        if self.__compliance < OoxmlComplianceCore.IsoTransitional:
            self.__compliance = OoxmlComplianceCore.IsoTransitional

    @property
    def ms_word_extensions_version(self) -> MsWordVersionCore:
        return self.__ms_word_extensions_version

    @staticmethod
    def ms_word_version_from_compatibility_mode(compatibilityModeValue: str) -> MsWordVersionCore:
        version = formatterpal.xml_to_int(compatibilityModeValue)
        if version in (11, 12, 14, 15):
            # 11: least version of MSW known to produce DOCX (seen in customer docs);
            # 15: latest version of MSW known to date.
            result = MsWordVersionCore(version)
        else:
            # Unknown versions are reported as unspecified.
            result = MsWordVersionCore.Unspecified
        return result
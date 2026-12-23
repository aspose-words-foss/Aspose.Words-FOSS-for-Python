from __future__ import annotations

import uuid
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.foundation.base import stringutil
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import FormatException
    from dotnet.exceptions import NotSupportedException
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    FormatException = _lazy_import(globals(), 'FormatException', 'dotnet.exceptions', 'FormatException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')

if TYPE_CHECKING:
    from aspose.words_foss.model.digitalsignatures.digitalsignature import DigitalSignature
    from aspose.words_foss.model.drawing.shape import Shape


def _parse_guid(text: str) -> uuid.UUID:
    """new Guid(text), with the .NET 10 message for text that is no Guid."""
    if text is None:
        raise ArgumentNullException("g")
    try:
        return uuid.UUID(str(text))
    except ValueError:
        raise FormatException("Unrecognized Guid format.") from None


def _braced_upper(text: str) -> str:
    """Guid.ToString("B").ToUpper() of a Guid given as text."""
    return "{" + str(_parse_guid(text)).upper() + "}"


def _new_guid_braced() -> str:
    """Guid.NewGuid().ToString("B").ToUpper()."""
    return "{" + str(uuid.uuid4()).upper() + "}"


class SignatureLine:
    def __init__(self, parent: Shape) -> None:
        self.__parent: Shape = parent

        sig_setup_id = self.__parent.get_direct_shape_attr_internal(shapeattr.SigSetupId)
        if not stringutil.has_chars(sig_setup_id):
            self.__parent.set_shape_attr_internal(shapeattr.SigSetupId, _new_guid_braced())

        # The value {00000000-0000-0000-0000-000000000000} is Word reserved for default signature provider:
        # https://msdn.microsoft.com/en-us/library/ff531802(v=office.12).aspx
        provider_id = self.__parent.get_direct_shape_attr_internal(shapeattr.SigSetupProvId)
        if not stringutil.has_chars(provider_id):
            self.__parent.set_shape_attr_internal(
                shapeattr.SigSetupProvId, "{00000000-0000-0000-0000-000000000000}"
            )

    @property
    def allow_comments(self) -> bool:
        return bool(self.__parent.fetch_shape_attr_internal(shapeattr.SigSetupAllowComments))

    @allow_comments.setter
    def allow_comments(self, value: bool) -> None:
        self.__parent.set_shape_attr_internal(shapeattr.SigSetupAllowComments, value)

    @property
    def default_instructions(self) -> bool:
        return not bool(self.__parent.fetch_shape_attr_internal(shapeattr.SigSetupSignInstSet))

    @default_instructions.setter
    def default_instructions(self, value: bool) -> None:
        self.__parent.set_shape_attr_internal(shapeattr.SigSetupSignInstSet, not value)
        if value:
            self.__parent.remove_shape_attr_internal(shapeattr.SigSetupSignInst)

    @property
    def digital_signature(self) -> DigitalSignature:
        doc = self.__parent.document
        setup_id = self.__parent.get_direct_shape_attr_internal(shapeattr.SigSetupId)
        return doc.digital_signatures.get_by_setup_id(setup_id)

    @property
    def email(self) -> str:
        result = self.__parent.get_direct_shape_attr_internal(shapeattr.SigSetupSuggSignerEmail)
        return result if result is not None else ""

    @email.setter
    def email(self, value: str) -> None:
        if stringutil.has_chars(value):
            self.__parent.set_shape_attr_internal(shapeattr.SigSetupSuggSignerEmail, value)
        else:
            self.__parent.remove_shape_attr_internal(shapeattr.SigSetupSuggSignerEmail)

    @property
    def id(self) -> str:
        sig_setup_id = self.__parent.get_direct_shape_attr_internal(shapeattr.SigSetupId)
        return str(_parse_guid(sig_setup_id))

    @id.setter
    def id(self, value: str) -> None:
        self.__parent.set_shape_attr_internal(shapeattr.SigSetupId, _braced_upper(value))

    @property
    def image_bytes(self) -> list[int]:
        if self.is_valid:
            # Signed and valid signature line.
            image = self.digital_signature.image_bytes_valid
            return image
        elif self.is_signed:
            raise NotSupportedException("FOSS")
        else:
            # Not signed signature line. Return parent's image bytes.
            return self.__parent.image_data.image_bytes

    @property
    def instructions(self) -> str:
        result = self.__parent.get_direct_shape_attr_internal(shapeattr.SigSetupSignInst)
        return result if result is not None else ""

    @instructions.setter
    def instructions(self, value: str) -> None:
        if stringutil.has_chars(value):
            self.__parent.set_shape_attr_internal(shapeattr.SigSetupSignInst, value)
        else:
            self.__parent.remove_shape_attr_internal(shapeattr.SigSetupSignInst)

    @property
    def is_signed(self) -> bool:
        return self.digital_signature is not None

    @property
    def is_valid(self) -> bool:
        return self.is_signed and self.digital_signature.is_valid

    @property
    def parent(self) -> Shape:
        return self.__parent

    @property
    def provider_id(self) -> str:
        sig_setup_prov_id = self.__parent.get_direct_shape_attr_internal(shapeattr.SigSetupProvId)
        return str(_parse_guid(sig_setup_prov_id))

    @provider_id.setter
    def provider_id(self, value: str) -> None:
        self.__parent.set_shape_attr_internal(shapeattr.SigSetupProvId, _braced_upper(value))

    @property
    def show_date(self) -> bool:
        return bool(self.__parent.fetch_shape_attr_internal(shapeattr.SigSetupShowSignDate))

    @show_date.setter
    def show_date(self, value: bool) -> None:
        self.__parent.set_shape_attr_internal(shapeattr.SigSetupShowSignDate, value)

    @property
    def signer(self) -> str:
        result = self.__parent.get_direct_shape_attr_internal(shapeattr.SigSetupSuggSigner)
        return result if result is not None else ""

    @signer.setter
    def signer(self, value: str) -> None:
        if self.signer != value:
            if stringutil.has_chars(value):
                self.__parent.set_shape_attr_internal(shapeattr.SigSetupSuggSigner, value)
            else:
                self.__parent.remove_shape_attr_internal(shapeattr.SigSetupSuggSigner)
            self.update_shape_image()

    @property
    def signer_title(self) -> str:
        result = self.__parent.get_direct_shape_attr_internal(shapeattr.SigSetupSuggSigner2)
        return result if result is not None else ""

    @signer_title.setter
    def signer_title(self, value: str) -> None:
        if self.signer_title != value:
            if stringutil.has_chars(value):
                self.__parent.set_shape_attr_internal(shapeattr.SigSetupSuggSigner2, value)
            else:
                self.__parent.remove_shape_attr_internal(shapeattr.SigSetupSuggSigner2)
            self.update_shape_image()

    def update_shape_image(self) -> None:
        pass
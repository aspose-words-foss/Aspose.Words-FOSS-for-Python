from __future__ import annotations
import uuid
from typing import Iterator

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.guidtoobjdictionary import GuidToObjDictionary
    from aspose.words_foss.model.digitalsignatures.digitalsignature import DigitalSignature
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    GuidToObjDictionary = _lazy_import(globals(), 'GuidToObjDictionary', 'aspose.foundation.collections.auto.guidtoobjdictionary', 'GuidToObjDictionary')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


_EMPTY_GUID = str(uuid.UUID(int=0))


def _guid_key(value: str) -> str:
    # new Guid(value): the canonical text of the Guid, which is how the dictionary keys it.
    return str(uuid.UUID(value))


class DigitalSignatureCollection:
    def __init__(self) -> None:
        self.__items: list[DigitalSignature] = []
        self.__signature_by_setup_id: GuidToObjDictionary[DigitalSignature] = GuidToObjDictionary()

    def add(self, signature: DigitalSignature) -> None:
        self.__items.append(signature)

        # Collect visible signatures SetupIDs.
        if signature.visible:
            # AM. I think only visible signatures have SetupID.
            self.__signature_by_setup_id.add(_guid_key(signature.setup_id), signature)
        else:
            # AM. Non-visible signatures must not have SetupID.
            pass

    @property
    def count(self) -> int:
        return len(self.__items)

    def get_by_setup_id(self, setupId: str) -> DigitalSignature:
        if not stringutil.has_chars(setupId):
            return None

        return self.__signature_by_setup_id[_guid_key(setupId)]

    def get_enumerator(self) -> Iterator[DigitalSignature]:
        return iter(self.__items)

    def __iter__(self) -> Iterator[DigitalSignature]:
        return iter(self.get_enumerator())

    @property
    def is_valid(self) -> bool:
        for signature in self.__items:
            if not signature.is_valid:
                return False

        return True

    def __getitem__(self, index: int) -> DigitalSignature:
        if not (0 <= index < len(self.__items)):
            raise ArgumentOutOfRangeException()

        return self.__items[index]
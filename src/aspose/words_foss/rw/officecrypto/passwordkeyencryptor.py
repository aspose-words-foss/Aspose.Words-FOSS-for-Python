from __future__ import annotations

import base64
from typing import TYPE_CHECKING

from aspose.words_foss.rw.officecrypto.encryptioninforeader import EncryptionInfoReader
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import FormatException
    from dotnet.exceptions import InvalidOperationException
else:
    FormatException = _lazy_import(globals(), 'FormatException', 'dotnet.exceptions', 'FormatException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')

if TYPE_CHECKING:
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader


def _from_base_64_string(text: str) -> list[int]:
    # Convert.FromBase64String ignores white space and throws FormatException
    # on any other character that is not Base-64.
    compact = "".join(ch for ch in text if ch not in " \t\r\n")
    try:
        return list(base64.b64decode(compact, validate=True))
    except ValueError:
        raise FormatException(
            "The input is not a valid Base-64 string as it contains a non-base 64 character, "
            "more than two padding characters, or an illegal character among the padding characters."
        ) from None


class PasswordKeyEncryptor(EncryptionInfoReader):
    def __init__(self, reader: NrxXmlReader) -> None:
        super().__init__()
        self.__encrypted_verifier_hash_input: list[int] = None
        self.__encrypted_verifier_hash_value: list[int] = None
        self.__encrypted_key_value: list[int] = None
        while reader.move_to_next_attribute():
            if not self.process_tag(reader):
                name = reader.local_name
                if name == "encryptedVerifierHashInput":
                    self.__encrypted_verifier_hash_input = _from_base_64_string(reader.value)
                elif name == "encryptedVerifierHashValue":
                    self.__encrypted_verifier_hash_value = _from_base_64_string(reader.value)
                elif name == "encryptedKeyValue":
                    self.__encrypted_key_value = _from_base_64_string(reader.value)
                else:
                    raise InvalidOperationException(
                        "Unknown tag name: " + ("" if name is None else str(name))
                    )

    @property
    def encrypted_key_value(self) -> list[int]:
        return self.__encrypted_key_value

    @property
    def encrypted_verifier_hash_input(self) -> list[int]:
        return self.__encrypted_verifier_hash_input

    @property
    def encrypted_verifier_hash_value(self) -> list[int]:
        return self.__encrypted_verifier_hash_value
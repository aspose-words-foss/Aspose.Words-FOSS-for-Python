from __future__ import annotations
import base64

from aspose.words_foss.rw.officecrypto.encryptioninforeader import EncryptionInfoReader
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io import streamutil
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import FormatException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.rw.officecrypto.passwordkeyencryptor import PasswordKeyEncryptor
else:
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    FormatException = _lazy_import(globals(), 'FormatException', 'dotnet.exceptions', 'FormatException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NrxXmlReader = _lazy_import(globals(), 'NrxXmlReader', 'aspose.words_foss.model.nrx.nrxxmlreader', 'NrxXmlReader')
    PasswordKeyEncryptor = _lazy_import(globals(), 'PasswordKeyEncryptor', 'aspose.words_foss.rw.officecrypto.passwordkeyencryptor', 'PasswordKeyEncryptor')


def _convert_from_base64_string(text: str) -> list[int]:
    # Convert.FromBase64String skips white space and throws FormatException on bad input.
    stripped = "".join(ch for ch in text if ch not in " \t\r\n")
    try:
        return list(base64.b64decode(stripped, validate=True))
    except ValueError:
        raise FormatException(
            "The input is not a valid Base-64 string as it contains a non-base 64 "
            "character, more than two padding characters, or an illegal character "
            "among the padding characters."
        ) from None


class EncryptionInfo(EncryptionInfoReader):
    def __init__(self, encryptionInfoReader: BinaryReader) -> None:
        super().__init__()
        self.__encrypted_hmac_key: list[int] = None
        self.__encrypted_hmac_value: list[int] = None
        self.__password_key_encryptor: PasswordKeyEncryptor = None

        # Copy rest of stream.
        xml_stream = MemoryStream()
        streamutil.copy_stream(encryptionInfoReader.base_stream, xml_stream)

        reader = NrxXmlReader(xml_stream)

        tag = reader.local_name
        while reader.read_child(tag):
            name = reader.local_name
            if name == "keyData":
                self.read_key_data(reader)
            elif name == "dataIntegrity":
                self.read_data_intergity(reader)
            elif name == "keyEncryptors":
                # This is container element for keyEncryptor elements.
                # Because we anticipate only one keyEncryptor we can skip this element.
                pass
            elif name == "keyEncryptor":
                # This is container element for encryptedKey elements.
                # Actual data is read below.
                pass
            elif name == "encryptedKey":
                self.__password_key_encryptor = PasswordKeyEncryptor(reader)
            else:
                raise InvalidOperationException("Unknown tag name.")

    @property
    def encrypted_hmac_key(self) -> list[int]:
        return self.__encrypted_hmac_key

    @property
    def encrypted_hmac_value(self) -> list[int]:
        return self.__encrypted_hmac_value

    @property
    def password_key_encryptor(self) -> PasswordKeyEncryptor:
        return self.__password_key_encryptor

    def read_data_intergity(self, reader: NrxXmlReader) -> None:
        while reader.move_to_next_attribute():
            name = reader.local_name
            if name == "encryptedHmacKey":
                self.__encrypted_hmac_key = _convert_from_base64_string(reader.value)
            elif name == "encryptedHmacValue":
                self.__encrypted_hmac_value = _convert_from_base64_string(reader.value)
            else:
                raise InvalidOperationException("Unknown tag name.")

    def read_key_data(self, xmlReader: NrxXmlReader) -> None:
        while xmlReader.move_to_next_attribute():
            if not self.process_tag(xmlReader):
                raise InvalidOperationException("Unknown tag name.")
from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from aspose.words_foss.rw.officecrypto.algorithmid import AlgorithmId
    from aspose.words_foss.rw.officecrypto.algorithmidhash import AlgorithmIdHash
    from aspose.words_foss.rw.officecrypto.encryptionheaderflags import EncryptionHeaderFlags
    from aspose.words_foss.rw.officecrypto import officecryptoutil
else:
    AlgorithmId = _lazy_import(globals(), 'AlgorithmId', 'aspose.words_foss.rw.officecrypto.algorithmid', 'AlgorithmId')
    AlgorithmIdHash = _lazy_import(globals(), 'AlgorithmIdHash', 'aspose.words_foss.rw.officecrypto.algorithmidhash', 'AlgorithmIdHash')
    EncryptionHeaderFlags = _lazy_import(globals(), 'EncryptionHeaderFlags', 'aspose.words_foss.rw.officecrypto.encryptionheaderflags', 'EncryptionHeaderFlags')
    officecryptoutil = _lazy_import(globals(), 'officecryptoutil', 'aspose.words_foss.rw.officecrypto', 'officecryptoutil')


class EncryptionHeader:
    def __init__(self, reader: BinaryReader) -> None:
        header_size = reader.read_int_32()
        self.Flags: EncryptionHeaderFlags = EncryptionHeaderFlags(reader.read_int_32())
        self.SizeExtra: int = reader.read_int_32()
        self.AlgId: AlgorithmId = AlgorithmId(reader.read_int_32())
        self.AlgIdHash: AlgorithmIdHash = AlgorithmIdHash(reader.read_int_32())
        self.KeySize: int = reader.read_int_32()
        self.ProviderType: int = reader.read_int_32()
        # Skip unused reserved.
        reader.read_int_32()
        # Skip unused reserved.
        reader.read_int_32()

        fixed_header_size = 32
        self.CspName: str = officecryptoutil.read_w_char(reader, header_size - fixed_header_size)
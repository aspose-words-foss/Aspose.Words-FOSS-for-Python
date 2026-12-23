"""Constants of the zip file format (ZipConstants)."""

PackedToRemovableMedia: int = 0x30304b50
Zip64EndOfCentralDirectoryRecordSignature: int = 0x06064b50
Zip64EndOfCentralDirectoryLocatorSignature: int = 0x07064b50
EndOfCentralDirectorySignature: int = 0x06054b50
ZipEntrySignature: int = 0x04034b50
ZipEntryDataDescriptorSignature: int = 0x08074b50
ZipDirEntrySignature: int = 0x02014b50
AesKeySize: int = 192  # 128, 192, 256
AesBlockSize: int = 128
AesAlgId128: int = 0x660E
AesAlgId192: int = 0x660F
AesAlgId256: int = 0x6610
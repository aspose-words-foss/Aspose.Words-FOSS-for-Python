from typing import overload

from aspose.foundation.crypto.blockcipher import BlockCipher
from org_bouncycastle import (
    AesEngine,
    BlowfishEngine,
    BufferedBlockCipher,
    CbcBlockCipher,
    CfbBlockCipher,
    IBlockCipher,
    IBufferedCipher,
    KeyParameter,
    PaddedBufferedBlockCipher,
    ParametersWithIV,
    Pkcs7Padding,
    RijndaelEngine,
    X923Padding,
)


def create_aes_cbc_no_padding_encryptor(keyBytes: list[int], iv: list[int]) -> BlockCipher:
    block_cipher: IBlockCipher = CbcBlockCipher(AesEngine())
    parameters = ParametersWithIV(KeyParameter(keyBytes), iv)
    block_cipher.init(True, parameters)

    return BlockCipher(block_cipher)


def create_aes_cbc_pkcs_7_no_iv_encryptor(keyBytes: list[int]) -> BlockCipher:
    block_cipher: IBlockCipher = CbcBlockCipher(AesEngine())
    padded_block_cipher: IBufferedCipher = PaddedBufferedBlockCipher(block_cipher, Pkcs7Padding())
    padded_block_cipher.init(True, KeyParameter(keyBytes))

    return BlockCipher(padded_block_cipher)


def create_aes_cbc_x_923_cipher(isForEncryption: bool, keyBytes: list[int], iv: list[int]) -> BlockCipher:
    block_cipher: IBlockCipher = CbcBlockCipher(AesEngine())
    padded_block_cipher: IBufferedCipher = PaddedBufferedBlockCipher(block_cipher, X923Padding())
    parameters = ParametersWithIV(KeyParameter(keyBytes), iv)
    padded_block_cipher.init(isForEncryption, parameters)

    return BlockCipher(padded_block_cipher)


def create_blowfish(isForEncryption: bool, keyBytes: list[int], iv: list[int]) -> BlockCipher:
    cipher: IBlockCipher = CfbBlockCipher(BlowfishEngine(), len(iv) * 8)  # Block size in bits.
    parameters = ParametersWithIV(KeyParameter(keyBytes), iv)
    cipher.init(isForEncryption, parameters)

    return BlockCipher(cipher)


@overload
def create_rijndael_decryptor(chainingMode: str, blockSize: int, keyBytes: list[int], ivBytes: list[int], /) -> BlockCipher: ...
@overload
def create_rijndael_decryptor(generateKey: list[int], /) -> BlockCipher: ...
def create_rijndael_decryptor(chainingMode: str | list[int], blockSize: int = ..., keyBytes: list[int] = ..., ivBytes: list[int] = ..., /) -> BlockCipher:
    if blockSize is ...:
        # The one-argument overload: the key alone; its length gives the block size.
        # .NET blocksize=16  AES/CBC
        generate_key = chainingMode
        cipher = BufferedBlockCipher(RijndaelEngine(len(generate_key) << 3))
        cipher.init(False, KeyParameter(generate_key))

        return BlockCipher(cipher)

    block_bits = blockSize << 3
    rijndael = RijndaelEngine(block_bits)
    block_cipher: IBlockCipher = (
        CfbBlockCipher(rijndael, block_bits)
        if chainingMode == "ChainingModeCFB"
        else CbcBlockCipher(rijndael)
    )
    cipher = BufferedBlockCipher(block_cipher)
    cipher.init(False, ParametersWithIV(KeyParameter(keyBytes), ivBytes))

    return BlockCipher(cipher)


def create_rijndael_encryptor(generateKey: list[int]) -> BlockCipher:
    cipher: IBufferedCipher = BufferedBlockCipher(RijndaelEngine(len(generateKey) << 3))
    cipher.init(True, KeyParameter(generateKey))

    return BlockCipher(cipher)
from aspose.foundation.crypto.idigest import IDigest


class DigestWrapperPal(IDigest):
    def __init__(self, wrapped: IDigest) -> None:
        self.__wrapped: IDigest = wrapped

    def block_update(self, input: list[int], inOff: int, length: int) -> None:
        self.__wrapped.block_update(input, inOff, length)

    def do_final(self, output: list[int], outOff: int) -> int:
        return self.__wrapped.do_final(output, outOff)

    def get_digest_size(self) -> int:
        return self.__wrapped.get_digest_size()

    def reset(self) -> None:
        self.__wrapped.reset()
from aspose.foundation.crypto.irandomgenerator import IRandomGenerator


class RandomGeneratorWrapperPal(IRandomGenerator):
    def __init__(self, wrapped: IRandomGenerator) -> None:
        self.__wrapped: IRandomGenerator = wrapped

    def add_seed_material(self, seed: list[int]) -> None:
        self.__wrapped.add_seed_material(seed)

    def next_bytes(self, bytes: list[int]) -> None:
        self.__wrapped.next_bytes(bytes)
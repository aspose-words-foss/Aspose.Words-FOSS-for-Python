from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from bitmiracle_libtiff import Compression
    from bitmiracle_libtiff import Photometric
else:
    Compression = _lazy_import(globals(), 'Compression', 'bitmiracle_libtiff', 'Compression')
    Photometric = _lazy_import(globals(), 'Photometric', 'bitmiracle_libtiff', 'Photometric')


class TiffEncoderOptions:
    def __init__(self) -> None:
        self.__x_resolution: int = 96
        self.__y_resolution: int = 96
        self.__compression: Compression = Compression.LZW

    @property
    def compression(self) -> Compression:
        return self.__compression

    @compression.setter
    def compression(self, value: Compression) -> None:
        self.__compression = value

    @property
    def is_grayscale(self) -> bool:
        return (
            self.__compression == Compression.CCITTFAX3
            or self.__compression == Compression.CCITTFAX4
            or self.__compression == Compression.CCITTRLE
        )

    @property
    def photometric(self) -> Photometric:
        return Photometric.MINISWHITE if self.is_grayscale else Photometric.RGB

    @property
    def x_resolution(self) -> int:
        return self.__x_resolution

    @x_resolution.setter
    def x_resolution(self, value: int) -> None:
        self.__x_resolution = value

    @property
    def y_resolution(self) -> int:
        return self.__y_resolution

    @y_resolution.setter
    def y_resolution(self, value: int) -> None:
        self.__y_resolution = value
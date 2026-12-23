from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base.fileformat import FileFormat
    from aspose.foundation.common import compresseddata
    from aspose.foundation.images import imageutil
    from aspose.words_foss.model.drawing.core import imagedatautil
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.drawing.core.dml.fills.dmlcompressionstate import DmlCompressionState
    from aspose.words_foss.model.drawing.core.dml.effects.dmleffect import DmlEffect
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    compresseddata = _lazy_import(globals(), 'compresseddata', 'aspose.foundation.common', 'compresseddata')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    imagedatautil = _lazy_import(globals(), 'imagedatautil', 'aspose.words_foss.model.drawing.core', 'imagedatautil')
    DmlCompressionState = _lazy_import(globals(), 'DmlCompressionState', 'aspose.words_foss.model.drawing.core.dml.fills.dmlcompressionstate', 'DmlCompressionState')


class DmlBlip(DmlExtensionListSource):
    def __init__(self) -> None:
        super().__init__()
        self.__compression_state: DmlCompressionState = DmlCompressionState(0)
        self.__effects: list[DmlEffect] = None
        self.__cached_image: list[int] = None
        self.__image_link: str = None
        self.__embed_image: list[int] = None
        self.__document: DocumentBase = None

    def clone(self) -> DmlBlip:
        lhs: DmlBlip = copy.copy(self)
        if self.__effects is not None:
            lhs.__effects = []
            for effect in self.__effects:
                lhs.__effects.append(effect.clone())
        lhs.extensions = self.clone_extensions()

        return lhs

    @property
    def compression_state(self) -> DmlCompressionState:
        return self.__compression_state

    @compression_state.setter
    def compression_state(self, value: DmlCompressionState) -> None:
        self.__compression_state = value

    @property
    def document(self) -> DocumentBase:
        return self.__document

    @document.setter
    def document(self, value: DocumentBase) -> None:
        self.__document = value

    @property
    def effects(self) -> list[DmlEffect]:
        if self.__effects is None:
            self.__effects = []
        return self.__effects

    @effects.setter
    def effects(self, value: list[DmlEffect]) -> None:
        self.__effects = value

    @property
    def embed_image(self) -> list[int]:
        return compresseddata.get_data(self.__embed_image)

    @embed_image.setter
    def embed_image(self, value: list[int]) -> None:
        self.__embed_image = value

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value = obj

        return (value.compression_state == self.compression_state
                and value.image_link == self.image_link
                and value.embed_image is self.embed_image
                and self.has_same_effects(value))

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_ = 0
        hash_ ^= int(self.compression_state)
        if stringutil.has_chars(self.image_link):
            hash_ ^= hash(self.image_link)
        if self.has_embed_image:
            hash_ ^= id(self.embed_image)

        for effect in self.effects:
            hash_ ^= effect.get_hash_code()

        return hash_

    def __hash__(self) -> int:
        return self.get_hash_code()

    def get_image_bytes(self) -> list[int]:
        if self.__embed_image is not None:
            return compresseddata.get_data(self.__embed_image)

        if self.__cached_image is None and stringutil.has_chars(self.__image_link):
            self.__cached_image = imagedatautil.load_image_bytes(self.image_link, self.__document)

        return self.__cached_image

    def get_image_type(self) -> FileFormat:
        if self.has_embed_image:
            return imageutil.get_image_type(self.__embed_image)

        return imageutil.get_image_type(self.get_image_bytes())

    @property
    def has_embed_image(self) -> bool:
        return arrayutil.has_data(self.__embed_image)

    def has_same_effects(self, value: DmlBlip) -> bool:
        if len(value.effects) != len(self.effects):
            return False

        has_same = True
        for i in range(len(self.effects)):
            e1 = self.effects[i]
            e2 = value.effects[i]

            has_same &= (e1 == e2)
            if not has_same:
                break

        return has_same

    @property
    def image_link(self) -> str:
        return self.__image_link

    @image_link.setter
    def image_link(self, value: str) -> None:
        self.__image_link = value
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.saving.imagesavingargs import ImageSavingArgs


class IImageSavingCallback(ABC):
    @abstractmethod
    def image_saving(self, args: "ImageSavingArgs") -> None:
        raise NotImplementedError
from abc import ABC, abstractmethod


class IPresetTextWarpXmlRepository(ABC):
    @abstractmethod
    def get_preset_text_warp_xml(self, presetName: str) -> str:
        raise NotImplementedError
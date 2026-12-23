from abc import ABC, abstractmethod


class IPresetGeometryXmlRepository(ABC):
    @abstractmethod
    def get_preset_geometry_xml(self, presetName: str) -> str:
        raise NotImplementedError
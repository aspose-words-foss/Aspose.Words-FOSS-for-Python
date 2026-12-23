from __future__ import annotations
import threading

from aspose.words_foss.model.drawing.core.dml.geometries.ipresetgeometryxmlrepository import IPresetGeometryXmlRepository
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from dotnet.encoding import StreamReader
    from aspose.words_foss import resourceutil
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    StreamReader = _lazy_import(globals(), 'StreamReader', 'dotnet.encoding', 'StreamReader')
    resourceutil = _lazy_import(globals(), 'resourceutil', 'aspose.words_foss', 'resourceutil')


class PresetGeometryXmlRepository(IPresetGeometryXmlRepository):
    __xml_cache_sync_root: threading.RLock = threading.RLock()
    __xml_cache: dict[str, str] = None

    def get_preset_geometry_xml(self, presetName: str) -> str:
        return dictionaryextension.get_value_or_null(PresetGeometryXmlRepository.preset_xmls(), presetName)

    @staticmethod
    def load_preset_geometries_xml() -> dict[str, str]:
        resource_name = "Aspose.Words.Resources.PresetShapeDefinitions.xml"
        with resourceutil.fetch_resource_stream(resource_name) as stream:
            with StreamReader(stream) as sr:
                result: dict[str, str] = {}
                # There are about 188 standard preset shapes.
                PresetGeometryXmlRepository.skip_header(sr)

                line = sr.read_line()
                while line is not None:
                    # We have read last line and finish
                    if line.startswith("</presetShapeDefinitons>"):
                        break

                    preset_name = PresetGeometryXmlRepository.read_preset_name(line)
                    result[preset_name] = line

                    line = sr.read_line()

                return result

    @staticmethod
    def preset_xmls() -> dict[str, str]:
        # double-checked locking pattern.
        if PresetGeometryXmlRepository.__xml_cache is None:
            with PresetGeometryXmlRepository.__xml_cache_sync_root:
                if PresetGeometryXmlRepository.__xml_cache is None:
                    PresetGeometryXmlRepository.__xml_cache = PresetGeometryXmlRepository.load_preset_geometries_xml()

        return PresetGeometryXmlRepository.__xml_cache

    @staticmethod
    def read_preset_name(line: str) -> str:
        tag_start = line.find("<")
        tag_end = line.find(">")
        return line[tag_start + 1:tag_end]

    @staticmethod
    def skip_header(reader: StreamReader) -> None:
        reader.read_line()  # Skip <?xml...
        reader.read_line()  # Skip <presetShapeDefinitons>
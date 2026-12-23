from __future__ import annotations
import threading

from aspose.words_foss.model.drawing.core.dml.geometries.ipresettextwarpxmlrepository import IPresetTextWarpXmlRepository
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


class PresetTextWarpXmlRepository(IPresetTextWarpXmlRepository):
    __xml_cache_sync_root: threading.RLock = threading.RLock()
    __xml_cache: dict[str, str] | None = None

    def get_preset_text_warp_xml(self, presetName: str) -> str:
        return dictionaryextension.get_value_or_null(
            PresetTextWarpXmlRepository.preset_xmls(), presetName
        )

    @staticmethod
    def load_preset_text_warp_xml() -> dict[str, str]:
        resource_name = "Aspose.Words.Resources.PresetTextWarpDefinitions.xml"

        with StreamReader(resourceutil.fetch_resource_stream(resource_name)) as sr:
            # There are about 188 standard preset shapes.
            result: dict[str, str] = {}

            PresetTextWarpXmlRepository.skip_header(sr)

            while True:
                line = sr.read_line()
                if line is None:
                    break

                # We have read last line and finish
                if line.startswith("</presetTextWarpDefinitions>"):
                    break

                preset_name = PresetTextWarpXmlRepository.read_preset_name(line)
                result[preset_name] = line

            return result

    @staticmethod
    def preset_xmls() -> dict[str, str]:
        # double-checked locking pattern.
        if PresetTextWarpXmlRepository.__xml_cache is None:
            with PresetTextWarpXmlRepository.__xml_cache_sync_root:
                if PresetTextWarpXmlRepository.__xml_cache is None:
                    PresetTextWarpXmlRepository.__xml_cache = (
                        PresetTextWarpXmlRepository.load_preset_text_warp_xml()
                    )

        return PresetTextWarpXmlRepository.__xml_cache

    @staticmethod
    def read_preset_name(line: str) -> str:
        tag_start = line.find("<")
        tag_end = line.find(">")
        return line[tag_start + 1 : tag_end]

    @staticmethod
    def skip_header(reader: StreamReader) -> None:
        reader.read_line()  # Skip <?xml...
        reader.read_line()  # Skip <presetShapeDefinitons>
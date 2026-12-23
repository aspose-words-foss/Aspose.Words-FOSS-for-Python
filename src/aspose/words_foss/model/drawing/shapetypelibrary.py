from __future__ import annotations

import threading
from typing import overload

from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss import resourceutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from dotnet.encoding import StreamReader
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr
    from aspose.words_foss.model.drawing.shapetype import ShapeType
else:
    resourceutil = _lazy_import(globals(), 'resourceutil', 'aspose.words_foss', 'resourceutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    StreamReader = _lazy_import(globals(), 'StreamReader', 'dotnet.encoding', 'StreamReader')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')

__shape_types_xml_cache: IntToObjDictionary[str] = None
__shate_types_xml_sync_root: threading.RLock = threading.RLock()
__shape_types_pr: IntToObjDictionary[ShapePr] = IntToObjDictionary()
__shape_types_pr_sync_root: threading.RLock = threading.RLock()


def get_shape_type_pr(shapeType: ShapeType) -> ShapePr:
    # writerfactory_mod is written after this group: it is imported where it is used.
    from aspose.words_foss.rw.factories import writerfactory

    with __shape_types_pr_sync_root:
        shape_type_pr = __shape_types_pr[int(shapeType)]

        if shape_type_pr is None:
            # We must use contains_key here instead of getting by key directly because we need
            # to really know whether the shape type is already in the collection.
            # If the shape type is in the collection, but None it means it is being read.
            if __shape_types_pr.contains_key(int(shapeType)):
                shape_type_pr = __shape_types_pr[int(shapeType)]
            else:
                # This is to avoid endless recursion in VmlShapeReader. The code there might
                # access some properties while reading a shape type and that causes it to try
                # to resolve the attribute value and attempt to load the shape type again and so on.
                __shape_types_pr[int(shapeType)] = None

                shape_type_xml = get_shape_type_xml(shapeType)
                if stringutil.has_chars(shape_type_xml):
                    vml_shape_type_reader = writerfactory.create_vml_shape_type_reader()
                    shape_type_pr = vml_shape_type_reader.read_shape_type(shape_type_xml)
                    __shape_types_pr[int(shapeType)] = shape_type_pr

        return shape_type_pr


@overload
def get_shape_type_xml(shapeType: ShapeType, /) -> str: ...
@overload
def get_shape_type_xml(shapeTypeId: str, /) -> str: ...
def get_shape_type_xml(shapeType: ShapeType | str, /) -> str:
    if isinstance(shapeType, str):
        shape_type_id = shapeType
        # Search for the start index of typeId within input shapeTypeId string.
        non_digit_idx = len(shape_type_id) - 1
        while non_digit_idx >= 0:
            ch = shape_type_id[non_digit_idx]
            # char.IsDigit sees one UTF-16 unit: only a BMP decimal digit counts.
            if not (ch.isdecimal() and ord(ch) < 0x10000):
                break
            non_digit_idx -= 1

        type_id_idx = non_digit_idx + 1
        if type_id_idx < len(shape_type_id):
            type_id = formatterpal.parse_int(shape_type_id[type_id_idx:])
            return shape_types_xml()[type_id]

        return None

    return shape_types_xml()[int(shapeType)]


def load_shape_types_xml() -> IntToObjDictionary[str]:
    resource_name = "Aspose.Words.Resources.ShapeTypes.txt"
    with resourceutil.fetch_resource_stream(resource_name) as stream:
        with StreamReader(stream) as sr:
            result = IntToObjDictionary(220)  # There are about 202 standard shape types.

            shape_type_id = int(ShapeType.MinValue)
            shape_type_xml = sr.read_line()
            while shape_type_xml is not None:
                result.add(shape_type_id, shape_type_xml)
                shape_type_id += 1
                shape_type_xml = sr.read_line()

            return result


def shape_types_xml() -> IntToObjDictionary[str]:
    global __shape_types_xml_cache

    # double-checked locking pattern.
    if __shape_types_xml_cache is None:
        with __shate_types_xml_sync_root:
            if __shape_types_xml_cache is None:
                __shape_types_xml_cache = load_shape_types_xml()

    return __shape_types_xml_cache
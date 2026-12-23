from __future__ import annotations
from aspose.words_foss.model.document.saveformat import SaveFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.core import shapeattr
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')


def _wrap32(value: int) -> int:
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def _mix(hash_value: int, term: int) -> int:
    return _wrap32(_wrap32(hash_value * 16777619) ^ _wrap32(term))


class ShapeBase_partial_part_12:
    @property
    def allow_overlap(self) -> bool:
        return bool(self.fetch_shape_attr_internal(shapeattr.AllowOverlap))

    @allow_overlap.setter
    def allow_overlap(self, value: bool) -> None:
        self.set_shape_attr_internal(shapeattr.AllowOverlap, value)

    @property
    def alternative_text(self) -> str:
        alt_text = self.graphic_data.alternative_text
        return alt_text if stringutil.has_chars(alt_text) else ""

    @alternative_text.setter
    def alternative_text(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.graphic_data.alternative_text = value

    @property
    def anchor_locked(self) -> bool:
        return bool(self.fetch_shape_attr_internal(shapeattr.AnchorLocked))

    @anchor_locked.setter
    def anchor_locked(self, value: bool) -> None:
        self.set_shape_attr_internal(shapeattr.AnchorLocked, value)

    @property
    def behind_text(self) -> bool:
        return bool(self.fetch_shape_attr_internal(shapeattr.BehindText))

    @behind_text.setter
    def behind_text(self, value: bool) -> None:
        self.set_shape_attr_internal(shapeattr.BehindText, value)

    @property
    def bottom(self) -> float:
        return self.top + self.height

    def calculate_hash_code(self) -> int:
        hash_value = _wrap32(2166136261)
        hash_value = _mix(hash_value, hash(self.to_string(SaveFormat.Text)))
        hash_value = _mix(hash_value, hash(self.name))
        hash_value = _mix(hash_value, hash(self.h_ref))
        hash_value = _mix(hash_value, hash(self.target))
        hash_value = _mix(hash_value, hash(self.screen_tip))
        hash_value = _mix(hash_value, hash(self.alternative_text))
        hash_value = _mix(hash_value, hash(self.z_order))
        hash_value = _mix(hash_value, hash(self.width))
        hash_value = _mix(hash_value, hash(self.height))
        hash_value = _mix(hash_value, hash(self.anchor_locked))
        hash_value = _mix(hash_value, hash(self.allow_overlap))
        hash_value = _mix(hash_value, hash(self.behind_text))
        hash_value = _mix(hash_value, hash(self.left))
        hash_value = _mix(hash_value, hash(self.top))
        hash_value = _mix(hash_value, hash(self.right))
        hash_value = _mix(hash_value, hash(self.bottom))
        hash_value = _mix(hash_value, hash(self.distance_top))
        hash_value = _mix(hash_value, hash(self.distance_bottom))
        hash_value = _mix(hash_value, hash(self.distance_left))
        hash_value = _mix(hash_value, hash(self.distance_right))
        hash_value = _mix(hash_value, hash(int(self.wrap_type)))
        return hash_value

    @property
    def distance_bottom(self) -> float:
        return convertutilcore.emu_to_point(int(self.fetch_shape_attr_internal(shapeattr.DistanceBottom)))

    @distance_bottom.setter
    def distance_bottom(self, value: float) -> None:
        self.set_shape_attr_internal(shapeattr.DistanceBottom, convertutilcore.point_to_emu(value))

    @property
    def distance_left(self) -> float:
        return convertutilcore.emu_to_point(int(self.fetch_shape_attr_internal(shapeattr.DistanceLeft)))

    @distance_left.setter
    def distance_left(self, value: float) -> None:
        self.set_shape_attr_internal(shapeattr.DistanceLeft, convertutilcore.point_to_emu(value))

    @property
    def distance_right(self) -> float:
        return convertutilcore.emu_to_point(int(self.fetch_shape_attr_internal(shapeattr.DistanceRight)))

    @distance_right.setter
    def distance_right(self, value: float) -> None:
        self.set_shape_attr_internal(shapeattr.DistanceRight, convertutilcore.point_to_emu(value))

    @property
    def distance_top(self) -> float:
        return convertutilcore.emu_to_point(int(self.fetch_shape_attr_internal(shapeattr.DistanceTop)))

    @distance_top.setter
    def distance_top(self, value: float) -> None:
        self.set_shape_attr_internal(shapeattr.DistanceTop, convertutilcore.point_to_emu(value))

    @staticmethod
    def generate_alt_text(title: str, description: str) -> str:
        if stringutil.has_chars(title):
            title_text = "Title: " + title
            if stringutil.has_chars(description):
                alt_text = title_text + " - Description: " + description
            else:
                alt_text = title_text
        else:
            alt_text = description
        return alt_text

    def is_changed_since_load(self) -> bool:
        return self._ShapeBase__hash_code_cache != self.calculate_hash_code()

    @property
    def is_signature_line(self) -> bool:
        return bool(self.fetch_shape_attr_internal(shapeattr.IsSignatureLine))

    def mark_loaded(self) -> None:
        self._ShapeBase__hash_code_cache = self.calculate_hash_code()

    @property
    def right(self) -> float:
        return self.left + self.width

    @property
    def screen_tip(self) -> str:
        return self.fetch_shape_attr_internal(shapeattr.ScreenTip)

    @screen_tip.setter
    def screen_tip(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.set_shape_attr_internal(shapeattr.ScreenTip, value)

    def set_coord_size_height_safe(self, height: int) -> None:
        self.graphic_data.set_coord_size_height_safe(height)

    def set_coord_size_width_safe(self, width: int) -> None:
        self.graphic_data.set_coord_size_width_safe(width)

    def set_is_signature_line(self, value: bool) -> None:
        if self.is_signature_line != value:
            self.set_shape_attr_internal(shapeattr.IsSignatureLine, value)
            if value:
                self.set_shape_attr_internal(
                    shapeattr.SigSetupProvId,
                    "{00000000-0000-0000-0000-000000000000}",
                )

    @property
    def target(self) -> str:
        return self.fetch_shape_attr_internal(shapeattr.HyperlinkTarget)

    @target.setter
    def target(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.set_shape_attr_internal(shapeattr.HyperlinkTarget, value)
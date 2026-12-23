# generated from process group measurementunits
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class MeasurementUnits(IntEnum):

    INCHES = 0
    Inches = INCHES
    CENTIMETERS = 1
    Centimeters = CENTIMETERS
    MILLIMETERS = 2
    Millimeters = MILLIMETERS
    POINTS = 3
    Points = POINTS
    PICAS = 4
    Picas = PICAS

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


MeasurementUnits.name = _api.names({'CENTIMETERS': 'Centimeters', 'INCHES': 'Inches', 'MILLIMETERS': 'Millimeters', 'PICAS': 'Picas', 'POINTS': 'Points'})

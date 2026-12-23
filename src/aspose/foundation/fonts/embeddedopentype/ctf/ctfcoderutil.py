from aspose.foundation.fonts.truetype.hdmxdevicerecord import HdmxDeviceRecord
from aspose.foundation.fonts.truetype.horizontalmetric import HorizontalMetric

CvtPositive8: int = 255
CvtPositive1: int = 248
CvtNegative8: int = 247
CvtNegative0: int = 239
CvtLowestCode: int = 238


def calculate_prediction(record: HdmxDeviceRecord, metric: HorizontalMetric, unitsPerEm: int) -> int:
    # See formula in spec MicroType Express (MTX) Font Format - 5.4. The 'hdmx' Table Translation.
    # Every operand is unsigned in C#, so floor division gives the same result as C#'s truncation.
    scaled = 64 * record.PixelSize * metric.advance_width
    rounded = (scaled + unitsPerEm // 2) // unitsPerEm
    return (rounded + 32) // 64


def clone_with_version(srcData: list[int], newVersion: int) -> list[int]:
    if len(srcData) < 2:
        raise IndexError("Index was outside the bounds of the array.")
    clonedData = [0] * len(srcData)
    clonedData[0] = (newVersion >> 8) & 0xFF
    clonedData[1] = newVersion & 0xFF
    clonedData[2:] = srcData[2:]
    return clonedData
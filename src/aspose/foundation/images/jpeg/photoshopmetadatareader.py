from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
from dotnet.drawing import PointF
from aspose.foundation.images.jpeg.quadbytequeue import QuadByteQueue


def get_float_from_fixed(value: int, fraction: int) -> float:
    # C# computes this in single precision; PointF rounds the result to 32 bits.
    return value + fraction / 65536


def read_resolution(reader: BigEndianBinaryReader, resolution: PointF) -> PointF:
    bim_marker_found = search_for_8_bim_marker(reader)
    if not bim_marker_found:
        return resolution

    # Check the image resource ID
    image_resource_id = reader.read_u_int_16()
    if image_resource_id != 0x03ED:  # ResolutionInfo structure. See Appendix A in Photoshop API Guide.pdf.
        return resolution

    # Read ResolutionInfo structure.

    if not skip_pascal_string(reader):
        return resolution

    # Read the actual size of resource data that follows.
    resource_data_size = reader.read_u_int_32()

    # Read the resolution structure.

    # X resolution fixed point format.
    x_rresolution_value = reader.read_int_16()
    x_rresolution_fraction = reader.read_int_16()
    x_resolution = get_float_from_fixed(x_rresolution_value, x_rresolution_fraction)

    # Skip horizontal resolution display unit.
    reader.read_int_16()

    # Skip width display unit.
    reader.read_int_16()

    # Y resolution fixed point format.
    y_rresolution_value = reader.read_int_16()
    y_rresolution_fraction = reader.read_int_16()
    y_resolution = get_float_from_fixed(y_rresolution_value, y_rresolution_fraction)

    # Skip vertical resolution display unit.
    reader.read_int_16()

    # Skip height display unit.
    reader.read_int_16()

    return PointF(x_resolution, y_resolution)


def search_for_8_bim_marker(reader: BigEndianBinaryReader) -> bool:
    # "8BIM" marker as 32-bit integer.
    bim_marker = 0x3842494D
    byte_queue = QuadByteQueue()
    bim_marker_found = False

    while not reader.is_end_of_stream:
        b = reader.read_byte()
        byte_queue.enqueue(b)

        # Check for the end of "8BIM" marker, i.e. 'M'. first
        # and then check the full "8BIM" marker.
        if (b == 0x4D) and (byte_queue.int_value == bim_marker):
            bim_marker_found = True
            break

    return bim_marker_found


def skip_pascal_string(reader: BigEndianBinaryReader) -> bool:
    # Skip the first byte of the string.
    reader.read_byte()

    # Skip the pascal string.
    while not reader.is_end_of_stream:
        if reader.read_byte() == 0:
            return True

    # Seems like an invalid structure.
    return False
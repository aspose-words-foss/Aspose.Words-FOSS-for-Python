from dotnet.encoding import MemoryStream
from skiasharp import SKEncodedImageFormat
from aspose.foundation.skia.images.pal.graphics.decoder.tiff.tiffdecoder import TiffDecoder


def get_frames(tiff: list[int]) -> list[list[int]]:
    frames: list[list[int]] = []

    with MemoryStream(tiff) as tiff_stream:
        decoder = TiffDecoder(tiff_stream)
        i = 0
        while i < decoder.page_count:
            with decoder.get_native_bitmap(i) as frame_bitmap, MemoryStream() as frame_stream:
                frame_bitmap.encode(frame_stream, SKEncodedImageFormat.Png, 100)
                frames.append(frame_stream.to_array())
            i += 1

    return frames
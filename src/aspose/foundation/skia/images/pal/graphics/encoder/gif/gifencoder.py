from __future__ import annotations
import math
import typing

from dotnet.exceptions import IOException

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryWriter
    from skiasharp import SKAlphaType
    from skiasharp import SKBitmap
    from skiasharp import SKCanvas
    from skiasharp import SKColorType
    from skiasharp import SKPaint
    from aspose.foundation.skia.images.pal import graphicsqualityoptions
    from aspose.foundation.skia.images.pal.graphics.encoder.gif import lzwencoder
    from aspose.foundation.base import mathutil
    from aspose.foundation.skia.images.pal.graphics.encoder.gif import neuquant
else:
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    SKAlphaType = _lazy_import(globals(), 'SKAlphaType', 'skiasharp', 'SKAlphaType')
    SKBitmap = _lazy_import(globals(), 'SKBitmap', 'skiasharp', 'SKBitmap')
    SKCanvas = _lazy_import(globals(), 'SKCanvas', 'skiasharp', 'SKCanvas')
    SKColorType = _lazy_import(globals(), 'SKColorType', 'skiasharp', 'SKColorType')
    SKPaint = _lazy_import(globals(), 'SKPaint', 'skiasharp', 'SKPaint')
    graphicsqualityoptions = _lazy_import(globals(), 'graphicsqualityoptions', 'aspose.foundation.skia.images.pal', 'graphicsqualityoptions')
    lzwencoder = _lazy_import(globals(), 'lzwencoder', 'aspose.foundation.skia.images.pal.graphics.encoder.gif', 'lzwencoder')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    neuquant = _lazy_import(globals(), 'neuquant', 'aspose.foundation.skia.images.pal.graphics.encoder.gif', 'neuquant')


class GifEncoder:
    def __init__(self) -> None:
        self.__width: int = 0
        self.__height: int = 0
        self.__x: int = 0
        self.__y: int = 0
        self.__transparent: int = -1
        self.__trans_index: int = 0
        self.__repeat: int = -1
        self.__delay: int = 0
        self.__started: bool = False
        self.__output: BinaryWriter = None
        self.__image: SKBitmap = None
        self.__pixels: list[int] = None
        self.__indexed_pixels: list[int] = None
        self.__color_depth: int = 0
        self.__color_tab: list[int] = None
        self.__used_entry: list[bool] = [False] * 256
        self.__pal_size: int = 7
        self.__dispose: int = -1
        self.__close_stream: bool = False
        self.__first_frame: bool = True
        self.__size_set: bool = False
        self.__sample: int = 10

    def add_frame(self, im: SKBitmap) -> bool:
        if im is None or not self.__started:
            return False
        ok = True
        try:
            if not self.__size_set:
                # use first frame's size
                self.set_size(im.width, im.height)
            self.__image = im
            self.get_image_pixels()  # convert to correct format if necessary
            self.analyze_pixels()  # build color table & map pixels
            if self.__first_frame:
                self.write_lsd()  # logical screen descriptor
                self.write_palette()  # global color table
                if self.__repeat >= 0:
                    # use NS app extension to indicate reps
                    self.write_netscape_ext()
            self.write_graphic_ctrl_ext()  # write graphic control extension
            self.write_image_desc()  # image descriptor
            if not self.__first_frame:
                self.write_palette()  # local color table
            self.write_pixels()  # encode and write pixel data
            self.__first_frame = False
        except IOException:
            ok = False

        return ok

    def analyze_pixels(self) -> None:
        length = len(self.__pixels)
        n_pix = length // 3
        self.__indexed_pixels = [0] * n_pix
        nq = neuquant.NeuQuant(self.__pixels, length, self.__sample)
        # initialize quantizer
        self.__color_tab = nq.process()  # create reduced palette
        # convert map from BGR to RGB
        for i in range(0, len(self.__color_tab), 3):
            temp = self.__color_tab[i]
            self.__color_tab[i] = self.__color_tab[i + 2]
            self.__color_tab[i + 2] = temp
            self.__used_entry[i // 3] = False
        # map image pixels to new palette
        k = 0
        for i in range(n_pix):
            index = nq.map(self.__pixels[k] & 0xFF, self.__pixels[k + 1] & 0xFF, self.__pixels[k + 2] & 0xFF)
            k += 3
            self.__used_entry[index] = True
            self.__indexed_pixels[i] = index & 0xFF
        self.__pixels = None
        self.__color_depth = 8
        self.__pal_size = 7
        # get closest match to transparent color if specified
        if self.__transparent != -1:
            self.__trans_index = self.find_closest(self.__transparent)

    def find_closest(self, c: int) -> int:
        if self.__color_tab is None:
            return -1
        r = (c >> 16) & 0xFF
        g = (c >> 8) & 0xFF
        b = c & 0xFF
        minpos = 0
        dmin = 256 * 256 * 256
        length = len(self.__color_tab)
        i = 0
        while i < length:
            dr = r - (self.__color_tab[i] & 0xFF)
            i += 1
            dg = g - (self.__color_tab[i] & 0xFF)
            i += 1
            db = b - (self.__color_tab[i] & 0xFF)
            d = dr * dr + dg * dg + db * db
            index = i // 3
            if self.__used_entry[index] and d < dmin:
                dmin = d
                minpos = index
            i += 1
        return minpos

    def finish(self) -> bool:
        if not self.__started:
            return False
        ok = True
        self.__started = False
        try:
            self.__output.write_byte(0x3B)  # gif trailer
            self.__output.flush()
            if self.__close_stream:
                self.__output.close()
        except IOException:
            ok = False

        # reset for subsequent use
        self.__trans_index = 0
        self.__output = None
        self.__image = None
        self.__pixels = None
        self.__indexed_pixels = None
        self.__color_tab = None
        self.__close_stream = False
        self.__first_frame = True

        return ok

    def get_image_pixels(self) -> None:
        w = self.__image.width
        h = self.__image.height
        if w != self.__width or h != self.__height:
            # create new image with right size/format
            temp = SKBitmap(self.__width, self.__height, SKColorType.Rgb565, SKAlphaType.Premul)
            with SKCanvas(temp) as g, SKPaint() as p:
                graphicsqualityoptions.GraphicsQualityOptions.apply_default(p)
                g.draw_bitmap(self.__image, 0.0, 0.0, p)
            self.__image = temp
        data = self.__image.pixels
        self.__pixels = [0] * (len(data) * 3)
        for i, td in enumerate(data):
            tind = i * 3
            self.__pixels[tind] = td.blue
            self.__pixels[tind + 1] = td.green
            self.__pixels[tind + 2] = td.red

    def set_delay(self, ms: int) -> None:
        q = abs(ms) // 10  # C# integer division truncates toward zero
        self.__delay = q if ms >= 0 else -q

    def set_dispose(self, code: int) -> None:
        if code >= 0:
            self.__dispose = code

    def set_frame_rate(self, fps: float) -> None:
        if not mathutil.is_zero(fps):
            # (int) cast of a double: truncates toward zero, saturates, NaN gives 0
            v = 100 / fps
            if math.isnan(v):
                self.__delay = 0
            elif v >= 2147483647.0:
                self.__delay = 2147483647
            elif v <= -2147483648.0:
                self.__delay = -2147483648
            else:
                self.__delay = math.trunc(v)

    def set_position(self, x: int, y: int) -> None:
        self.__x = x
        self.__y = y

    def set_quality(self, quality: int) -> None:
        if quality < 1:
            quality = 1
        self.__sample = quality

    def set_repeat(self, iter: int) -> None:
        if iter >= 0:
            self.__repeat = iter

    def set_size(self, w: int, h: int) -> None:
        self.__width = w
        self.__height = h
        if self.__width < 1:
            self.__width = 320
        if self.__height < 1:
            self.__height = 240
        self.__size_set = True

    def set_transparent(self, c: int) -> None:
        self.__transparent = c

    def start(self, os: typing.IO[bytes]) -> bool:
        if os is None:
            return False
        ok = True
        self.__close_stream = False
        self.__output = BinaryWriter(os)
        try:
            self.write_string("GIF89a")  # header
        except IOException:
            ok = False
        self.__started = ok
        return ok

    def write_graphic_ctrl_ext(self) -> None:
        self.__output.write_byte(0x21)  # extension introducer
        self.__output.write_byte(0xF9)  # GCE label
        self.__output.write_byte(4)  # data block size
        if self.__transparent == -1:
            transp = 0
            disp = 0  # dispose = no action
        else:
            transp = 1
            disp = 2  # force clear if using transparent color
        if self.__dispose >= 0:
            disp = self.__dispose & 7  # user override
        disp <<= 2
        # packed fields: 1:3 reserved, 4:6 disposal, 7 user input (0 = none), 8 transparency flag
        self.__output.write_byte((disp | transp) & 0xFF)
        self.write_short(self.__delay)  # delay x 1/100 sec
        self.__output.write_byte(self.__trans_index & 0xFF)  # transparent color index
        self.__output.write_byte(0)  # block terminator

    def write_image_desc(self) -> None:
        self.__output.write_byte(0x2C)  # image separator
        self.write_short(self.__x)  # image position x,y = 0,0
        self.write_short(self.__y)
        self.write_short(self.__width)  # image size
        self.write_short(self.__height)
        # packed fields
        if self.__first_frame:
            # no LCT - GCT is used for first (or only) frame
            self.__output.write_byte(0)
        else:
            # specify normal LCT: 1 local color table 1=yes; 2 interlace 0=no; 3 sorted 0=no; 4-5 reserved; 6-8 size
            self.__output.write_byte((0x80 | self.__pal_size) & 0xFF)

    def write_lsd(self) -> None:
        # logical screen size
        self.write_short(self.__width)
        self.write_short(self.__height)
        # packed fields: 1 gct flag = 1 (gct used); 2-4 color resolution = 7; 5 gct sort flag = 0; 6-8 gct size
        self.__output.write_byte((0x80 | 0x70 | 0x00 | self.__pal_size) & 0xFF)
        self.__output.write_byte(0)  # background color index
        self.__output.write_byte(0)  # pixel aspect ratio - assume 1:1

    def write_netscape_ext(self) -> None:
        self.__output.write_byte(0x21)  # extension introducer
        self.__output.write_byte(0xFF)  # app extension label
        self.__output.write_byte(11)  # block size
        self.write_string("NETSCAPE2.0")  # app id + auth code
        self.__output.write_byte(3)  # sub-block size
        self.__output.write_byte(1)  # loop sub-block id
        self.write_short(self.__repeat)  # loop count (extra iterations, 0=repeat forever)
        self.__output.write_byte(0)  # block terminator

    def write_palette(self) -> None:
        self.__output.write_bytes(self.__color_tab, 0, len(self.__color_tab))
        n = (3 * 256) - len(self.__color_tab)
        for _ in range(n):
            self.__output.write_byte(0)

    def write_pixels(self) -> None:
        encoder = lzwencoder.LZWEncoder(self.__width, self.__height, self.__indexed_pixels, self.__color_depth)
        encoder.encode(self.__output)

    def write_short(self, value: int) -> None:
        self.__output.write_byte(value & 0xFF)
        self.__output.write_byte((value >> 8) & 0xFF)

    def write_string(self, s: str) -> None:
        # C# walks the UTF-16 code units of s; (byte) keeps the low 8 bits of each
        units = s.encode("utf-16-le", "surrogatepass")
        for k in range(0, len(units), 2):
            self.__output.write_byte(units[k])
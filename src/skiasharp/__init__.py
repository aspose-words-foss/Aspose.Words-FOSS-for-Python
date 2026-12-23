"""skiasharp: a Python port of SkiaSharp's public API over skia-python.

Re-exports the public class of every module in the package so that
``from skiasharp import <Type>`` works exactly as ``using SkiaSharp;``
would in the original C# code.
"""

from __future__ import annotations

from .iskreferencecounted import ISKReferenceCounted
from .isknonvirtualreferencecounted import ISKNonVirtualReferenceCounted
from .iskskipobjectregistration import ISKSkipObjectRegistration
from .skalphatype import SKAlphaType
from .sknativeobject import SKNativeObject
from .skobject import SKObject
from .skdata import SKData
from .skcodec import SKCodec
from .skcolor import SKColor
from .skcolortype import SKColorType
from .skencodedimageformat import SKEncodedImageFormat
from .skrecti import SKRectI
from .skimage import SKImage
from .skcolorspace import SKColorSpace
from .skimageinfo import SKImageInfo
from .skfiltermode import SKFilterMode
from .skmipmapmode import SKMipmapMode
from .sksamplingoptions import SKSamplingOptions
from .skwstream import SKWStream
from .skbitmap import SKBitmap
from .skblendmode import SKBlendMode
from .skpaint import SKPaint
from .skrect import SKRect
from .skcanvas import SKCanvas
from .skdynamicmemorywstream import SKDynamicMemoryWStream
from .skmatrix import SKMatrix
from .skpaintstyle import SKPaintStyle
from .skpath import SKPath
from .skshader import SKShader
from .skswizzle import SKSwizzle

__all__ = [
    "ISKReferenceCounted",
    "ISKNonVirtualReferenceCounted",
    "ISKSkipObjectRegistration",
    "SKAlphaType",
    "SKNativeObject",
    "SKObject",
    "SKData",
    "SKCodec",
    "SKColor",
    "SKColorType",
    "SKEncodedImageFormat",
    "SKRectI",
    "SKImage",
    "SKColorSpace",
    "SKImageInfo",
    "SKFilterMode",
    "SKMipmapMode",
    "SKSamplingOptions",
    "SKWStream",
    "SKBitmap",
    "SKBlendMode",
    "SKPaint",
    "SKRect",
    "SKCanvas",
    "SKDynamicMemoryWStream",
    "SKMatrix",
    "SKPaintStyle",
    "SKPath",
    "SKShader",
    "SKSwizzle",
]

"""Image-related enums."""


class FossImageType:
    """Specifies the type (format) of an image in a document."""

    NO_IMAGE = 0
    UNKNOWN = 1
    EMF = 2
    WMF = 3
    PICT = 4
    JPEG = 5
    PNG = 6
    BMP = 7
    EPS = 8
    WEB_P = 9
    GIF = 10
    SVG = 11
    TIFF = 12


_MIME_TO_IMAGE_TYPE: dict[str, int] = {
    "image/png": FossImageType.PNG,
    "image/jpeg": FossImageType.JPEG,
    "image/jpg": FossImageType.JPEG,
    "image/gif": FossImageType.GIF,
    "image/bmp": FossImageType.BMP,
    "image/tiff": FossImageType.TIFF,
    "image/x-emf": FossImageType.EMF,
    "image/x-wmf": FossImageType.WMF,
    "image/svg+xml": FossImageType.SVG,
    "image/webp": FossImageType.WEB_P,
    "image/eps": FossImageType.EPS,
}

_IMAGE_TYPE_TO_MIME: dict[int, str] = {
    FossImageType.PNG: "image/png",
    FossImageType.JPEG: "image/jpeg",
    FossImageType.GIF: "image/gif",
    FossImageType.BMP: "image/bmp",
    FossImageType.TIFF: "image/tiff",
    FossImageType.EMF: "image/x-emf",
    FossImageType.WMF: "image/x-wmf",
    FossImageType.SVG: "image/svg+xml",
    FossImageType.WEB_P: "image/webp",
    FossImageType.EPS: "image/eps",
}

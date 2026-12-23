class BmpConstants:
    VERSION_2: str = "BMP v. 2.x"
    VERSION_3: str = "BMP v. 3.x"
    VERSION_3_NT: str = "BMP v. 3.x NT"
    VERSION_4: str = "BMP v. 4.x"
    VERSION_5: str = "BMP v. 5.x"

    LCS_CALIBRATED_RGB: int = 0
    LCS_sRGB: int = 1
    LCS_WINDOWS_COLOR_SPACE: int = 2

    PROFILE_LINKED: int = 3
    PROFILE_EMBEDDED: int = 4

    BI_RGB: int = 0
    BI_RLE8: int = 1
    BI_RLE4: int = 2
    BI_BITFIELDS: int = 3
    BI_JPEG: int = 4
    BI_PNG: int = 5

    def __init__(self) -> None:
        self.CompressionTypeNames: list[str] = [
            "BI_RGB",
            "BI_RLE8",
            "BI_RLE4",
            "BI_BITFIELDS",
            "BI_JPEG",
            "BI_PNG",
        ]
class ColrBaseGlyphRecord:
    """A COLR base glyph record."""

    def __init__(self) -> None:
        self.GlyphId: int = 0
        self.FirstLayerIndex: int = 0
        self.NumLayers: int = 0
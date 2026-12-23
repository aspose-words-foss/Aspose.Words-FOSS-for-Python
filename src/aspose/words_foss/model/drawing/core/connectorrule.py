from typing import overload


class ConnectorRule:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, shapeAId: int, shapeBId: int, shapeASite: int, shapeBSite: int, /) -> None: ...
    def __init__(self, shapeAId: int = ..., shapeBId: int = ..., shapeASite: int = ..., shapeBSite: int = ..., /) -> None:
        self.ShapeAId = 0
        self.ShapeBId = 0
        self.ShapeASite = 0
        self.ShapeBSite = 0
        self.ShapeAIdRaw = None
        self.ShapeBIdRaw = None
        if shapeAId is ...:
            return
        self.ShapeAId = shapeAId
        self.ShapeBId = shapeBId
        self.ShapeASite = shapeASite
        self.ShapeBSite = shapeBSite
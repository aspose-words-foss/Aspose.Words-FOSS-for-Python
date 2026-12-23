from __future__ import annotations

from aspose.words_foss.model.drawing.ivmlshapetypereader import IVmlShapeTypeReader
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr
    from aspose.words_foss.rw.vml.vmlshapereader import VmlShapeReader
    from aspose.words_foss.rw.vml.vmlshapetypereadercontext import VmlShapeTypeReaderContext
else:
    VmlShapeReader = _lazy_import(globals(), 'VmlShapeReader', 'aspose.words_foss.rw.vml.vmlshapereader', 'VmlShapeReader')
    VmlShapeTypeReaderContext = _lazy_import(globals(), 'VmlShapeTypeReaderContext', 'aspose.words_foss.rw.vml.vmlshapetypereadercontext', 'VmlShapeTypeReaderContext')


class VmlShapeTypeReader(IVmlShapeTypeReader):
    def read_shape_type(self, shapeTypeXml: str) -> ShapePr:
        return VmlShapeReader.read_shape_type(VmlShapeTypeReaderContext(shapeTypeXml))
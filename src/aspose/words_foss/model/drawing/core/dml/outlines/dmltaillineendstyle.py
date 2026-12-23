from aspose.words_foss.model.drawing.core.dml.outlines.dmllineendstyle import DmlLineEndStyle


class DmlTailLineEndStyle(DmlLineEndStyle):
    def clone(self) -> DmlLineEndStyle:
        result = DmlTailLineEndStyle()
        self.copy_to(result)
        return result
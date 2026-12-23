from aspose.words_foss.model.drawing.core.dml.outlines.dmllineendstyle import DmlLineEndStyle


class DmlHeadLineEndStyle(DmlLineEndStyle):

    def clone(self) -> DmlLineEndStyle:
        result = DmlHeadLineEndStyle()
        self.copy_to(result)
        return result
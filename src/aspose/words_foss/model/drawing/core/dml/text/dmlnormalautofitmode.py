from aspose.words_foss.model.drawing.core.dml.text.dmlautofitmode import DmlAutoFitMode


class DmlNormalAutoFitMode(DmlAutoFitMode):
    def __init__(self) -> None:
        super().__init__()
        self.__font_scale: float = 1.0
        self.__line_space_reduction: float = 0.0

    @property
    def font_scale(self) -> float:
        return self.__font_scale

    @font_scale.setter
    def font_scale(self, value: float) -> None:
        self.__font_scale = value

    @property
    def line_space_reduction(self) -> float:
        return self.__line_space_reduction

    @line_space_reduction.setter
    def line_space_reduction(self, value: float) -> None:
        self.__line_space_reduction = value
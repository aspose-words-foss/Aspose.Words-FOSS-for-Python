from aspose.words_foss.model.drawing.core.dml.styles.dmlstylereferencebase import DmlStyleReferenceBase


class DmlFillReference(DmlStyleReferenceBase):
    __index_of_first_background_fill_style: int = 1001
    __index_of_first_fill_style: int = 1
    __index_of_last_fill_style: int = 999

    def __init__(self) -> None:
        super().__init__()
        self.__style_matrix_index: int = 0

    @property
    def style_matrix_index(self) -> int:
        return self.__style_matrix_index

    @style_matrix_index.setter
    def style_matrix_index(self, value: int) -> None:
        self.__style_matrix_index = value
from aspose.words_foss.model.loading.loadoptions import LoadOptions


class PdfLoadOptions(LoadOptions):
    def __init__(self) -> None:
        super().__init__()
        self.__page_count: int = 2147483647
        self.__page_index: int = 0
        self.__skip_pdf_images: bool = False

    @property
    def page_count(self) -> int:
        return self.__page_count

    @page_count.setter
    def page_count(self, value: int) -> None:
        self.__page_count = value

    @property
    def page_index(self) -> int:
        return self.__page_index

    @page_index.setter
    def page_index(self, value: int) -> None:
        self.__page_index = value

    @property
    def skip_pdf_images(self) -> bool:
        return self.__skip_pdf_images

    @skip_pdf_images.setter
    def skip_pdf_images(self, value: bool) -> None:
        self.__skip_pdf_images = value
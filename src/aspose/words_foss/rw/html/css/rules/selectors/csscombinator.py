

class CssCombinator:
    def __init__(self, selector: "CssCombinableSelector") -> None:

        self.__selector: "CssCombinableSelector" = selector

    def get_preferable_style_name(self) -> str:
        raise NotImplementedError

    @property
    def is_supported_by_ms_word(self) -> bool:
        # Most combinators are not supported by MS Word.
        return False

    @property
    def selector(self) -> "CssCombinableSelector":
        return self.__selector

    def to_css(self) -> str:
        raise NotImplementedError
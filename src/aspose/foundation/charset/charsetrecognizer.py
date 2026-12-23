class CharsetRecognizer:
    def get_language(self) -> str:
        return None

    def get_name(self) -> str:
        raise NotImplementedError

    def match_(self, det: "CharsetDetector") -> "CharsetMatch":
        raise NotImplementedError
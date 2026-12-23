from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text.runpr import RunPr
else:
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')


class RubyChunk:
    def __init__(self) -> None:
        self.Text: str = None
        self.RunPr: RunPr = RunPr()

    def get_hash_code(self) -> int:
        hash_code = hash(self.Text) if self.Text is not None else 0
        hash_code = (hash_code * 397) ^ (hash(self.RunPr) if self.RunPr is not None else 0)
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()
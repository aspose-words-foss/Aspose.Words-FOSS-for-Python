from __future__ import annotations

from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text.ruby import Ruby
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    Ruby = _lazy_import(globals(), 'Ruby', 'aspose.words_foss.model.text.ruby', 'Ruby')


class PhoneticGuide:
    def __init__(self, parent: Run) -> None:
        self.__parent: Run = parent

    @property
    def base_text(self) -> str:
        ruby = self.ruby
        if ruby is None:
            return ""

        return ruby.base.text

    @property
    def ruby(self) -> Ruby:
        value = self.__parent.run_pr[fontattr.Ruby]
        return value if isinstance(value, Ruby) else None

    @property
    def ruby_text(self) -> str:
        ruby = self.ruby
        if ruby is None:
            return ""

        return ruby.top.text
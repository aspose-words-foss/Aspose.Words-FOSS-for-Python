from __future__ import annotations
from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles.lettertxtnumberingstylebase import LetterTxtNumberingStyleBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles import txtlettershelper
else:
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    txtlettershelper = _lazy_import(globals(), 'txtlettershelper', 'aspose.words_foss.rw.txt.reader.paragraphreader.numberingstyles', 'txtlettershelper')


class UppercaseLetterRightBracketTxtNumberingStyle(LetterTxtNumberingStyleBase):
    def __init__(self) -> None:
        super().__init__(txtlettershelper.gUppercaseLatinLetters, ')', NumberStyle.UppercaseLetter)
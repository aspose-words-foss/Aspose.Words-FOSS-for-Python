# generated from process group papersize
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class PaperSize(IntEnum):

    A3 = 0
    A4 = 1
    A5 = 2
    B4 = 3
    B5 = 4
    EXECUTIVE = 5
    Executive = EXECUTIVE
    FOLIO = 6
    Folio = FOLIO
    LEDGER = 7
    Ledger = LEDGER
    LEGAL = 8
    Legal = LEGAL
    LETTER = 9
    Letter = LETTER
    ENVELOPE_DL = 10
    EnvelopeDL = ENVELOPE_DL
    QUARTO = 11
    Quarto = QUARTO
    STATEMENT = 12
    Statement = STATEMENT
    TABLOID = 13
    Tabloid = TABLOID
    PAPER_10X14 = 14
    Paper10x14 = PAPER_10X14
    PAPER_11X17 = 15
    Paper11x17 = PAPER_11X17
    NUMBER_10_ENVELOPE = 16
    Number10Envelope = NUMBER_10_ENVELOPE
    JIS_B4 = 17
    JisB4 = JIS_B4
    JIS_B5 = 18
    JisB5 = JIS_B5
    CUSTOM = 19
    Custom = CUSTOM

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


PaperSize.name = _api.names({'CUSTOM': 'Custom', 'ENVELOPE_DL': 'EnvelopeDL', 'EXECUTIVE': 'Executive', 'FOLIO': 'Folio', 'JIS_B4': 'JisB4', 'JIS_B5': 'JisB5', 'LEDGER': 'Ledger', 'LEGAL': 'Legal', 'LETTER': 'Letter', 'NUMBER_10_ENVELOPE': 'Number10Envelope', 'PAPER_10X14': 'Paper10x14', 'PAPER_11X17': 'Paper11x17', 'QUARTO': 'Quarto', 'STATEMENT': 'Statement', 'TABLOID': 'Tabloid'})

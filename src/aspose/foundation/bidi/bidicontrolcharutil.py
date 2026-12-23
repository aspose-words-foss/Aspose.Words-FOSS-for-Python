from aspose.foundation.bidi import bidichars


def is_bidi_control_char(ch: str) -> bool:
    return (ch == bidichars.LRE or
            ch == bidichars.RLE or
            ch == bidichars.LRO or
            ch == bidichars.RLO or
            ch == bidichars.PDF)


def is_bidi_control_char_start(ch: str) -> bool:
    if is_bidi_control_char(ch):
        return ch != bidichars.PDF

    return False


def to_bidi_char(bidiControlCharType: str, bidiControlCharDirection: str) -> str:
    if bidiControlCharType == "dir":
        return bidichars.LRE if bidiControlCharDirection == "ltr" else bidichars.RLE
    else:
        return bidichars.LRO if bidiControlCharDirection == "ltr" else bidichars.RLO


def to_direction_string(ch: str) -> str:

    if ch == bidichars.RLE or ch == bidichars.RLO:
        return "rtl"
    else:
        return "ltr"


def to_type_string(ch: str) -> str:

    if ch == bidichars.RLE or ch == bidichars.LRE:
        return "dir"
    else:
        return "bdo"
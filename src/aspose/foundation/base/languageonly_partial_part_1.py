def compare(langFirst: int, langSecond: int) -> bool:
    return to_language_only(langFirst) == to_language_only(langSecond)


def to_language_only(locale: int) -> int:
    return locale & 0xff
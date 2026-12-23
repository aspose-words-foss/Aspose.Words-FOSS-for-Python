from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier

Normal: int = 0
Heading1: int = 1
Heading2: int = 2
Heading3: int = 3
Heading4: int = 4
Heading5: int = 5
Heading6: int = 6
Heading7: int = 7
Heading8: int = 8
Heading9: int = 9
DefaultParagraphFont: int = 10
TableNormal: int = 11
NoList: int = 12
Nil: int = 0x2FFF
Limit: int = 0x2FFE
__all_reserved_istd: IntToIntDictionary = IntToIntDictionary()


def _static_init() -> None:
    __all_reserved_istd.add(int(StyleIdentifier.Normal), Normal)
    __all_reserved_istd.add(int(StyleIdentifier.Heading1), Heading1)
    __all_reserved_istd.add(int(StyleIdentifier.Heading2), Heading2)
    __all_reserved_istd.add(int(StyleIdentifier.Heading3), Heading3)
    __all_reserved_istd.add(int(StyleIdentifier.Heading4), Heading4)
    __all_reserved_istd.add(int(StyleIdentifier.Heading5), Heading5)
    __all_reserved_istd.add(int(StyleIdentifier.Heading6), Heading6)
    __all_reserved_istd.add(int(StyleIdentifier.Heading7), Heading7)
    __all_reserved_istd.add(int(StyleIdentifier.Heading8), Heading8)
    __all_reserved_istd.add(int(StyleIdentifier.Heading9), Heading9)
    __all_reserved_istd.add(int(StyleIdentifier.DefaultParagraphFont), DefaultParagraphFont)
    __all_reserved_istd.add(int(StyleIdentifier.TableNormal), TableNormal)
    __all_reserved_istd.add(int(StyleIdentifier.NoList), NoList)


def built_in_style_name_english(name: str) -> StyleIdentifier:
    from aspose.words_foss.model.styles import styleconvertutil
    return styleconvertutil.xml_to_style_identifier(
        styleconvertutil.style_name_to_xml(name)
    )


def convert_to_built_in_style(style: "Style", sti: StyleIdentifier, oldStyle: "Style", updateCollection: bool) -> bool:
    result = False

    style.set_style_identifier(sti, updateCollection)

    defIstd = style_identifier_to_istd(sti)
    if defIstd != Nil:
        style.set_istd(defIstd, updateCollection)
        result = True
    elif oldStyle is not None:
        style.set_istd(oldStyle.istd, updateCollection)
        result = True

    return result


def convert_to_regular_style(style: "Style", oldStyle: "Style") -> None:

    style.set_style_identifier(StyleIdentifier.User, True)

    if oldStyle is not None:
        style.set_istd(oldStyle.istd, True)
    elif is_istd_reserved(style.istd):
        style.set_istd(style.styles.get_next_free_istd(), True)


def is_heading_istd(istd: int) -> bool:
    return istd >= Heading1 and istd <= Heading9


def is_istd_reserved(istd: int) -> bool:
    return __all_reserved_istd.contains_value(istd)


def is_non_modifiable(srcStyle: "Style") -> bool:
    return (srcStyle.style_identifier == StyleIdentifier.DefaultParagraphFont) or (
        srcStyle.style_identifier == StyleIdentifier.TableNormal
    )


def style_identifier_to_istd(sti: StyleIdentifier) -> int:
    result = __all_reserved_istd[int(sti)]
    if IntToIntDictionary.is_null_substitute(result):
        result = Nil

    return result


_static_init()
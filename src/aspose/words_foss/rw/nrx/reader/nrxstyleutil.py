from __future__ import annotations
from aspose.words_foss.model.styles import styleconvertutil
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.styles.stylecollection import StyleCollection
    from aspose.words_foss.model.styles import styleindex
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')


def set_style_name_and_identifiers(name: str, styles: StyleCollection, isForceCustom: bool, tryLowerCase: bool, isReplaceExistingBuiltInStyle: bool, style: Style) -> None:
    argumentutil.check_has_chars(name, "name")
    argumentutil.check_not_null(styles, "styles")
    argumentutil.check_not_null(style, "style")

    # Try to recognize a built-in style by the primary name.
    style_identifier = StyleIdentifier.User

    if not isForceCustom:
        style_identifier = styleconvertutil.xml_to_style_identifier(name)

        if tryLowerCase and style_identifier == StyleIdentifier.User:
            style_identifier = styleconvertutil.xml_to_style_identifier(name.lower())

    # Some built-in style names on file are different from what we use in the model, translate such names.
    if style_identifier != StyleIdentifier.User:
        name = styleconvertutil.xml_to_style_name(name)

    # In some ugly documents (such as TestDefect1478 there are several styles with the same name.
    # If first is recognized as a built-in style, we have to recognize others as custom styles.
    if styles.contains(style_identifier):
        # WORDSNET-22587 Actually, Word takes only last occured built-in style. But for the moment this done
        # only for DOCX and WML and all other formats should be checked additionally because of various
        # specifics in different formats. For example, see RK comments in call of this method for ODT.
        if isReplaceExistingBuiltInStyle:
            existing_style = styles.get_by_sti(style_identifier, False)

            # WORDSNET-26324 Handle duplicate name in styles with different types.
            # There are could be many combinations, handle this particular case only.
            if (existing_style.name == name
                    and existing_style.type_ == StyleType.Paragraph
                    and style.type_ == StyleType.Character):
                name += " Char"
                style_identifier = StyleIdentifier.User
            else:
                styles.remove_core(existing_style)
        else:
            style_identifier = StyleIdentifier.User

    istd = styleindex.style_identifier_to_istd(style_identifier)
    if istd == styleindex.Nil:
        istd = styles.get_next_free_istd()

    style.set_style_identifier(style_identifier)
    style.set_name_core(name)
    style.set_istd(istd)
    # We also have to set next istd because by default it should point to the style itself.
    style.next_istd = istd
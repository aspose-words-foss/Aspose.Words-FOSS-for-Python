from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.html.htmlconstants import AsposeBorderBottomColor, AsposeBorderBottomStyle, AsposeBorderBottomWidth, AsposeBorderInsideHColor, AsposeBorderInsideHStyle, AsposeBorderInsideHWidth, AsposeBorderInsideVColor, AsposeBorderInsideVStyle, AsposeBorderInsideVWidth, AsposeBorderLeftColor, AsposeBorderLeftStyle, AsposeBorderLeftWidth, AsposeBorderRightColor, AsposeBorderRightStyle, AsposeBorderRightWidth, AsposeBorderTopColor, AsposeBorderTopStyle, AsposeBorderTopWidth
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    BorderType = _lazy_import(globals(), 'BorderType', 'aspose.words_foss.model.borders.bordertype', 'BorderType')
    CssPropertyValue = _lazy_import(globals(), 'CssPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue', 'CssPropertyValue')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')


class CssBorder_partial_part_1:
    @overload
    @staticmethod
    def create_border(declarations: CssDeclarationCollection, borderType: BorderType, invertInsetOutsetLineStyle: bool, /) -> CssBorder: ...

    @overload
    @staticmethod
    def create_border(declarations: CssDeclarationCollection, borderType: BorderType, preserveZeroWidthBorderStyle: bool, invertInsetOutsetLineStyle: bool, /) -> CssBorder: ...

    @overload
    @staticmethod
    def create_border(declarations: CssDeclarationCollection, stylePropertyName: str, widthPropertyName: str, colorPropertyName: str, awBorderStyleName: str, awBorderWidthName: str, awBorderColorName: str, preserveZeroWidthBorderStyle: bool, invertInsetOutsetLineStyle: bool, /) -> CssBorder: ...

    @staticmethod
    def create_border(declarations: CssDeclarationCollection, borderType: BorderType | str, invertInsetOutsetLineStyle: bool | str, colorPropertyName: bool | str = ..., awBorderStyleName: str = ..., awBorderWidthName: str = ..., awBorderColorName: str = ..., preserveZeroWidthBorderStyle: bool = ..., invertInsetOutsetLineStyle_9: bool = ..., /) -> CssBorder:
        from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder

        def has_chars(value: object) -> bool:
            return isinstance(value, str) and stringutil.has_chars(value)

        if colorPropertyName is ...:
            # CreateBorder(declarations, borderType, invertInsetOutsetLineStyle)
            return CssBorder.create_border(declarations, borderType, False, invertInsetOutsetLineStyle)

        if isinstance(colorPropertyName, bool):
            # CreateBorder(declarations, borderType, preserveZeroWidthBorderStyle, invertInsetOutsetLineStyle)
            preserve_zero_width_border_style = invertInsetOutsetLineStyle
            invert_inset_outset_line_style = colorPropertyName
            css_border = None
            if borderType == BorderType.Top:
                css_border = CssBorder.create_border(
                    declarations,
                    "border-top-style",
                    "border-top-width",
                    "border-top-color",
                    AsposeBorderTopStyle,
                    AsposeBorderTopWidth,
                    AsposeBorderTopColor,
                    preserve_zero_width_border_style,
                    invert_inset_outset_line_style,
                )
            elif borderType == BorderType.Right:
                css_border = CssBorder.create_border(
                    declarations,
                    "border-right-style",
                    "border-right-width",
                    "border-right-color",
                    AsposeBorderRightStyle,
                    AsposeBorderRightWidth,
                    AsposeBorderRightColor,
                    preserve_zero_width_border_style,
                    invert_inset_outset_line_style,
                )
            elif borderType == BorderType.Bottom:
                css_border = CssBorder.create_border(
                    declarations,
                    "border-bottom-style",
                    "border-bottom-width",
                    "border-bottom-color",
                    AsposeBorderBottomStyle,
                    AsposeBorderBottomWidth,
                    AsposeBorderBottomColor,
                    preserve_zero_width_border_style,
                    invert_inset_outset_line_style,
                )
            elif borderType == BorderType.Left:
                css_border = CssBorder.create_border(
                    declarations,
                    "border-left-style",
                    "border-left-width",
                    "border-left-color",
                    AsposeBorderLeftStyle,
                    AsposeBorderLeftWidth,
                    AsposeBorderLeftColor,
                    preserve_zero_width_border_style,
                    invert_inset_outset_line_style,
                )
            else:
                pass
            return css_border

        # CreateBorder(declarations, stylePropertyName, widthPropertyName, colorPropertyName,
        #              awBorderStyleName, awBorderWidthName, awBorderColorName,
        #              preserveZeroWidthBorderStyle, invertInsetOutsetLineStyle)
        style_property_name = borderType
        width_property_name = invertInsetOutsetLineStyle
        color_property_name = colorPropertyName
        preserve_zero_width_border_style = preserveZeroWidthBorderStyle
        invert_inset_outset_line_style = invertInsetOutsetLineStyle_9

        style_declaration = declarations[style_property_name] if has_chars(style_property_name) else None
        aw_style_declaration = declarations[awBorderStyleName] if has_chars(awBorderStyleName) else None

        if style_declaration is None and aw_style_declaration is None:
            return CssBorder.empty()


        width_declaration = declarations[width_property_name] if has_chars(width_property_name) else None
        aw_width_declaration = declarations[awBorderWidthName] if has_chars(awBorderWidthName) else None

        color_declaration = declarations[color_property_name] if has_chars(color_property_name) else None
        aw_color_declaration = declarations[awBorderColorName] if has_chars(awBorderColorName) else None

        if aw_style_declaration is not None:
            border_style_value = aw_style_declaration.value
        else:
            border_style_value = style_declaration.value

        # WORDSNET-20289 Get border width and style from custom CSS properties. If a custom property is present,
        # it takes precedence over the corresponding standard CSS property.
        if style_declaration is None:
            border_width_value = CssPropertyValue(CssValue.zero_pt())
        elif width_declaration is None:
            border_width_value = CssPropertyValue(CssValue.medium())
        else:
            border_width_value = width_declaration.value


        if aw_width_declaration is not None:
            border_line_width_value = aw_width_declaration.value
        else:
            border_line_width_value = border_width_value

        if color_declaration is None and aw_color_declaration is None:
            color = DrColor.Empty
        else:
            if aw_color_declaration is not None:
                border_color_value = aw_color_declaration.value
            else:
                border_color_value = color_declaration.value

            if border_color_value.equals(CssValue.transparent()):
                color = DrColor.Transparent
            elif border_color_value.equals(CssValue.current_color()):
                # WORDSNET-27791 The used value of 'currentcolor' in 'border-xxx-color' properties is the used value
                # of the 'color' property on the same element.
                color_decl = declarations["color"]
                if color_decl is not None:
                    color = color_decl.value.parse_as_color()
                else:
                    color = DrColor.Empty
            else:
                color = border_color_value.parse_as_color()

        is_aw_border = aw_style_declaration is not None
        css_border = CssBorder(is_aw_border)
        # "-aw-border-width" stores the original line width value (not the whole border width) that doesn't require
        # any recalculation on import.
        convert_border_width_to_line_width = aw_width_declaration is None
        css_border.set_properties(
            border_style_value,
            border_line_width_value,
            color,
            border_width_value,
            convert_border_width_to_line_width,
            preserve_zero_width_border_style,
            invert_inset_outset_line_style and not css_border.is_aw_border,
        )
        return css_border

    @staticmethod
    def create_box_border(declarations: CssDeclarationCollection) -> CssBorder:
        from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder

        left_border = CssBorder.create_border(declarations, BorderType.Left, False)
        right_border = CssBorder.create_border(declarations, BorderType.Right, False)
        top_border = CssBorder.create_border(declarations, BorderType.Top, False)
        bottom_border = CssBorder.create_border(declarations, BorderType.Bottom, False)

        all_borders_specified = (
            (not left_border.is_undefined)
            and (not right_border.is_undefined)
            and (not top_border.is_undefined)
            and (not bottom_border.is_undefined)
        )

        if all_borders_specified:
            all_borders_are_of_same_style = (
                (left_border.line_style == top_border.line_style)
                and (right_border.line_style == top_border.line_style)
                and (bottom_border.line_style == top_border.line_style)
            )
            if all_borders_are_of_same_style:
                return top_border

        return CssBorder.empty()

    @staticmethod
    def create_html_block_border(declarations: CssDeclarationCollection, borderType: BorderType) -> CssBorder:
        from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder

        # MS Word preserves the line style for the HTML block if the border width is zero.
        return CssBorder.create_border(declarations, borderType, True, False)

    @staticmethod
    def create_inside_border(declarations: CssDeclarationCollection, borderType: BorderType) -> CssBorder:
        from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder

        if borderType == BorderType.Horizontal:
            style_property = AsposeBorderInsideHStyle
            width_property = AsposeBorderInsideHWidth
            color_property = AsposeBorderInsideHColor
        elif borderType == BorderType.Vertical:
            style_property = AsposeBorderInsideVStyle
            width_property = AsposeBorderInsideVWidth
            color_property = AsposeBorderInsideVColor
        else:
            return None

        return CssBorder.create_border(
            declarations,
            None,
            None,
            None,
            style_property,
            width_property,
            color_property,
            False,
            False,
        )

    @staticmethod
    def empty() -> CssBorder:
        from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder

        return CssBorder._CssBorder__empty

    @staticmethod
    def get_css_border_width(declarations: CssDeclarationCollection, borderType: BorderType) -> float:
        from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder

        if borderType == BorderType.Top:
            style_property = "border-top-style"
            width_property = "border-top-width"
            color_property = "border-top-color"
        elif borderType == BorderType.Right:
            style_property = "border-right-style"
            width_property = "border-right-width"
            color_property = "border-right-color"
        elif borderType == BorderType.Bottom:
            style_property = "border-bottom-style"
            width_property = "border-bottom-width"
            color_property = "border-bottom-color"
        elif borderType == BorderType.Left:
            style_property = "border-left-style"
            width_property = "border-left-width"
            color_property = "border-left-color"
        else:
            return 0.0

        css_border = CssBorder.create_border(
            declarations,
            style_property,
            width_property,
            color_property,
            None,
            None,
            None,
            False,
            False,
        )
        line_width = css_border.line_width
        return line_width if line_width > 0 else 0.0

    @property
    def is_undefined(self) -> bool:
        return self._CssBorder__is_undefined

    @property
    def line_width(self) -> float:
        return self._CssBorder__line_width
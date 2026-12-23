from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import doublepal
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    doublepal = _lazy_import(globals(), 'doublepal', 'aspose.foundation.base', 'doublepal')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.boxmodel.cssboxmodel import CssBoxModel
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.model.drawing.shape import Shape


def to_shape(declarations: CssDeclarationCollection, shape: Shape, boxModel: CssBoxModel) -> None:
    position_declaration = declarations["position"]
    if position_declaration is None:
        return

    if position_declaration.value.equals(CssValue.absolute()):
        # WORDSNET-9459 Image is placed incorrectly when imported from HTML.
        # To understand the following code please see how absolute positioned shapes are saved to HTML
        # in HtmlStyleWriter.AddFloatingStyle method.
        shape.wrap_type = WrapType.None_
        z_index_value = declarations.get_number("z-index")
        if not mathutil.is_min_value(z_index_value):
            # The "z-index" value must be clamped to int32 limits in order to avoid integer overflow that would change
            # the sign and thus the position of the image relative to text (behind or in front of text).
            # The values that are close to the limits are also not supported for the same reason.
            z_index_value = mathutil.fit_to_range(z_index_value, -2147483646, 2147483646)
            z_order = doublepal.to_int(z_index_value)

            # In CSS, the "z-index" of text is zero. Consequently, all objects with "z-index" values less than zero
            # are "behind text", and all objects with other "z-index" values are "in front of text".
            shape.behind_text = z_order < 0

            # Since we have already correctly set the "BehindText" flag, we can now convert the "z-index" value
            # into a positive "ZOrder" value.
            if z_order < 0:
                z_order += 2147483647
            shape.z_order = z_order

        # WORDSNET-10125 CSS 2.1 specification says that if the element has 'position: absolute', the containing block
        # is established by the nearest ancestor with a 'position' of 'absolute', 'relative' or 'fixed'.
        # If there is no such ancestor, the containing block is the initial containing block.
        # Here (for simplicity now) we act like the only ancestor that meets the criteria is the initial containing block.
        left = declarations.get_length("left")
        shape_left = left if not mathutil.is_min_value(left) else boxModel.left.value

        margin_left = declarations.get_length("margin-left")
        if not mathutil.is_min_value(margin_left):
            shape_left += margin_left
        shape.left = shape_left

        shape_top = boxModel.top.value
        margin_top = declarations.get_length("margin-top")
        if not mathutil.is_min_value(margin_top):
            shape_top += margin_top
        shape.top = shape_top
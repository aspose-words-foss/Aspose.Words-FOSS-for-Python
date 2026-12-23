from __future__ import annotations
from typing import overload

from aspose.foundation.drawing.drcolor import DrColor
from aspose.words_foss.model.borders.shading import Shading
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import stackextension
    from aspose.words_foss.model.borders.textureindex import TextureIndex
    from aspose.words_foss.model.document import wordutil
else:
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')
    TextureIndex = _lazy_import(globals(), 'TextureIndex', 'aspose.words_foss.model.borders.textureindex', 'TextureIndex')
    wordutil = _lazy_import(globals(), 'wordutil', 'aspose.words_foss.model.document', 'wordutil')


class FontColorResolver:
    __background_luminance_threshold: float = 0.2345
    __paper_color: DrColor = DrColor.White

    def __init__(self) -> None:
        self.__shading_stack: list[Shading] = []
        # Lets mShadingStack.Peek() be always valid.
        self.__shading_stack.append(None)

    @staticmethod
    def get_auto_color_from_back_luminance(luminance: float) -> DrColor:
        if luminance > FontColorResolver.__background_luminance_threshold:
            return DrColor.Black
        return DrColor.White

    def is_render_shading(self, shading: Shading, optimizeOutput: bool) -> bool:
        # WORDSNET-15199 Skip rendering shading of background color only if SaveOptions.OptimizeOutput flag is set.
        if not optimizeOutput:
            return True

        if not self.is_visible(shading):
            return False

        # Always return true if current shading has texture.
        if shading.texture != TextureIndex.TextureNone and shading.texture != TextureIndex.TextureNil:
            return True

        # This is supposed to be the same shading as passed as parameter.
        # Keep it to restore stack when finish processing.
        current_shading = stackextension.top(self.__shading_stack)

        self.pop_shading()

        back_shading = stackextension.top(self.__shading_stack)

        result: bool
        # If background shading has texture, the passes shading must be rendered.
        if (back_shading is not None
                and back_shading.texture != TextureIndex.TextureNone
                and back_shading.texture != TextureIndex.TextureNil):
            result = True
        else:
            if back_shading is not None:
                back_color = back_shading.background_pattern_color_internal
            else:
                back_color = FontColorResolver.__paper_color
            result = back_color != shading.background_pattern_color_internal

        # Restore current shading.
        self.__shading_stack.append(current_shading)

        return result

    @staticmethod
    def is_visible(shading: Shading) -> bool:
        return (shading is not None) and shading.is_visible

    def pop_shading(self) -> None:
        self.__shading_stack.pop()

    def push_shading(self, shading: Shading) -> None:
        if self.is_visible(shading):
            self.__shading_stack.append(shading)
        else:
            self.__shading_stack.append(stackextension.top(self.__shading_stack))

    @staticmethod
    def resolve_auto_font_color_on_shading(shading: Shading) -> DrColor:
        texture = shading.texture

        if texture == TextureIndex.TextureNone or texture == TextureIndex.TextureNil:
            if shading.background_pattern_color_internal.is_empty:
                # There is no texture and no background color,
                # so the background is assumed white paper and the font is black.
                return DrColor.Black
            else:
                # There is no texture, but background color is specified, it results in a solid background.
                luminance = shading.background_pattern_color_internal.get_luminance()
                return FontColorResolver.get_auto_color_from_back_luminance(luminance)
        elif wordutil.is_complex_texture(texture):
            # The pattern is a texture (not a percent fill) and from what I can see
            # Microsoft Word always uses black font color on it regardless of the pattern colors.
            return DrColor.Black
        else:
            # The pattern is a percent fill.
            fill_density = float(wordutil.get_filling_level_by_texture_index(texture))
            # Automatic fill color is resolved to black in MS Word.
            actual_fill_color = FontColorResolver.resolve_foreground_pattern_color(
                shading.foreground_pattern_color_internal)
            fore_luminance = actual_fill_color.get_luminance() * fill_density

            # For example, if fill density is 80% then background density is 20%.
            back_density = 1.0 - fill_density
            # In Microsoft Word, the automatic background color is resolved to "paper" color.
            actual_back_color = FontColorResolver.resolve_background_pattern_color(
                shading.background_pattern_color_internal)
            back_luminance = actual_back_color.get_luminance() * back_density

            # It is a percent shading. The appropriate parts of luminance of background
            # and foreground color are combined to create the total luminance of the background.
            luminance = fore_luminance + back_luminance
            return FontColorResolver.get_auto_color_from_back_luminance(luminance)

    @staticmethod
    def resolve_background_pattern_color(color: DrColor) -> DrColor:
        if color.is_empty:
            return FontColorResolver.__paper_color
        return color

    @overload
    def resolve_font_color(self, color: DrColor, /) -> DrColor: ...
    @overload
    def resolve_font_color(self, color: DrColor, defaultColor: DrColor, /) -> DrColor: ...
    def resolve_font_color(self, color: DrColor, defaultColor: DrColor = ..., /) -> DrColor:
        if defaultColor is ...:
            # If there is no background, assume it is white paper, make the color black.
            defaultColor = DrColor.Black

        if not color.is_empty:
            return color

        shading = stackextension.top(self.__shading_stack)

        # At the moment only Shading objects can be on the stack, but later
        # I might have backgrounds of VML shapes on the stack too.

        # If there is no background, use default color.
        if shading is None:
            return defaultColor
        return FontColorResolver.resolve_auto_font_color_on_shading(shading)

    @staticmethod
    def resolve_foreground_pattern_color(color: DrColor) -> DrColor:
        if color.is_empty:
            return DrColor.Black
        return color
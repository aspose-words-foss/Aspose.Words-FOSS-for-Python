from __future__ import annotations
from aspose.words_foss.model.text.emphasismark import EmphasisMark
from aspose.words_foss.model.text.texteffect import TextEffect
from aspose.words_foss.model.text.underline import Underline
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.formatting.charactercategory import CharacterCategory
    from aspose.words_foss.model.text.combinebrackets import CombineBrackets
    from aspose.words_foss.model.text.hyphenrule import HyphenRule
    from aspose.words_foss.model.text.linebreakclear import LineBreakClear
    from aspose.words_foss.model.text.rubyalignment import RubyAlignment
    from aspose.words_foss.model.text.runverticalalignment import RunVerticalAlignment
    from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore
    from aspose.words_foss.model.nrx.wordcolors.word97color import Word97Color
    from aspose.words_foss.model.nrx.wordcolors.wordcolorutil import color_to_word_97_color
    from aspose.words_foss.model.nrx.wordcolors.wordcolorutil import word_97_color_to_color
else:
    CharacterCategory = _lazy_import(globals(), 'CharacterCategory', 'aspose.words_foss.model.formatting.charactercategory', 'CharacterCategory')
    CombineBrackets = _lazy_import(globals(), 'CombineBrackets', 'aspose.words_foss.model.text.combinebrackets', 'CombineBrackets')
    HyphenRule = _lazy_import(globals(), 'HyphenRule', 'aspose.words_foss.model.text.hyphenrule', 'HyphenRule')
    LineBreakClear = _lazy_import(globals(), 'LineBreakClear', 'aspose.words_foss.model.text.linebreakclear', 'LineBreakClear')
    RubyAlignment = _lazy_import(globals(), 'RubyAlignment', 'aspose.words_foss.model.text.rubyalignment', 'RubyAlignment')
    RunVerticalAlignment = _lazy_import(globals(), 'RunVerticalAlignment', 'aspose.words_foss.model.text.runverticalalignment', 'RunVerticalAlignment')
    ThemeFontCore = _lazy_import(globals(), 'ThemeFontCore', 'aspose.words_foss.model.drawing.core.dml.themes.themefontcore', 'ThemeFontCore')
    Word97Color = _lazy_import(globals(), 'Word97Color', 'aspose.words_foss.model.nrx.wordcolors.word97color', 'Word97Color')
    color_to_word_97_color = _lazy_import(globals(), 'color_to_word_97_color', 'aspose.words_foss.model.nrx.wordcolors.wordcolorutil', 'color_to_word_97_color')
    word_97_color_to_color = _lazy_import(globals(), 'word_97_color_to_color', 'aspose.words_foss.model.nrx.wordcolors.wordcolorutil', 'word_97_color_to_color')


def break_to_xml(value: str, isDocx: bool) -> str:
    if value == '\x0c':
        return "page"
    if value == '\x0e':
        return "column"
    if value == '\x0b':
        return "textWrapping" if isDocx else "text-wrapping"
    return ""


def combine_brackets_to_xml(value: CombineBrackets) -> str:
    if value == CombineBrackets.Round:
        return "round"
    if value == CombineBrackets.Angle:
        return "angle"
    if value == CombineBrackets.Square:
        return "square"
    if value == CombineBrackets.Curly:
        return "curly"
    return ""


def emphasis_mark_to_xml(value: EmphasisMark, isDocx: bool) -> str:
    if value == EmphasisMark.OverWhiteCircle:
        return "circle"
    if value == EmphasisMark.OverComma:
        return "comma"
    if value == EmphasisMark.OverSolidCircle:
        return "dot"
    if value == EmphasisMark.UnderSolidCircle:
        return "underDot" if isDocx else "under-dot"
    return ""


def highlight_to_xml(value: DrColor, isDocx: bool) -> str:
    # First translate a .NET color into a Word 97 color and then translate into a string.
    color97 = color_to_word_97_color(value)

    if color97 == Word97Color.Auto:
        return "none"
    if color97 == Word97Color.White:
        return "white"
    if color97 == Word97Color.Yellow:
        return "yellow"
    if color97 == Word97Color.Green:
        return "green"
    if color97 == Word97Color.Cyan:
        return "cyan"
    if color97 == Word97Color.Magenta:
        return "magenta"
    if color97 == Word97Color.Blue:
        return "blue"
    if color97 == Word97Color.Red:
        return "red"
    if color97 == Word97Color.DarkBlue:
        return "darkBlue" if isDocx else "dark-blue"
    if color97 == Word97Color.DarkCyan:
        return "darkCyan" if isDocx else "dark-cyan"
    if color97 == Word97Color.DarkGreen:
        return "darkGreen" if isDocx else "dark-green"
    if color97 == Word97Color.DarkMagenta:
        return "darkMagenta" if isDocx else "dark-magenta"
    if color97 == Word97Color.DarkRed:
        return "darkRed" if isDocx else "dark-red"
    if color97 == Word97Color.DarkYellow:
        return "darkYellow" if isDocx else "dark-yellow"
    if color97 == Word97Color.DarkGray:
        return "darkGray" if isDocx else "dark-gray"
    if color97 == Word97Color.LightGray:
        return "lightGray" if isDocx else "light-gray"
    if color97 == Word97Color.Black:
        return "black"
    return "none"


def hint_to_xml(value: CharacterCategory, isDocx: bool) -> str:
    if value == CharacterCategory.FarEast:
        return "eastAsia" if isDocx else "fareast"
    if value == CharacterCategory.ComplexScript:
        return "cs"
    return "default"


def hyphen_rule_to_xml(value: HyphenRule) -> str:
    if value == HyphenRule.None_:
        return "none"
    if value == HyphenRule.Normal:
        return "normal"
    if value == HyphenRule.AddBefore:
        return "add-before"
    if value == HyphenRule.ChangeBefore:
        return "change-before"
    if value == HyphenRule.DeleteBefore:
        return "delete-before"
    if value == HyphenRule.ChangeAfter:
        return "change-after"
    if value == HyphenRule.DeleteAndChange:
        return "delete-and-change"
    return "none"


def line_break_clear_to_xml(value: LineBreakClear) -> str:
    if value == LineBreakClear.None_:
        return "none"
    if value == LineBreakClear.Left:
        return "left"
    if value == LineBreakClear.Right:
        return "right"
    if value == LineBreakClear.All:
        return "all"
    return ""


def ruby_alignment_to_xml(value: RubyAlignment) -> str:
    if value == RubyAlignment.Center:
        return "center"
    if value == RubyAlignment.DistributeLetter:
        return "distributeLetter"
    if value == RubyAlignment.DistributeSpace:
        return "distributeSpace"
    if value == RubyAlignment.Left:
        return "left"
    if value == RubyAlignment.Right:
        return "right"
    if value == RubyAlignment.RightVertical:
        return "rightVertical"
    return "center"


def run_vertical_alignment_to_xml(value: RunVerticalAlignment) -> str:
    if value == RunVerticalAlignment.Baseline:
        return "baseline"
    if value == RunVerticalAlignment.Superscript:
        return "superscript"
    if value == RunVerticalAlignment.Subscript:
        return "subscript"
    return "baseline"


def text_effect_to_xml(value: TextEffect, isDocx: bool) -> str:
    if value == TextEffect.BlinkingBackground:
        return "blinkBackground" if isDocx else "blink-background"
    if value == TextEffect.LasVegasLights:
        return "lights"
    if value == TextEffect.MarchingBlackAnts:
        return "antsBlack" if isDocx else "ants-black"
    if value == TextEffect.MarchingRedAnts:
        return "antsRed" if isDocx else "ants-red"
    if value == TextEffect.Shimmer:
        return "shimmer"
    if value == TextEffect.SparkleText:
        return "sparkle"
    return "none"


def theme_font_to_xml(value: ThemeFontCore) -> str:
    if value == ThemeFontCore.MajorAscii:
        return "majorAscii"
    if value == ThemeFontCore.MajorBidi:
        return "majorBidi"
    if value == ThemeFontCore.MajorEastAsia:
        return "majorEastAsia"
    if value == ThemeFontCore.MajorHAnsi:
        return "majorHAnsi"
    if value == ThemeFontCore.MinorAscii:
        return "minorAscii"
    if value == ThemeFontCore.MinorBidi:
        return "minorBidi"
    if value == ThemeFontCore.MinorEastAsia:
        return "minorEastAsia"
    if value == ThemeFontCore.MinorHAnsi:
        return "minorHAnsi"
    return ""


def underline_to_xml(value: Underline, isDocx: bool) -> str:
    if value == Underline.Single:
        return "single"
    if value == Underline.Words:
        return "words"
    if value == Underline.Double:
        return "double"
    if value == Underline.Thick:
        return "thick"
    if value == Underline.Dotted:
        return "dotted"
    if value == Underline.DottedHeavy:
        return "dottedHeavy" if isDocx else "dotted-heavy"
    if value == Underline.Dash:
        return "dash"
    if value == Underline.DashHeavy:
        return "dashedHeavy" if isDocx else "dashed-heavy"
    if value == Underline.DashLong:
        return "dashLong" if isDocx else "dash-long"
    if value == Underline.DashLongHeavy:
        return "dashLongHeavy" if isDocx else "dash-long-heavy"
    if value == Underline.DotDash:
        return "dotDash" if isDocx else "dot-dash"
    if value == Underline.DotDashHeavy:
        return "dashDotHeavy" if isDocx else "dash-dot-heavy"
    if value == Underline.DotDotDash:
        return "dotDotDash" if isDocx else "dot-dot-dash"
    if value == Underline.DotDotDashHeavy:
        return "dashDotDotHeavy" if isDocx else "dash-dot-dot-heavy"
    if value == Underline.Wavy:
        return "wave"
    if value == Underline.WavyHeavy:
        return "wavyHeavy" if isDocx else "wavy-heavy"
    if value == Underline.WavyDouble:
        return "wavyDouble" if isDocx else "wavy-double"
    return "none"


def xml_to_break(value: str) -> str:
    if value == "page":
        return '\x0c'
    if value == "column":
        return '\x0e'
    if value in ("textWrapping", "text-wrapping"):
        return '\x0b'
    return ' '


def xml_to_combine_brackets(value: str) -> CombineBrackets:
    if value == "round":
        return CombineBrackets.Round
    if value == "angle":
        return CombineBrackets.Angle
    if value == "square":
        return CombineBrackets.Square
    if value == "curly":
        return CombineBrackets.Curly
    return CombineBrackets.None_


def xml_to_emphasis_mark(value: str) -> EmphasisMark:
    if value == "circle":
        return EmphasisMark.OverWhiteCircle
    if value == "comma":
        return EmphasisMark.OverComma
    if value == "dot":
        return EmphasisMark.OverSolidCircle
    if value in ("underDot", "under-dot"):
        return EmphasisMark.UnderSolidCircle
    return EmphasisMark.None_


def xml_to_highlight(value: str) -> DrColor:
    # Highlight colors are limited to 16 colors (we call this Word 97 colors).
    # First translate a string into a Word 97 color and then translate to .NET color.
    # Unknown strings and "none" give Auto, the default of the switch.
    color97 = Word97Color.Auto
    if value == "white":
        color97 = Word97Color.White
    elif value == "yellow":
        color97 = Word97Color.Yellow
    elif value == "green":
        color97 = Word97Color.Green
    elif value == "cyan":
        color97 = Word97Color.Cyan
    elif value == "magenta":
        color97 = Word97Color.Magenta
    elif value == "blue":
        color97 = Word97Color.Blue
    elif value == "red":
        color97 = Word97Color.Red
    elif value in ("darkBlue", "dark-blue"):
        color97 = Word97Color.DarkBlue
    elif value in ("darkCyan", "dark-cyan"):
        color97 = Word97Color.DarkCyan
    elif value in ("darkGreen", "dark-green"):
        color97 = Word97Color.DarkGreen
    elif value in ("darkMagenta", "dark-magenta"):
        color97 = Word97Color.DarkMagenta
    elif value in ("darkRed", "dark-red"):
        color97 = Word97Color.DarkRed
    elif value in ("darkYellow", "dark-yellow"):
        color97 = Word97Color.DarkYellow
    elif value in ("darkGray", "dark-gray"):
        color97 = Word97Color.DarkGray
    elif value in ("lightGray", "light-gray"):
        color97 = Word97Color.LightGray
    elif value == "black":
        color97 = Word97Color.Black

    return word_97_color_to_color(color97)


def xml_to_hint(value: str) -> CharacterCategory:
    if value in ("eastAsia", "fareast"):
        return CharacterCategory.FarEast
    if value == "cs":
        return CharacterCategory.ComplexScript
    return CharacterCategory.Other


def xml_to_hyphen_rule(value: str) -> HyphenRule:
    if value == "none":
        return HyphenRule.None_
    if value == "normal":
        return HyphenRule.Normal
    if value == "add-before":
        return HyphenRule.AddBefore
    if value == "change-before":
        return HyphenRule.ChangeBefore
    if value == "delete-before":
        return HyphenRule.DeleteBefore
    if value == "change-after":
        return HyphenRule.ChangeAfter
    if value == "delete-and-change":
        return HyphenRule.DeleteAndChange
    return HyphenRule.None_


def xml_to_line_break_clear(value: str) -> LineBreakClear:
    if value == "none":
        return LineBreakClear.None_
    if value == "left":
        return LineBreakClear.Left
    if value == "right":
        return LineBreakClear.Right
    if value == "all":
        return LineBreakClear.All
    return LineBreakClear.None_


def xml_to_ruby_alignment(value: str) -> RubyAlignment:
    if value == "center":
        return RubyAlignment.Center
    if value == "distributeLetter":
        return RubyAlignment.DistributeLetter
    if value == "distributeSpace":
        return RubyAlignment.DistributeSpace
    if value == "left":
        return RubyAlignment.Left
    if value == "right":
        return RubyAlignment.Right
    if value == "rightVertical":
        return RubyAlignment.RightVertical
    return RubyAlignment.Center


def xml_to_run_vertical_alignment(value: str) -> RunVerticalAlignment:
    if value == "baseline":
        return RunVerticalAlignment.Baseline
    if value == "superscript":
        return RunVerticalAlignment.Superscript
    if value == "subscript":
        return RunVerticalAlignment.Subscript
    return RunVerticalAlignment.Baseline


def xml_to_text_effect(value: str) -> TextEffect:
    if value in ("blinkBackground", "blink-background"):
        return TextEffect.BlinkingBackground
    if value == "lights":
        return TextEffect.LasVegasLights
    if value in ("antsBlack", "ants-black"):
        return TextEffect.MarchingBlackAnts
    if value in ("antsRed", "ants-red"):
        return TextEffect.MarchingRedAnts
    if value == "shimmer":
        return TextEffect.Shimmer
    if value == "sparkle":
        return TextEffect.SparkleText
    return TextEffect.None_


def xml_to_theme_font(value: str) -> ThemeFontCore:
    if value == "majorAscii":
        return ThemeFontCore.MajorAscii
    if value == "majorBidi":
        return ThemeFontCore.MajorBidi
    if value == "majorEastAsia":
        return ThemeFontCore.MajorEastAsia
    if value == "majorHAnsi":
        return ThemeFontCore.MajorHAnsi
    if value == "minorAscii":
        return ThemeFontCore.MinorAscii
    if value == "minorBidi":
        return ThemeFontCore.MinorBidi
    if value == "minorEastAsia":
        return ThemeFontCore.MinorEastAsia
    if value == "minorHAnsi":
        return ThemeFontCore.MinorHAnsi
    return ThemeFontCore.None_


def xml_to_underline(value: str) -> Underline:
    if value == "single":
        return Underline.Single
    if value == "words":
        return Underline.Words
    if value == "double":
        return Underline.Double
    if value == "thick":
        return Underline.Thick
    if value == "dotted":
        return Underline.Dotted
    if value in ("dotted-heavy", "dottedHeavy"):
        return Underline.DottedHeavy
    if value == "dash":
        return Underline.Dash
    if value in ("dashed-heavy", "dashedHeavy"):
        return Underline.DashHeavy
    if value in ("dash-long", "dashLong"):
        return Underline.DashLong
    if value in ("dash-long-heavy", "dashLongHeavy"):
        return Underline.DashLongHeavy
    if value in ("dot-dash", "dotDash"):
        return Underline.DotDash
    if value in ("dash-dot-heavy", "dashDotHeavy"):
        return Underline.DotDashHeavy
    if value in ("dot-dot-dash", "dotDotDash"):
        return Underline.DotDotDash
    if value in ("dash-dot-dot-heavy", "dashDotDotHeavy"):
        return Underline.DotDotDashHeavy
    if value == "wave":
        return Underline.Wavy
    if value in ("wavy-heavy", "wavyHeavy"):
        return Underline.WavyHeavy
    if value in ("wavy-double", "wavyDouble"):
        return Underline.WavyDouble
    return Underline.None_
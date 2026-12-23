from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.background.cssbackgroundattachmentpropertydef import CssBackgroundAttachmentPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.background.cssbackgroundcolorpropertydef import CssBackgroundColorPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.background.cssbackgroundimagepropertydef import CssBackgroundImagePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.background.cssbackgroundpositionpropertydef import CssBackgroundPositionPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.background.cssbackgroundrepeatpropertydef import CssBackgroundRepeatPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.background.cssbackgroundpropertydef import CssBackgroundPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmarginleftpropertydef import CssMarginLeftPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmarginrightpropertydef import CssMarginRightPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmargintoppropertydef import CssMarginTopPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmarginbottompropertydef import CssMarginBottomPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.padding.csspaddingleftpropertydef import CssPaddingLeftPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.padding.csspaddingrightpropertydef import CssPaddingRightPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.padding.csspaddingtoppropertydef import CssPaddingTopPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.padding.csspaddingbottompropertydef import CssPaddingBottomPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.padding.cssawpaddingtoppropertydef import CssAWPaddingTopPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.padding.cssawpaddingrightpropertydef import CssAWPaddingRightPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.padding.cssawpaddingbottompropertydef import CssAWPaddingBottomPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.padding.cssawpaddingleftpropertydef import CssAWPaddingLeftPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.liststyle.cssliststyletypepropertydef import CssListStyleTypePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.liststyle.cssliststylepositionpropertydef import CssListStylePositionPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.liststyle.cssliststyleimagepropertydef import CssListStyleImagePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.liststyle.cssliststylepropertydef import CssListStylePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.csscolorpropertydef import CssColorPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssdirectionpropertydef import CssDirectionPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssorphanspropertydef import CssOrphansPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.csspagebreakinsidepropertydef import CssPageBreakInsidePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.csspagebreakafterpropertydef import CssPageBreakAfterPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.csspagebreakbeforepropertydef import CssPageBreakBeforePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.text.csstextalignpropertydef import CssTextAlignPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.text.csstextindentpropertydef import CssTextIndentPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.csswidowspropertydef import CssWidowsPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.csswritingmodepropertydef import CssWritingModePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmarginpropertydef import CssMarginPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.padding.csspaddingpropertydef import CssPaddingPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssunicodebidipropertydef import CssUnicodeBidiPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssverticalalignpropertydef import CssVerticalAlignPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssfloatpropertydef import CssFloatPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.csswidthpropertydef import CssWidthPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssminwidthpropertydef import CssMinWidthPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssmaxwidthpropertydef import CssMaxWidthPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssclearpropertydef import CssClearPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.csscaptionsidepropertydef import CssCaptionSidePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssbordercollapsepropertydef import CssBorderCollapsePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssheightpropertydef import CssHeightPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssminheightpropertydef import CssMinHeightPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssmaxheightpropertydef import CssMaxHeightPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssborderspacingpropertydef import CssBorderSpacingPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.csswhitespacepropertydef import CssWhiteSpacePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.csstransformpropertydef import CssTransformPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.text.csstexttransformpropertydef import CssTextTransformPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.text.csstextdecorationpropertydef import CssTextDecorationPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssdisplaypropertydef import CssDisplayPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssletterspacingpropertydef import CssLetterSpacingPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssboxsizingpropertydef import CssBoxSizingPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssvisibilitypropertydef import CssVisibilityPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssrubyalignpropertydef import CssRubyAlignPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.page.csspagepropertydef import CssPagePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.page.csspagesizepropertydef import CssPageSizePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.font.cssfontsizepropertydef import CssFontSizePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.font.cssfontfamilypropertydef import CssFontFamilyPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.font.cssfontweightpropertydef import CssFontWeightPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.font.cssfontstylepropertydef import CssFontStylePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.font.cssfontvariantpropertydef import CssFontVariantPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.csslineheightpropertydef import CssLineHeightPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.font.cssfontpropertydef import CssFontPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.shorthand.cssbordertoppropertydef import CssBorderTopPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.shorthand.cssborderrightpropertydef import CssBorderRightPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.shorthand.cssborderbottompropertydef import CssBorderBottomPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.shorthand.cssborderleftpropertydef import CssBorderLeftPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.shorthand.cssborderpropertydef import CssBorderPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.width.cssborderwidthpropertydef import CssBorderWidthPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.width.cssbordertopwidthpropertydef import CssBorderTopWidthPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.width.cssborderrightwidthpropertydef import CssBorderRightWidthPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.width.cssborderbottomwidthpropertydef import CssBorderBottomWidthPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.width.cssborderleftwidthpropertydef import CssBorderLeftWidthPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.color.cssbordercolorpropertydef import CssBorderColorPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.color.cssbordertopcolorpropertydef import CssBorderTopColorPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.color.cssborderrightcolorpropertydef import CssBorderRightColorPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.color.cssborderbottomcolorpropertydef import CssBorderBottomColorPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.color.cssborderleftcolorpropertydef import CssBorderLeftColorPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.style.cssborderstylepropertydef import CssBorderStylePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.style.cssbordertopstylepropertydef import CssBorderTopStylePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.style.cssborderrightstylepropertydef import CssBorderRightStylePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.style.cssborderbottomstylepropertydef import CssBorderBottomStylePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.style.cssborderleftstylepropertydef import CssBorderLeftStylePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.shorthand.cssawbordertoppropertydef import CssAWBorderTopPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.shorthand.cssawborderrightpropertydef import CssAWBorderRightPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.shorthand.cssawborderbottompropertydef import CssAWBorderBottomPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.shorthand.cssawborderleftpropertydef import CssAWBorderLeftPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.shorthand.cssawborderpropertydef import CssAWBorderPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.width.cssawborderwidthpropertydef import CssAWBorderWidthPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.width.cssawbordertopwidthpropertydef import CssAWBorderTopWidthPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.width.cssawborderrightwidthpropertydef import CssAWBorderRightWidthPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.width.cssawborderbottomwidthpropertydef import CssAWBorderBottomWidthPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.width.cssawborderleftwidthpropertydef import CssAWBorderLeftWidthPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.style.cssawborderstylepropertydef import CssAWBorderStylePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.style.cssawbordertopstylepropertydef import CssAWBorderTopStylePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.style.cssawborderrightstylepropertydef import CssAWBorderRightStylePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.style.cssawborderbottomstylepropertydef import CssAWBorderBottomStylePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.style.cssawborderleftstylepropertydef import CssAWBorderLeftStylePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.color.cssawbordercolorpropertydef import CssAWBorderColorPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.color.cssawbordertopcolorpropertydef import CssAWBorderTopColorPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.color.cssawborderrightcolorpropertydef import CssAWBorderRightColorPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.color.cssawborderbottomcolorpropertydef import CssAWBorderBottomColorPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.color.cssawborderleftcolorpropertydef import CssAWBorderLeftColorPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.insideborders.shorthand.cssawborderinsidehpropertydef import CssAWBorderInsideHPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.insideborders.shorthand.cssawborderinsidevpropertydef import CssAWBorderInsideVPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.insideborders.width.cssawborderinsidehwidthpropertydef import CssAWBorderInsideHWidthPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.insideborders.width.cssawborderinsidevwidthpropertydef import CssAWBorderInsideVWidthPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.insideborders.style.cssawborderinsidehstylepropertydef import CssAWBorderInsideHStylePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.insideborders.style.cssawborderinsidevstylepropertydef import CssAWBorderInsideVStylePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.insideborders.color.cssawborderinsidehcolorpropertydef import CssAWBorderInsideHColorPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.insideborders.color.cssawborderinsidevcolorpropertydef import CssAWBorderInsideVColorPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.cssawoutlinelevelpropertydef import CssAWOutlineLevelPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.csscontentpropertydef import CssContentPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.csssrcpropertydef import CssSrcPropertyDef
    from aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssstrokepropertydef import CssStrokePropertyDef
    from aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssstrokewidthpropertydef import CssStrokeWidthPropertyDef
    from aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssstrokedasharraypropertydef import CssStrokeDasharrayPropertyDef
    from aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssstrokemiterlimitpropertydef import CssStrokeMiterlimitPropertyDef
    from aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssstrokelinecappropertydef import CssStrokeLineCapPropertyDef
    from aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssstrokelinejoinpropertydef import CssStrokeLineJoinPropertyDef
    from aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssfillpropertydef import CssFillPropertyDef
    from aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssfillopacitypropertydef import CssFillOpacityPropertyDef
    from aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssfillrulepropertydef import CssFillRulePropertyDef
    from aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssopacitypropertydef import CssOpacityPropertyDef
    from aspose.words_foss.rw.html.css.properties.svgpropertydefs.csstextanchorpropertydef import CssTextAnchorPropertyDef
    from aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssstrokedashoffsetpropertydef import CssStrokeDashOffsetPropertyDef
    from aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssbaselineshiftpropertydef import CssBaseLineShiftPropertyDef
    from aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssdominantbaselinepropertydef import CssDominantBaseLinePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsoansifontsizepropertydef import CssMsoAnsiFontSizePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsoansifontstylepropertydef import CssMsoAnsiFontStylePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsoansifontweightpropertydef import CssMsoAnsiFontWeightPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsoansilanguagepropertydef import CssMsoAnsiLanguagePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsoasciifontfamilypropertydef import CssMsoAsciiFontFamilyPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsoasciithemefontpropertydef import CssMsoAsciiThemeFontPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsobidifontfamilypropertydef import CssMsoBidiFontFamilyPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsobidifontsizepropertydef import CssMsoBidiFontSizePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsobidifontstylepropertydef import CssMsoBidiFontStylePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsobidifontweightpropertydef import CssMsoBidiFontWeightPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsobidilanguagepropertydef import CssMsoBidiLanguagePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsobidithemefontpropertydef import CssMsoBidiThemeFontPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsocoloraltpropertydef import CssMsoColorAltPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsofareastfontfamilypropertydef import CssMsoFareastFontFamilyPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsofareastlanguagepropertydef import CssMsoFareastLanguagePropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsofareastthemefontpropertydef import CssMsoFareastThemeFontPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsofontkerningpropertydef import CssMsoFontKerningPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsohansifontfamilypropertydef import CssMsoHansiFontFamilyPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsohansithemefontpropertydef import CssMsoHansiThemeFontPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsonoproofpropertydef import CssMsoNoProofPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsooutlinelevelpropertydef import CssMsoOutlineLevelPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsopaginationpropertydef import CssMsoPaginationPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmsoparamarginbottompropertydef import CssMsoParaMarginBottomPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmsoparamarginleftpropertydef import CssMsoParaMarginLeftPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmsoparamarginpropertydef import CssMsoParaMarginPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmsoparamarginrightpropertydef import CssMsoParaMarginRightPropertyDef
    from aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmsoparamargintoppropertydef import CssMsoParaMarginTopPropertyDef
else:
    CssBackgroundAttachmentPropertyDef = _lazy_import(globals(), 'CssBackgroundAttachmentPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.background.cssbackgroundattachmentpropertydef', 'CssBackgroundAttachmentPropertyDef')
    CssBackgroundColorPropertyDef = _lazy_import(globals(), 'CssBackgroundColorPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.background.cssbackgroundcolorpropertydef', 'CssBackgroundColorPropertyDef')
    CssBackgroundImagePropertyDef = _lazy_import(globals(), 'CssBackgroundImagePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.background.cssbackgroundimagepropertydef', 'CssBackgroundImagePropertyDef')
    CssBackgroundPositionPropertyDef = _lazy_import(globals(), 'CssBackgroundPositionPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.background.cssbackgroundpositionpropertydef', 'CssBackgroundPositionPropertyDef')
    CssBackgroundRepeatPropertyDef = _lazy_import(globals(), 'CssBackgroundRepeatPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.background.cssbackgroundrepeatpropertydef', 'CssBackgroundRepeatPropertyDef')
    CssBackgroundPropertyDef = _lazy_import(globals(), 'CssBackgroundPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.background.cssbackgroundpropertydef', 'CssBackgroundPropertyDef')
    CssMarginLeftPropertyDef = _lazy_import(globals(), 'CssMarginLeftPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmarginleftpropertydef', 'CssMarginLeftPropertyDef')
    CssMarginRightPropertyDef = _lazy_import(globals(), 'CssMarginRightPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmarginrightpropertydef', 'CssMarginRightPropertyDef')
    CssMarginTopPropertyDef = _lazy_import(globals(), 'CssMarginTopPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmargintoppropertydef', 'CssMarginTopPropertyDef')
    CssMarginBottomPropertyDef = _lazy_import(globals(), 'CssMarginBottomPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmarginbottompropertydef', 'CssMarginBottomPropertyDef')
    CssPaddingLeftPropertyDef = _lazy_import(globals(), 'CssPaddingLeftPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.padding.csspaddingleftpropertydef', 'CssPaddingLeftPropertyDef')
    CssPaddingRightPropertyDef = _lazy_import(globals(), 'CssPaddingRightPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.padding.csspaddingrightpropertydef', 'CssPaddingRightPropertyDef')
    CssPaddingTopPropertyDef = _lazy_import(globals(), 'CssPaddingTopPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.padding.csspaddingtoppropertydef', 'CssPaddingTopPropertyDef')
    CssPaddingBottomPropertyDef = _lazy_import(globals(), 'CssPaddingBottomPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.padding.csspaddingbottompropertydef', 'CssPaddingBottomPropertyDef')
    CssAWPaddingTopPropertyDef = _lazy_import(globals(), 'CssAWPaddingTopPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.padding.cssawpaddingtoppropertydef', 'CssAWPaddingTopPropertyDef')
    CssAWPaddingRightPropertyDef = _lazy_import(globals(), 'CssAWPaddingRightPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.padding.cssawpaddingrightpropertydef', 'CssAWPaddingRightPropertyDef')
    CssAWPaddingBottomPropertyDef = _lazy_import(globals(), 'CssAWPaddingBottomPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.padding.cssawpaddingbottompropertydef', 'CssAWPaddingBottomPropertyDef')
    CssAWPaddingLeftPropertyDef = _lazy_import(globals(), 'CssAWPaddingLeftPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.padding.cssawpaddingleftpropertydef', 'CssAWPaddingLeftPropertyDef')
    CssListStyleTypePropertyDef = _lazy_import(globals(), 'CssListStyleTypePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.liststyle.cssliststyletypepropertydef', 'CssListStyleTypePropertyDef')
    CssListStylePositionPropertyDef = _lazy_import(globals(), 'CssListStylePositionPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.liststyle.cssliststylepositionpropertydef', 'CssListStylePositionPropertyDef')
    CssListStyleImagePropertyDef = _lazy_import(globals(), 'CssListStyleImagePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.liststyle.cssliststyleimagepropertydef', 'CssListStyleImagePropertyDef')
    CssListStylePropertyDef = _lazy_import(globals(), 'CssListStylePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.liststyle.cssliststylepropertydef', 'CssListStylePropertyDef')
    CssColorPropertyDef = _lazy_import(globals(), 'CssColorPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.csscolorpropertydef', 'CssColorPropertyDef')
    CssDirectionPropertyDef = _lazy_import(globals(), 'CssDirectionPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssdirectionpropertydef', 'CssDirectionPropertyDef')
    CssOrphansPropertyDef = _lazy_import(globals(), 'CssOrphansPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssorphanspropertydef', 'CssOrphansPropertyDef')
    CssPageBreakInsidePropertyDef = _lazy_import(globals(), 'CssPageBreakInsidePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.csspagebreakinsidepropertydef', 'CssPageBreakInsidePropertyDef')
    CssPageBreakAfterPropertyDef = _lazy_import(globals(), 'CssPageBreakAfterPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.csspagebreakafterpropertydef', 'CssPageBreakAfterPropertyDef')
    CssPageBreakBeforePropertyDef = _lazy_import(globals(), 'CssPageBreakBeforePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.csspagebreakbeforepropertydef', 'CssPageBreakBeforePropertyDef')
    CssTextAlignPropertyDef = _lazy_import(globals(), 'CssTextAlignPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.text.csstextalignpropertydef', 'CssTextAlignPropertyDef')
    CssTextIndentPropertyDef = _lazy_import(globals(), 'CssTextIndentPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.text.csstextindentpropertydef', 'CssTextIndentPropertyDef')
    CssWidowsPropertyDef = _lazy_import(globals(), 'CssWidowsPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.csswidowspropertydef', 'CssWidowsPropertyDef')
    CssWritingModePropertyDef = _lazy_import(globals(), 'CssWritingModePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.csswritingmodepropertydef', 'CssWritingModePropertyDef')
    CssMarginPropertyDef = _lazy_import(globals(), 'CssMarginPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmarginpropertydef', 'CssMarginPropertyDef')
    CssPaddingPropertyDef = _lazy_import(globals(), 'CssPaddingPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.padding.csspaddingpropertydef', 'CssPaddingPropertyDef')
    CssUnicodeBidiPropertyDef = _lazy_import(globals(), 'CssUnicodeBidiPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssunicodebidipropertydef', 'CssUnicodeBidiPropertyDef')
    CssVerticalAlignPropertyDef = _lazy_import(globals(), 'CssVerticalAlignPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssverticalalignpropertydef', 'CssVerticalAlignPropertyDef')
    CssFloatPropertyDef = _lazy_import(globals(), 'CssFloatPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssfloatpropertydef', 'CssFloatPropertyDef')
    CssWidthPropertyDef = _lazy_import(globals(), 'CssWidthPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.csswidthpropertydef', 'CssWidthPropertyDef')
    CssMinWidthPropertyDef = _lazy_import(globals(), 'CssMinWidthPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssminwidthpropertydef', 'CssMinWidthPropertyDef')
    CssMaxWidthPropertyDef = _lazy_import(globals(), 'CssMaxWidthPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssmaxwidthpropertydef', 'CssMaxWidthPropertyDef')
    CssClearPropertyDef = _lazy_import(globals(), 'CssClearPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssclearpropertydef', 'CssClearPropertyDef')
    CssCaptionSidePropertyDef = _lazy_import(globals(), 'CssCaptionSidePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.csscaptionsidepropertydef', 'CssCaptionSidePropertyDef')
    CssBorderCollapsePropertyDef = _lazy_import(globals(), 'CssBorderCollapsePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssbordercollapsepropertydef', 'CssBorderCollapsePropertyDef')
    CssHeightPropertyDef = _lazy_import(globals(), 'CssHeightPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssheightpropertydef', 'CssHeightPropertyDef')
    CssMinHeightPropertyDef = _lazy_import(globals(), 'CssMinHeightPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssminheightpropertydef', 'CssMinHeightPropertyDef')
    CssMaxHeightPropertyDef = _lazy_import(globals(), 'CssMaxHeightPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssmaxheightpropertydef', 'CssMaxHeightPropertyDef')
    CssBorderSpacingPropertyDef = _lazy_import(globals(), 'CssBorderSpacingPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssborderspacingpropertydef', 'CssBorderSpacingPropertyDef')
    CssWhiteSpacePropertyDef = _lazy_import(globals(), 'CssWhiteSpacePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.csswhitespacepropertydef', 'CssWhiteSpacePropertyDef')
    CssTransformPropertyDef = _lazy_import(globals(), 'CssTransformPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.csstransformpropertydef', 'CssTransformPropertyDef')
    CssTextTransformPropertyDef = _lazy_import(globals(), 'CssTextTransformPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.text.csstexttransformpropertydef', 'CssTextTransformPropertyDef')
    CssTextDecorationPropertyDef = _lazy_import(globals(), 'CssTextDecorationPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.text.csstextdecorationpropertydef', 'CssTextDecorationPropertyDef')
    CssDisplayPropertyDef = _lazy_import(globals(), 'CssDisplayPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssdisplaypropertydef', 'CssDisplayPropertyDef')
    CssLetterSpacingPropertyDef = _lazy_import(globals(), 'CssLetterSpacingPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssletterspacingpropertydef', 'CssLetterSpacingPropertyDef')
    CssBoxSizingPropertyDef = _lazy_import(globals(), 'CssBoxSizingPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssboxsizingpropertydef', 'CssBoxSizingPropertyDef')
    CssVisibilityPropertyDef = _lazy_import(globals(), 'CssVisibilityPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssvisibilitypropertydef', 'CssVisibilityPropertyDef')
    CssRubyAlignPropertyDef = _lazy_import(globals(), 'CssRubyAlignPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.cssrubyalignpropertydef', 'CssRubyAlignPropertyDef')
    CssPagePropertyDef = _lazy_import(globals(), 'CssPagePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.page.csspagepropertydef', 'CssPagePropertyDef')
    CssPageSizePropertyDef = _lazy_import(globals(), 'CssPageSizePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.page.csspagesizepropertydef', 'CssPageSizePropertyDef')
    CssFontSizePropertyDef = _lazy_import(globals(), 'CssFontSizePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.font.cssfontsizepropertydef', 'CssFontSizePropertyDef')
    CssFontFamilyPropertyDef = _lazy_import(globals(), 'CssFontFamilyPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.font.cssfontfamilypropertydef', 'CssFontFamilyPropertyDef')
    CssFontWeightPropertyDef = _lazy_import(globals(), 'CssFontWeightPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.font.cssfontweightpropertydef', 'CssFontWeightPropertyDef')
    CssFontStylePropertyDef = _lazy_import(globals(), 'CssFontStylePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.font.cssfontstylepropertydef', 'CssFontStylePropertyDef')
    CssFontVariantPropertyDef = _lazy_import(globals(), 'CssFontVariantPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.font.cssfontvariantpropertydef', 'CssFontVariantPropertyDef')
    CssLineHeightPropertyDef = _lazy_import(globals(), 'CssLineHeightPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.csslineheightpropertydef', 'CssLineHeightPropertyDef')
    CssFontPropertyDef = _lazy_import(globals(), 'CssFontPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.font.cssfontpropertydef', 'CssFontPropertyDef')
    CssBorderTopPropertyDef = _lazy_import(globals(), 'CssBorderTopPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.shorthand.cssbordertoppropertydef', 'CssBorderTopPropertyDef')
    CssBorderRightPropertyDef = _lazy_import(globals(), 'CssBorderRightPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.shorthand.cssborderrightpropertydef', 'CssBorderRightPropertyDef')
    CssBorderBottomPropertyDef = _lazy_import(globals(), 'CssBorderBottomPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.shorthand.cssborderbottompropertydef', 'CssBorderBottomPropertyDef')
    CssBorderLeftPropertyDef = _lazy_import(globals(), 'CssBorderLeftPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.shorthand.cssborderleftpropertydef', 'CssBorderLeftPropertyDef')
    CssBorderPropertyDef = _lazy_import(globals(), 'CssBorderPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.shorthand.cssborderpropertydef', 'CssBorderPropertyDef')
    CssBorderWidthPropertyDef = _lazy_import(globals(), 'CssBorderWidthPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.width.cssborderwidthpropertydef', 'CssBorderWidthPropertyDef')
    CssBorderTopWidthPropertyDef = _lazy_import(globals(), 'CssBorderTopWidthPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.width.cssbordertopwidthpropertydef', 'CssBorderTopWidthPropertyDef')
    CssBorderRightWidthPropertyDef = _lazy_import(globals(), 'CssBorderRightWidthPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.width.cssborderrightwidthpropertydef', 'CssBorderRightWidthPropertyDef')
    CssBorderBottomWidthPropertyDef = _lazy_import(globals(), 'CssBorderBottomWidthPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.width.cssborderbottomwidthpropertydef', 'CssBorderBottomWidthPropertyDef')
    CssBorderLeftWidthPropertyDef = _lazy_import(globals(), 'CssBorderLeftWidthPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.width.cssborderleftwidthpropertydef', 'CssBorderLeftWidthPropertyDef')
    CssBorderColorPropertyDef = _lazy_import(globals(), 'CssBorderColorPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.color.cssbordercolorpropertydef', 'CssBorderColorPropertyDef')
    CssBorderTopColorPropertyDef = _lazy_import(globals(), 'CssBorderTopColorPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.color.cssbordertopcolorpropertydef', 'CssBorderTopColorPropertyDef')
    CssBorderRightColorPropertyDef = _lazy_import(globals(), 'CssBorderRightColorPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.color.cssborderrightcolorpropertydef', 'CssBorderRightColorPropertyDef')
    CssBorderBottomColorPropertyDef = _lazy_import(globals(), 'CssBorderBottomColorPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.color.cssborderbottomcolorpropertydef', 'CssBorderBottomColorPropertyDef')
    CssBorderLeftColorPropertyDef = _lazy_import(globals(), 'CssBorderLeftColorPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.color.cssborderleftcolorpropertydef', 'CssBorderLeftColorPropertyDef')
    CssBorderStylePropertyDef = _lazy_import(globals(), 'CssBorderStylePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.style.cssborderstylepropertydef', 'CssBorderStylePropertyDef')
    CssBorderTopStylePropertyDef = _lazy_import(globals(), 'CssBorderTopStylePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.style.cssbordertopstylepropertydef', 'CssBorderTopStylePropertyDef')
    CssBorderRightStylePropertyDef = _lazy_import(globals(), 'CssBorderRightStylePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.style.cssborderrightstylepropertydef', 'CssBorderRightStylePropertyDef')
    CssBorderBottomStylePropertyDef = _lazy_import(globals(), 'CssBorderBottomStylePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.style.cssborderbottomstylepropertydef', 'CssBorderBottomStylePropertyDef')
    CssBorderLeftStylePropertyDef = _lazy_import(globals(), 'CssBorderLeftStylePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.borders.style.cssborderleftstylepropertydef', 'CssBorderLeftStylePropertyDef')
    CssAWBorderTopPropertyDef = _lazy_import(globals(), 'CssAWBorderTopPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.shorthand.cssawbordertoppropertydef', 'CssAWBorderTopPropertyDef')
    CssAWBorderRightPropertyDef = _lazy_import(globals(), 'CssAWBorderRightPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.shorthand.cssawborderrightpropertydef', 'CssAWBorderRightPropertyDef')
    CssAWBorderBottomPropertyDef = _lazy_import(globals(), 'CssAWBorderBottomPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.shorthand.cssawborderbottompropertydef', 'CssAWBorderBottomPropertyDef')
    CssAWBorderLeftPropertyDef = _lazy_import(globals(), 'CssAWBorderLeftPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.shorthand.cssawborderleftpropertydef', 'CssAWBorderLeftPropertyDef')
    CssAWBorderPropertyDef = _lazy_import(globals(), 'CssAWBorderPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.shorthand.cssawborderpropertydef', 'CssAWBorderPropertyDef')
    CssAWBorderWidthPropertyDef = _lazy_import(globals(), 'CssAWBorderWidthPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.width.cssawborderwidthpropertydef', 'CssAWBorderWidthPropertyDef')
    CssAWBorderTopWidthPropertyDef = _lazy_import(globals(), 'CssAWBorderTopWidthPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.width.cssawbordertopwidthpropertydef', 'CssAWBorderTopWidthPropertyDef')
    CssAWBorderRightWidthPropertyDef = _lazy_import(globals(), 'CssAWBorderRightWidthPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.width.cssawborderrightwidthpropertydef', 'CssAWBorderRightWidthPropertyDef')
    CssAWBorderBottomWidthPropertyDef = _lazy_import(globals(), 'CssAWBorderBottomWidthPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.width.cssawborderbottomwidthpropertydef', 'CssAWBorderBottomWidthPropertyDef')
    CssAWBorderLeftWidthPropertyDef = _lazy_import(globals(), 'CssAWBorderLeftWidthPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.width.cssawborderleftwidthpropertydef', 'CssAWBorderLeftWidthPropertyDef')
    CssAWBorderStylePropertyDef = _lazy_import(globals(), 'CssAWBorderStylePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.style.cssawborderstylepropertydef', 'CssAWBorderStylePropertyDef')
    CssAWBorderTopStylePropertyDef = _lazy_import(globals(), 'CssAWBorderTopStylePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.style.cssawbordertopstylepropertydef', 'CssAWBorderTopStylePropertyDef')
    CssAWBorderRightStylePropertyDef = _lazy_import(globals(), 'CssAWBorderRightStylePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.style.cssawborderrightstylepropertydef', 'CssAWBorderRightStylePropertyDef')
    CssAWBorderBottomStylePropertyDef = _lazy_import(globals(), 'CssAWBorderBottomStylePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.style.cssawborderbottomstylepropertydef', 'CssAWBorderBottomStylePropertyDef')
    CssAWBorderLeftStylePropertyDef = _lazy_import(globals(), 'CssAWBorderLeftStylePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.style.cssawborderleftstylepropertydef', 'CssAWBorderLeftStylePropertyDef')
    CssAWBorderColorPropertyDef = _lazy_import(globals(), 'CssAWBorderColorPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.color.cssawbordercolorpropertydef', 'CssAWBorderColorPropertyDef')
    CssAWBorderTopColorPropertyDef = _lazy_import(globals(), 'CssAWBorderTopColorPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.color.cssawbordertopcolorpropertydef', 'CssAWBorderTopColorPropertyDef')
    CssAWBorderRightColorPropertyDef = _lazy_import(globals(), 'CssAWBorderRightColorPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.color.cssawborderrightcolorpropertydef', 'CssAWBorderRightColorPropertyDef')
    CssAWBorderBottomColorPropertyDef = _lazy_import(globals(), 'CssAWBorderBottomColorPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.color.cssawborderbottomcolorpropertydef', 'CssAWBorderBottomColorPropertyDef')
    CssAWBorderLeftColorPropertyDef = _lazy_import(globals(), 'CssAWBorderLeftColorPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.borders.color.cssawborderleftcolorpropertydef', 'CssAWBorderLeftColorPropertyDef')
    CssAWBorderInsideHPropertyDef = _lazy_import(globals(), 'CssAWBorderInsideHPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.insideborders.shorthand.cssawborderinsidehpropertydef', 'CssAWBorderInsideHPropertyDef')
    CssAWBorderInsideVPropertyDef = _lazy_import(globals(), 'CssAWBorderInsideVPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.insideborders.shorthand.cssawborderinsidevpropertydef', 'CssAWBorderInsideVPropertyDef')
    CssAWBorderInsideHWidthPropertyDef = _lazy_import(globals(), 'CssAWBorderInsideHWidthPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.insideborders.width.cssawborderinsidehwidthpropertydef', 'CssAWBorderInsideHWidthPropertyDef')
    CssAWBorderInsideVWidthPropertyDef = _lazy_import(globals(), 'CssAWBorderInsideVWidthPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.insideborders.width.cssawborderinsidevwidthpropertydef', 'CssAWBorderInsideVWidthPropertyDef')
    CssAWBorderInsideHStylePropertyDef = _lazy_import(globals(), 'CssAWBorderInsideHStylePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.insideborders.style.cssawborderinsidehstylepropertydef', 'CssAWBorderInsideHStylePropertyDef')
    CssAWBorderInsideVStylePropertyDef = _lazy_import(globals(), 'CssAWBorderInsideVStylePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.insideborders.style.cssawborderinsidevstylepropertydef', 'CssAWBorderInsideVStylePropertyDef')
    CssAWBorderInsideHColorPropertyDef = _lazy_import(globals(), 'CssAWBorderInsideHColorPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.insideborders.color.cssawborderinsidehcolorpropertydef', 'CssAWBorderInsideHColorPropertyDef')
    CssAWBorderInsideVColorPropertyDef = _lazy_import(globals(), 'CssAWBorderInsideVColorPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.insideborders.color.cssawborderinsidevcolorpropertydef', 'CssAWBorderInsideVColorPropertyDef')
    CssAWOutlineLevelPropertyDef = _lazy_import(globals(), 'CssAWOutlineLevelPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.extensions.cssawoutlinelevelpropertydef', 'CssAWOutlineLevelPropertyDef')
    CssContentPropertyDef = _lazy_import(globals(), 'CssContentPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.csscontentpropertydef', 'CssContentPropertyDef')
    CssSrcPropertyDef = _lazy_import(globals(), 'CssSrcPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.csssrcpropertydef', 'CssSrcPropertyDef')
    CssStrokePropertyDef = _lazy_import(globals(), 'CssStrokePropertyDef', 'aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssstrokepropertydef', 'CssStrokePropertyDef')
    CssStrokeWidthPropertyDef = _lazy_import(globals(), 'CssStrokeWidthPropertyDef', 'aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssstrokewidthpropertydef', 'CssStrokeWidthPropertyDef')
    CssStrokeDasharrayPropertyDef = _lazy_import(globals(), 'CssStrokeDasharrayPropertyDef', 'aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssstrokedasharraypropertydef', 'CssStrokeDasharrayPropertyDef')
    CssStrokeMiterlimitPropertyDef = _lazy_import(globals(), 'CssStrokeMiterlimitPropertyDef', 'aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssstrokemiterlimitpropertydef', 'CssStrokeMiterlimitPropertyDef')
    CssStrokeLineCapPropertyDef = _lazy_import(globals(), 'CssStrokeLineCapPropertyDef', 'aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssstrokelinecappropertydef', 'CssStrokeLineCapPropertyDef')
    CssStrokeLineJoinPropertyDef = _lazy_import(globals(), 'CssStrokeLineJoinPropertyDef', 'aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssstrokelinejoinpropertydef', 'CssStrokeLineJoinPropertyDef')
    CssFillPropertyDef = _lazy_import(globals(), 'CssFillPropertyDef', 'aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssfillpropertydef', 'CssFillPropertyDef')
    CssFillOpacityPropertyDef = _lazy_import(globals(), 'CssFillOpacityPropertyDef', 'aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssfillopacitypropertydef', 'CssFillOpacityPropertyDef')
    CssFillRulePropertyDef = _lazy_import(globals(), 'CssFillRulePropertyDef', 'aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssfillrulepropertydef', 'CssFillRulePropertyDef')
    CssOpacityPropertyDef = _lazy_import(globals(), 'CssOpacityPropertyDef', 'aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssopacitypropertydef', 'CssOpacityPropertyDef')
    CssTextAnchorPropertyDef = _lazy_import(globals(), 'CssTextAnchorPropertyDef', 'aspose.words_foss.rw.html.css.properties.svgpropertydefs.csstextanchorpropertydef', 'CssTextAnchorPropertyDef')
    CssStrokeDashOffsetPropertyDef = _lazy_import(globals(), 'CssStrokeDashOffsetPropertyDef', 'aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssstrokedashoffsetpropertydef', 'CssStrokeDashOffsetPropertyDef')
    CssBaseLineShiftPropertyDef = _lazy_import(globals(), 'CssBaseLineShiftPropertyDef', 'aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssbaselineshiftpropertydef', 'CssBaseLineShiftPropertyDef')
    CssDominantBaseLinePropertyDef = _lazy_import(globals(), 'CssDominantBaseLinePropertyDef', 'aspose.words_foss.rw.html.css.properties.svgpropertydefs.cssdominantbaselinepropertydef', 'CssDominantBaseLinePropertyDef')
    CssMsoAnsiFontSizePropertyDef = _lazy_import(globals(), 'CssMsoAnsiFontSizePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsoansifontsizepropertydef', 'CssMsoAnsiFontSizePropertyDef')
    CssMsoAnsiFontStylePropertyDef = _lazy_import(globals(), 'CssMsoAnsiFontStylePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsoansifontstylepropertydef', 'CssMsoAnsiFontStylePropertyDef')
    CssMsoAnsiFontWeightPropertyDef = _lazy_import(globals(), 'CssMsoAnsiFontWeightPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsoansifontweightpropertydef', 'CssMsoAnsiFontWeightPropertyDef')
    CssMsoAnsiLanguagePropertyDef = _lazy_import(globals(), 'CssMsoAnsiLanguagePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsoansilanguagepropertydef', 'CssMsoAnsiLanguagePropertyDef')
    CssMsoAsciiFontFamilyPropertyDef = _lazy_import(globals(), 'CssMsoAsciiFontFamilyPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsoasciifontfamilypropertydef', 'CssMsoAsciiFontFamilyPropertyDef')
    CssMsoAsciiThemeFontPropertyDef = _lazy_import(globals(), 'CssMsoAsciiThemeFontPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsoasciithemefontpropertydef', 'CssMsoAsciiThemeFontPropertyDef')
    CssMsoBidiFontFamilyPropertyDef = _lazy_import(globals(), 'CssMsoBidiFontFamilyPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsobidifontfamilypropertydef', 'CssMsoBidiFontFamilyPropertyDef')
    CssMsoBidiFontSizePropertyDef = _lazy_import(globals(), 'CssMsoBidiFontSizePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsobidifontsizepropertydef', 'CssMsoBidiFontSizePropertyDef')
    CssMsoBidiFontStylePropertyDef = _lazy_import(globals(), 'CssMsoBidiFontStylePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsobidifontstylepropertydef', 'CssMsoBidiFontStylePropertyDef')
    CssMsoBidiFontWeightPropertyDef = _lazy_import(globals(), 'CssMsoBidiFontWeightPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsobidifontweightpropertydef', 'CssMsoBidiFontWeightPropertyDef')
    CssMsoBidiLanguagePropertyDef = _lazy_import(globals(), 'CssMsoBidiLanguagePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsobidilanguagepropertydef', 'CssMsoBidiLanguagePropertyDef')
    CssMsoBidiThemeFontPropertyDef = _lazy_import(globals(), 'CssMsoBidiThemeFontPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsobidithemefontpropertydef', 'CssMsoBidiThemeFontPropertyDef')
    CssMsoColorAltPropertyDef = _lazy_import(globals(), 'CssMsoColorAltPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsocoloraltpropertydef', 'CssMsoColorAltPropertyDef')
    CssMsoFareastFontFamilyPropertyDef = _lazy_import(globals(), 'CssMsoFareastFontFamilyPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsofareastfontfamilypropertydef', 'CssMsoFareastFontFamilyPropertyDef')
    CssMsoFareastLanguagePropertyDef = _lazy_import(globals(), 'CssMsoFareastLanguagePropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsofareastlanguagepropertydef', 'CssMsoFareastLanguagePropertyDef')
    CssMsoFareastThemeFontPropertyDef = _lazy_import(globals(), 'CssMsoFareastThemeFontPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsofareastthemefontpropertydef', 'CssMsoFareastThemeFontPropertyDef')
    CssMsoFontKerningPropertyDef = _lazy_import(globals(), 'CssMsoFontKerningPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsofontkerningpropertydef', 'CssMsoFontKerningPropertyDef')
    CssMsoHansiFontFamilyPropertyDef = _lazy_import(globals(), 'CssMsoHansiFontFamilyPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsohansifontfamilypropertydef', 'CssMsoHansiFontFamilyPropertyDef')
    CssMsoHansiThemeFontPropertyDef = _lazy_import(globals(), 'CssMsoHansiThemeFontPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsohansithemefontpropertydef', 'CssMsoHansiThemeFontPropertyDef')
    CssMsoNoProofPropertyDef = _lazy_import(globals(), 'CssMsoNoProofPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsonoproofpropertydef', 'CssMsoNoProofPropertyDef')
    CssMsoOutlineLevelPropertyDef = _lazy_import(globals(), 'CssMsoOutlineLevelPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsooutlinelevelpropertydef', 'CssMsoOutlineLevelPropertyDef')
    CssMsoPaginationPropertyDef = _lazy_import(globals(), 'CssMsoPaginationPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.mso.cssmsopaginationpropertydef', 'CssMsoPaginationPropertyDef')
    CssMsoParaMarginBottomPropertyDef = _lazy_import(globals(), 'CssMsoParaMarginBottomPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmsoparamarginbottompropertydef', 'CssMsoParaMarginBottomPropertyDef')
    CssMsoParaMarginLeftPropertyDef = _lazy_import(globals(), 'CssMsoParaMarginLeftPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmsoparamarginleftpropertydef', 'CssMsoParaMarginLeftPropertyDef')
    CssMsoParaMarginPropertyDef = _lazy_import(globals(), 'CssMsoParaMarginPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmsoparamarginpropertydef', 'CssMsoParaMarginPropertyDef')
    CssMsoParaMarginRightPropertyDef = _lazy_import(globals(), 'CssMsoParaMarginRightPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmsoparamarginrightpropertydef', 'CssMsoParaMarginRightPropertyDef')
    CssMsoParaMarginTopPropertyDef = _lazy_import(globals(), 'CssMsoParaMarginTopPropertyDef', 'aspose.words_foss.rw.html.css.properties.concretepropertydefs.margins.cssmsoparamargintoppropertydef', 'CssMsoParaMarginTopPropertyDef')


def fill_property_defs() -> None:
    from aspose.words_foss.rw.html.css.properties import csspropertydeffactory
    # background
    csspropertydeffactory.add_property_def(CssBackgroundAttachmentPropertyDef())
    csspropertydeffactory.add_property_def(CssBackgroundColorPropertyDef())
    csspropertydeffactory.add_property_def(CssBackgroundImagePropertyDef())
    csspropertydeffactory.add_property_def(CssBackgroundPositionPropertyDef())
    csspropertydeffactory.add_property_def(CssBackgroundRepeatPropertyDef())
    csspropertydeffactory.add_property_def(CssBackgroundPropertyDef())
    # margins
    csspropertydeffactory.add_property_def(CssMarginLeftPropertyDef())
    csspropertydeffactory.add_property_def(CssMarginRightPropertyDef())
    csspropertydeffactory.add_property_def(CssMarginTopPropertyDef())
    csspropertydeffactory.add_property_def(CssMarginBottomPropertyDef())
    # padding
    csspropertydeffactory.add_property_def(CssPaddingLeftPropertyDef())
    csspropertydeffactory.add_property_def(CssPaddingRightPropertyDef())
    csspropertydeffactory.add_property_def(CssPaddingTopPropertyDef())
    csspropertydeffactory.add_property_def(CssPaddingBottomPropertyDef())
    # -aw-padding-xxx properties
    csspropertydeffactory.add_property_def(CssAWPaddingTopPropertyDef())
    csspropertydeffactory.add_property_def(CssAWPaddingRightPropertyDef())
    csspropertydeffactory.add_property_def(CssAWPaddingBottomPropertyDef())
    csspropertydeffactory.add_property_def(CssAWPaddingLeftPropertyDef())
    # list-style
    csspropertydeffactory.add_property_def(CssListStyleTypePropertyDef())
    csspropertydeffactory.add_property_def(CssListStylePositionPropertyDef())
    csspropertydeffactory.add_property_def(CssListStyleImagePropertyDef())
    csspropertydeffactory.add_property_def(CssListStylePropertyDef())

    csspropertydeffactory.add_property_def(CssColorPropertyDef())
    csspropertydeffactory.add_property_def(CssDirectionPropertyDef())
    csspropertydeffactory.add_property_def(CssOrphansPropertyDef())
    csspropertydeffactory.add_property_def(CssPageBreakInsidePropertyDef())
    csspropertydeffactory.add_property_def(CssPageBreakAfterPropertyDef())
    csspropertydeffactory.add_property_def(CssPageBreakBeforePropertyDef())
    csspropertydeffactory.add_property_def(CssTextAlignPropertyDef())
    csspropertydeffactory.add_property_def(CssTextIndentPropertyDef())
    csspropertydeffactory.add_property_def(CssWidowsPropertyDef())
    csspropertydeffactory.add_property_def(CssWritingModePropertyDef())
    csspropertydeffactory.add_property_def(CssMarginPropertyDef())
    csspropertydeffactory.add_property_def(CssPaddingPropertyDef())
    csspropertydeffactory.add_property_def(CssUnicodeBidiPropertyDef())
    csspropertydeffactory.add_property_def(CssVerticalAlignPropertyDef())
    csspropertydeffactory.add_property_def(CssFloatPropertyDef())
    csspropertydeffactory.add_property_def(CssWidthPropertyDef())
    csspropertydeffactory.add_property_def(CssMinWidthPropertyDef())
    csspropertydeffactory.add_property_def(CssMaxWidthPropertyDef())
    csspropertydeffactory.add_property_def(CssClearPropertyDef())
    csspropertydeffactory.add_property_def(CssCaptionSidePropertyDef())
    csspropertydeffactory.add_property_def(CssBorderCollapsePropertyDef())
    csspropertydeffactory.add_property_def(CssHeightPropertyDef())
    csspropertydeffactory.add_property_def(CssMinHeightPropertyDef())
    csspropertydeffactory.add_property_def(CssMaxHeightPropertyDef())
    csspropertydeffactory.add_property_def(CssBorderSpacingPropertyDef())
    csspropertydeffactory.add_property_def(CssWhiteSpacePropertyDef())
    csspropertydeffactory.add_property_def(CssTransformPropertyDef())

    csspropertydeffactory.add_property_def(CssTextTransformPropertyDef())
    csspropertydeffactory.add_property_def(CssTextDecorationPropertyDef())
    csspropertydeffactory.add_property_def(CssDisplayPropertyDef())
    csspropertydeffactory.add_property_def(CssLetterSpacingPropertyDef())
    csspropertydeffactory.add_property_def(CssBoxSizingPropertyDef())
    csspropertydeffactory.add_property_def(CssVisibilityPropertyDef())
    csspropertydeffactory.add_property_def(CssRubyAlignPropertyDef())
    # @page
    csspropertydeffactory.add_property_def(CssPagePropertyDef())
    csspropertydeffactory.add_property_def(CssPageSizePropertyDef())
    # font
    csspropertydeffactory.add_property_def(CssFontSizePropertyDef())
    csspropertydeffactory.add_property_def(CssFontFamilyPropertyDef())
    csspropertydeffactory.add_property_def(CssFontWeightPropertyDef())
    csspropertydeffactory.add_property_def(CssFontStylePropertyDef())
    csspropertydeffactory.add_property_def(CssFontVariantPropertyDef())
    csspropertydeffactory.add_property_def(CssLineHeightPropertyDef())
    csspropertydeffactory.add_property_def(CssFontPropertyDef())
    # borders shorthand
    csspropertydeffactory.add_property_def(CssBorderTopPropertyDef())
    csspropertydeffactory.add_property_def(CssBorderRightPropertyDef())
    csspropertydeffactory.add_property_def(CssBorderBottomPropertyDef())
    csspropertydeffactory.add_property_def(CssBorderLeftPropertyDef())
    # 'border' shorthand property should be placed in mShorthandPropertyDefList after border-(top|right|bottom|left) properties.
    # See CssBorderPropertyDef.ReduceByShorthand for details.
    csspropertydeffactory.add_property_def(CssBorderPropertyDef())
    # border widths
    csspropertydeffactory.add_property_def(CssBorderWidthPropertyDef())
    csspropertydeffactory.add_property_def(CssBorderTopWidthPropertyDef())
    csspropertydeffactory.add_property_def(CssBorderRightWidthPropertyDef())
    csspropertydeffactory.add_property_def(CssBorderBottomWidthPropertyDef())
    csspropertydeffactory.add_property_def(CssBorderLeftWidthPropertyDef())
    # border colors
    csspropertydeffactory.add_property_def(CssBorderColorPropertyDef())
    csspropertydeffactory.add_property_def(CssBorderTopColorPropertyDef())
    csspropertydeffactory.add_property_def(CssBorderRightColorPropertyDef())
    csspropertydeffactory.add_property_def(CssBorderBottomColorPropertyDef())
    csspropertydeffactory.add_property_def(CssBorderLeftColorPropertyDef())
    # border styles
    csspropertydeffactory.add_property_def(CssBorderStylePropertyDef())
    csspropertydeffactory.add_property_def(CssBorderTopStylePropertyDef())
    csspropertydeffactory.add_property_def(CssBorderRightStylePropertyDef())
    csspropertydeffactory.add_property_def(CssBorderBottomStylePropertyDef())
    csspropertydeffactory.add_property_def(CssBorderLeftStylePropertyDef())
    # -aw-borders shorthand
    csspropertydeffactory.add_property_def(CssAWBorderTopPropertyDef())
    csspropertydeffactory.add_property_def(CssAWBorderRightPropertyDef())
    csspropertydeffactory.add_property_def(CssAWBorderBottomPropertyDef())
    csspropertydeffactory.add_property_def(CssAWBorderLeftPropertyDef())
    # '-aw-border' shorthand property should be placed in mShorthandPropertyDefList after -aw-border-(top|right|bottom|left) properties.
    # See CssAWBorderPropertyDef.ReduceByShorthand for details.
    csspropertydeffactory.add_property_def(CssAWBorderPropertyDef())
    # -aw-border widths
    csspropertydeffactory.add_property_def(CssAWBorderWidthPropertyDef())
    csspropertydeffactory.add_property_def(CssAWBorderTopWidthPropertyDef())
    csspropertydeffactory.add_property_def(CssAWBorderRightWidthPropertyDef())
    csspropertydeffactory.add_property_def(CssAWBorderBottomWidthPropertyDef())
    csspropertydeffactory.add_property_def(CssAWBorderLeftWidthPropertyDef())
    # -aw-border styles
    csspropertydeffactory.add_property_def(CssAWBorderStylePropertyDef())
    csspropertydeffactory.add_property_def(CssAWBorderTopStylePropertyDef())
    csspropertydeffactory.add_property_def(CssAWBorderRightStylePropertyDef())
    csspropertydeffactory.add_property_def(CssAWBorderBottomStylePropertyDef())
    csspropertydeffactory.add_property_def(CssAWBorderLeftStylePropertyDef())
    # -aw-border colors
    csspropertydeffactory.add_property_def(CssAWBorderColorPropertyDef())
    csspropertydeffactory.add_property_def(CssAWBorderTopColorPropertyDef())
    csspropertydeffactory.add_property_def(CssAWBorderRightColorPropertyDef())
    csspropertydeffactory.add_property_def(CssAWBorderBottomColorPropertyDef())
    csspropertydeffactory.add_property_def(CssAWBorderLeftColorPropertyDef())
    # -aw-border-insideH, -aw-border-insideV shorthand
    csspropertydeffactory.add_property_def(CssAWBorderInsideHPropertyDef())
    csspropertydeffactory.add_property_def(CssAWBorderInsideVPropertyDef())
    # -aw-border-inside widths
    csspropertydeffactory.add_property_def(CssAWBorderInsideHWidthPropertyDef())
    csspropertydeffactory.add_property_def(CssAWBorderInsideVWidthPropertyDef())
    # -aw-border-inside styles
    csspropertydeffactory.add_property_def(CssAWBorderInsideHStylePropertyDef())
    csspropertydeffactory.add_property_def(CssAWBorderInsideVStylePropertyDef())
    # -aw-border-inside colors
    csspropertydeffactory.add_property_def(CssAWBorderInsideHColorPropertyDef())
    csspropertydeffactory.add_property_def(CssAWBorderInsideVColorPropertyDef())

    csspropertydeffactory.add_property_def(CssAWOutlineLevelPropertyDef())

    csspropertydeffactory.add_property_def(CssContentPropertyDef())

    # The "src" property of the @font-face rule.
    csspropertydeffactory.add_property_def(CssSrcPropertyDef())

    # SVG
    csspropertydeffactory.add_property_def(CssStrokePropertyDef())
    csspropertydeffactory.add_property_def(CssStrokeWidthPropertyDef())
    csspropertydeffactory.add_property_def(CssStrokeDasharrayPropertyDef())
    csspropertydeffactory.add_property_def(CssStrokeMiterlimitPropertyDef())
    csspropertydeffactory.add_property_def(CssStrokeLineCapPropertyDef())
    csspropertydeffactory.add_property_def(CssStrokeLineJoinPropertyDef())
    csspropertydeffactory.add_property_def(CssFillPropertyDef())
    csspropertydeffactory.add_property_def(CssFillOpacityPropertyDef())
    csspropertydeffactory.add_property_def(CssFillRulePropertyDef())
    csspropertydeffactory.add_property_def(CssOpacityPropertyDef())
    csspropertydeffactory.add_property_def(CssTextAnchorPropertyDef())
    csspropertydeffactory.add_property_def(CssStrokeDashOffsetPropertyDef())
    csspropertydeffactory.add_property_def(CssBaseLineShiftPropertyDef())
    csspropertydeffactory.add_property_def(CssDominantBaseLinePropertyDef())

    # MSO
    csspropertydeffactory.add_property_def(CssMsoAnsiFontSizePropertyDef())
    csspropertydeffactory.add_property_def(CssMsoAnsiFontStylePropertyDef())
    csspropertydeffactory.add_property_def(CssMsoAnsiFontWeightPropertyDef())
    csspropertydeffactory.add_property_def(CssMsoAnsiLanguagePropertyDef())
    csspropertydeffactory.add_property_def(CssMsoAsciiFontFamilyPropertyDef())
    csspropertydeffactory.add_property_def(CssMsoAsciiThemeFontPropertyDef())
    csspropertydeffactory.add_property_def(CssMsoBidiFontFamilyPropertyDef())
    csspropertydeffactory.add_property_def(CssMsoBidiFontSizePropertyDef())
    csspropertydeffactory.add_property_def(CssMsoBidiFontStylePropertyDef())
    csspropertydeffactory.add_property_def(CssMsoBidiFontWeightPropertyDef())
    csspropertydeffactory.add_property_def(CssMsoBidiLanguagePropertyDef())
    csspropertydeffactory.add_property_def(CssMsoBidiThemeFontPropertyDef())
    csspropertydeffactory.add_property_def(CssMsoColorAltPropertyDef())
    csspropertydeffactory.add_property_def(CssMsoFareastFontFamilyPropertyDef())
    csspropertydeffactory.add_property_def(CssMsoFareastLanguagePropertyDef())
    csspropertydeffactory.add_property_def(CssMsoFareastThemeFontPropertyDef())
    csspropertydeffactory.add_property_def(CssMsoFontKerningPropertyDef())
    csspropertydeffactory.add_property_def(CssMsoHansiFontFamilyPropertyDef())
    csspropertydeffactory.add_property_def(CssMsoHansiThemeFontPropertyDef())
    csspropertydeffactory.add_property_def(CssMsoNoProofPropertyDef())
    csspropertydeffactory.add_property_def(CssMsoOutlineLevelPropertyDef())
    csspropertydeffactory.add_property_def(CssMsoPaginationPropertyDef())
    csspropertydeffactory.add_property_def(CssMsoParaMarginBottomPropertyDef())
    csspropertydeffactory.add_property_def(CssMsoParaMarginLeftPropertyDef())
    csspropertydeffactory.add_property_def(CssMsoParaMarginPropertyDef())
    csspropertydeffactory.add_property_def(CssMsoParaMarginRightPropertyDef())
    csspropertydeffactory.add_property_def(CssMsoParaMarginTopPropertyDef())
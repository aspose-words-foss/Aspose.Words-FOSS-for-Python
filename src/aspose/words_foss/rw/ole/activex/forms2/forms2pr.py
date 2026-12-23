from __future__ import annotations

from aspose.words_foss.model.formatting.attrcollection import AttrCollection
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.activex.forms2 import forms2attr
    from aspose.words_foss.rw.ole.activex.forms2.types import formflags
    from aspose.words_foss.rw.ole.activex.forms2.types import cycle
    from aspose.words_foss.rw.ole.activex.forms2.types import siteflag
    from aspose.words_foss.rw.ole.activex.forms2.types import clickcontrolmode
    from aspose.words_foss.rw.ole.activex.forms2.types import dblclickcontrolmode
    from aspose.words_foss.rw.ole.activex.forms2.types import designextenderflag
    from aspose.words_foss.rw.ole.activex.forms2.types import formorientation
    from aspose.words_foss.rw.ole.activex.forms2.types import matchentry
    from aspose.words_foss.rw.ole.activex.forms2.types import showdropbuttonwhen
    from aspose.words_foss.rw.ole.activex.forms2.types import dropbuttonstyle
    from aspose.words_foss.rw.ole.activex.forms2.types import scrollbars
    from aspose.words_foss.rw.ole.activex.forms2.types import liststyle
    from aspose.words_foss.rw.ole.activex.forms2.types import multiselect
    from aspose.words_foss.rw.ole.activex.forms2.types import mousepointer
    from aspose.words_foss.rw.ole.activex.forms2.types import picturesizemode
    from aspose.words_foss.rw.ole.activex.forms2.types import picturealignment
    from aspose.words_foss.rw.ole.activex.forms2.types import pictureposition
    from aspose.words_foss.rw.ole.activex.forms2.types import paragraphalign
    from aspose.words_foss.rw.ole.activex.forms2.types import fonteffects
    from aspose.words_foss.rw.ole.activex.forms2.types import specialeffect
    from aspose.words_foss.rw.ole.activex.forms2.types import taborientation
    from aspose.words_foss.rw.ole.activex.forms2.types import tabstyle
    from aspose.words_foss.rw.ole.activex.forms2.types import transitioneffect
    from aspose.words_foss.rw.ole.activex.forms2.types import proportionalthumb
    from aspose.words_foss.rw.ole.activex.forms2.types import borderstyle
    from aspose.words_foss.rw.ole.activex.forms2.types import olecolor
    from aspose.words_foss.rw.ole.activex.forms2.types import olesize
    from aspose.words_foss.rw.ole.activex.forms2.types import oleposition
    from aspose.words_foss.rw.ole.activex.forms2.types import variouspropertiesbits
else:
    forms2attr = _lazy_import(globals(), 'forms2attr', 'aspose.words_foss.rw.ole.activex.forms2', 'forms2attr')
    formflags = _lazy_import(globals(), 'formflags', 'aspose.words_foss.rw.ole.activex.forms2.types', 'formflags')
    cycle = _lazy_import(globals(), 'cycle', 'aspose.words_foss.rw.ole.activex.forms2.types', 'cycle')
    siteflag = _lazy_import(globals(), 'siteflag', 'aspose.words_foss.rw.ole.activex.forms2.types', 'siteflag')
    clickcontrolmode = _lazy_import(globals(), 'clickcontrolmode', 'aspose.words_foss.rw.ole.activex.forms2.types', 'clickcontrolmode')
    dblclickcontrolmode = _lazy_import(globals(), 'dblclickcontrolmode', 'aspose.words_foss.rw.ole.activex.forms2.types', 'dblclickcontrolmode')
    designextenderflag = _lazy_import(globals(), 'designextenderflag', 'aspose.words_foss.rw.ole.activex.forms2.types', 'designextenderflag')
    formorientation = _lazy_import(globals(), 'formorientation', 'aspose.words_foss.rw.ole.activex.forms2.types', 'formorientation')
    matchentry = _lazy_import(globals(), 'matchentry', 'aspose.words_foss.rw.ole.activex.forms2.types', 'matchentry')
    showdropbuttonwhen = _lazy_import(globals(), 'showdropbuttonwhen', 'aspose.words_foss.rw.ole.activex.forms2.types', 'showdropbuttonwhen')
    dropbuttonstyle = _lazy_import(globals(), 'dropbuttonstyle', 'aspose.words_foss.rw.ole.activex.forms2.types', 'dropbuttonstyle')
    scrollbars = _lazy_import(globals(), 'scrollbars', 'aspose.words_foss.rw.ole.activex.forms2.types', 'scrollbars')
    liststyle = _lazy_import(globals(), 'liststyle', 'aspose.words_foss.rw.ole.activex.forms2.types', 'liststyle')
    multiselect = _lazy_import(globals(), 'multiselect', 'aspose.words_foss.rw.ole.activex.forms2.types', 'multiselect')
    mousepointer = _lazy_import(globals(), 'mousepointer', 'aspose.words_foss.rw.ole.activex.forms2.types', 'mousepointer')
    picturesizemode = _lazy_import(globals(), 'picturesizemode', 'aspose.words_foss.rw.ole.activex.forms2.types', 'picturesizemode')
    picturealignment = _lazy_import(globals(), 'picturealignment', 'aspose.words_foss.rw.ole.activex.forms2.types', 'picturealignment')
    pictureposition = _lazy_import(globals(), 'pictureposition', 'aspose.words_foss.rw.ole.activex.forms2.types', 'pictureposition')
    paragraphalign = _lazy_import(globals(), 'paragraphalign', 'aspose.words_foss.rw.ole.activex.forms2.types', 'paragraphalign')
    fonteffects = _lazy_import(globals(), 'fonteffects', 'aspose.words_foss.rw.ole.activex.forms2.types', 'fonteffects')
    specialeffect = _lazy_import(globals(), 'specialeffect', 'aspose.words_foss.rw.ole.activex.forms2.types', 'specialeffect')
    taborientation = _lazy_import(globals(), 'taborientation', 'aspose.words_foss.rw.ole.activex.forms2.types', 'taborientation')
    tabstyle = _lazy_import(globals(), 'tabstyle', 'aspose.words_foss.rw.ole.activex.forms2.types', 'tabstyle')
    transitioneffect = _lazy_import(globals(), 'transitioneffect', 'aspose.words_foss.rw.ole.activex.forms2.types', 'transitioneffect')
    proportionalthumb = _lazy_import(globals(), 'proportionalthumb', 'aspose.words_foss.rw.ole.activex.forms2.types', 'proportionalthumb')
    borderstyle = _lazy_import(globals(), 'borderstyle', 'aspose.words_foss.rw.ole.activex.forms2.types', 'borderstyle')
    olecolor = _lazy_import(globals(), 'olecolor', 'aspose.words_foss.rw.ole.activex.forms2.types', 'olecolor')
    olesize = _lazy_import(globals(), 'olesize', 'aspose.words_foss.rw.ole.activex.forms2.types', 'olesize')
    oleposition = _lazy_import(globals(), 'oleposition', 'aspose.words_foss.rw.ole.activex.forms2.types', 'oleposition')
    variouspropertiesbits = _lazy_import(globals(), 'variouspropertiesbits', 'aspose.words_foss.rw.ole.activex.forms2.types', 'variouspropertiesbits')


class Forms2Pr(AttrCollection):
    __defaults: Forms2Pr

    @classmethod
    def _static_init(cls) -> None:
        cls.__defaults = Forms2Pr()
        defaults = cls.__defaults

        defaults.add(forms2attr.BooleanProperties, formflags.FormFlags.Enabled)
        defaults.add(forms2attr.ClsidCacheIndex, 0x7FFF)
        defaults.add(forms2attr.Cycle, cycle.Cycle.AllForms)
        defaults.add(forms2attr.ObjectStreamSize, 0)
        defaults.add(forms2attr.MaxLength, 0)

        defaults.add(forms2attr.ID, 0)
        defaults.add(forms2attr.HelpContextID, 0)
        defaults.add(forms2attr.TabIndex, -1)
        defaults.add(forms2attr.GroupID, 0x00)
        defaults.add(forms2attr.NextAvailableID, 0x00)
        defaults.add(forms2attr.MultiRow, False)
        defaults.add(
            forms2attr.BitFlagsSite,
            siteflag.SiteFlag.TabStop
            | siteflag.SiteFlag.Visible
            | siteflag.SiteFlag.Streamed
            | siteflag.SiteFlag.AutoSize,
        )

        defaults.add(forms2attr.ListIndex, -1)

        defaults.add(forms2attr.TabOrienation, taborientation.TabOrientation.Top)
        defaults.add(forms2attr.TabStyle, tabstyle.TabStyle.Tabs)
        defaults.add(forms2attr.TabFixedWidth, 0)
        defaults.add(forms2attr.TabsAllocated, 0)
        defaults.add(forms2attr.TabData, 0)

        defaults.add(forms2attr.PageCount, -1)
        defaults.add(forms2attr.Flags, True)
        defaults.add(forms2attr.TransitionEffect, transitioneffect.TransitionEffect.None_)
        defaults.add(forms2attr.TransitionPeriod, 0)
        defaults.add(forms2attr.GridX, 0)
        defaults.add(forms2attr.GridY, 0)
        defaults.add(
            forms2attr.ClickControlMode,
            clickcontrolmode.ClickControlMode.InsertionPoint,
        )
        defaults.add(
            forms2attr.DblClickControlMode,
            dblclickcontrolmode.DblClickControlMode.SelectText,
        )
        defaults.add(
            forms2attr.BitFlagsDX,
            designextenderflag.DesignExtenderFlag.InheritDesign
            | designextenderflag.DesignExtenderFlag.InheritShowToolbox
            | designextenderflag.DesignExtenderFlag.InheritShowGrid
            | designextenderflag.DesignExtenderFlag.InheritSnapToGrid
            | designextenderflag.DesignExtenderFlag.InheritGridX
            | designextenderflag.DesignExtenderFlag.InheritGridY
            | designextenderflag.DesignExtenderFlag.InheritClickControl
            | designextenderflag.DesignExtenderFlag.InheritDblClickControl
            | designextenderflag.DesignExtenderFlag.InheritShowInvisible
            | designextenderflag.DesignExtenderFlag.InheritShowTooltips
            | designextenderflag.DesignExtenderFlag.InheritLayoutImmediate,
        )

        defaults.add(forms2attr.Min, 0)
        defaults.add(forms2attr.Max, 100)
        defaults.add(forms2attr.Position, 0)

        defaults.add(forms2attr.PrevEnabled, 0x01)
        defaults.add(forms2attr.NextEnabled, 0x01)
        defaults.add(forms2attr.SmallChange, 0x01)
        defaults.add(forms2attr.LargeChange, 0x01)
        defaults.add(
            forms2attr.ProportionalThumb,
            proportionalthumb.ProportionalThumb.Proportional,
        )

        defaults.add(forms2attr.Orientation, formorientation.FormOrientation.Auto)
        defaults.add(forms2attr.MatchEntry, matchentry.MatchEntry.None_)
        defaults.add(
            forms2attr.ShowDropButtonWhen,
            showdropbuttonwhen.ShowDropButtonWhen.Never,
        )
        defaults.add(forms2attr.DropButtonStyle, dropbuttonstyle.DropButtonStyle.Arrow)
        defaults.add(forms2attr.ScrollBars, scrollbars.ScrollBars.None_)

        defaults.add(forms2attr.ListWidth, 0x00)
        defaults.add(forms2attr.ListStyle, liststyle.ListStyle.Plain)
        defaults.add(forms2attr.MultiSelect, multiselect.MultiSelect.Single)
        defaults.add(forms2attr.BoundColumn, 0x01)
        defaults.add(forms2attr.TextColumn, 0xFFFF)
        defaults.add(forms2attr.ColumnCount, 0x01)
        defaults.add(forms2attr.ListRows, 0x08)
        defaults.add(forms2attr.ColumnInfo, 0x00)

        defaults.add(forms2attr.PasswordChar, 0x00)

        defaults.add(forms2attr.Delay, 0x00000032)

        defaults.add(forms2attr.MousePointer, mousepointer.MousePointer.Default)
        defaults.add(forms2attr.MouseIcon, None)

        defaults.add(forms2attr.Caption, "")
        defaults.add(forms2attr.Value, "")
        defaults.add(forms2attr.GroupName, "")
        defaults.add(forms2attr.Name, "")
        defaults.add(forms2attr.Tag, "")
        defaults.add(forms2attr.Tooltips, "")
        defaults.add(forms2attr.RuntimeLicKey, "")
        defaults.add(forms2attr.ControlSource, "")
        defaults.add(forms2attr.RowSource, "")

        defaults.add(forms2attr.Font, None)

        defaults.add(forms2attr.Picture, None)
        defaults.add(forms2attr.PictureSizeMode, picturesizemode.PictureSizeMode.Clip)
        defaults.add(forms2attr.PictureAlignment, picturealignment.PictureAlignment.Center)
        defaults.add(
            forms2attr.PicturePosition,
            pictureposition.PicturePosition.AboveCenter,
        )
        defaults.add(forms2attr.PictureTiling, False)
        defaults.add(forms2attr.AutoSize, False)

        defaults.add(forms2attr.Zoom, 100)
        defaults.add(forms2attr.ShapeCookie, 0x00)
        defaults.add(forms2attr.DrawBuffer, 0x00)

        defaults.add(forms2attr.DisplayStyle, 0x01)

        defaults.add(forms2attr.LogicalSize, olesize.OleSize(4000, 3000))
        defaults.add(forms2attr.ScrollPosition, oleposition.OlePosition(0, 0))
        defaults.add(forms2attr.SitePosition, oleposition.OlePosition(0, 0))

        defaults.add(forms2attr.FontName, "MS Sans Serif")
        defaults.add(forms2attr.FontHeight, 160)
        defaults.add(forms2attr.FontWeight, 400)
        defaults.add(forms2attr.FontCharSet, 0x01)
        defaults.add(forms2attr.FontEffects, fonteffects.FontEffects.None_)
        defaults.add(forms2attr.FontPitchAndFamily, 0x00)
        defaults.add(forms2attr.ParagraphAlign, paragraphalign.ParagraphAlign.Left)

        defaults.add(forms2attr.TakeFocusOnClick, True)

        defaults.add(forms2attr.Accelerator, '\x00')

        # The following defaults are different for various controls, so they can be overridden in concrete control.
        defaults.add(forms2attr.BackgroundColor, olecolor.OleColor.from_raw(0x8000000F))
        defaults.add(forms2attr.ForegroundColor, olecolor.OleColor.from_raw(0x80000012))
        defaults.add(
            forms2attr.VariousPropertyBits,
            variouspropertiesbits.VariousPropertiesBits.Reserved1
            | variouspropertiesbits.VariousPropertiesBits.Enabled
            | variouspropertiesbits.VariousPropertiesBits.BackStyle
            | variouspropertiesbits.VariousPropertiesBits.Reserved2,
        )
        defaults.add(forms2attr.BorderColor, olecolor.OleColor.from_raw(0x80000006))
        defaults.add(forms2attr.BorderStyle, borderstyle.BorderStyle.None_)
        defaults.add(forms2attr.SpecialEffect, specialeffect.SpecialEffect.Flat)
        defaults.add(forms2attr.Size, olesize.OleSize(0, 0))

    def get_defaults(self) -> AttrCollection:
        return Forms2Pr.__defaults


Forms2Pr._static_init()
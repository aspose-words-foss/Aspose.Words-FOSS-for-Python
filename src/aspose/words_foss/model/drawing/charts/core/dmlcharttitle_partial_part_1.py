from __future__ import annotations

import copy
import math
from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlluminancemodulation import DmlLuminanceModulation
from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlluminanceoffset import DmlLuminanceOffset
from aspose.words_foss.model.drawing.core.dml.colors.dmlschemecolor import DmlSchemeColor
from aspose.words_foss.model.drawing.core.dml.fills.dmlsolidfill import DmlSolidFill
from aspose.words_foss.model.themes.themecolor import ThemeColor
from aspose.words_foss.model.text.underline import Underline
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx import DmlChartTx
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr import DmlChartTxPr
    from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraph import DmlParagraph
    from aspose.words_foss.model.drawing.core.dml.text.dmlrun import DmlRun
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties import DmlRunProperties
    from aspose.words_foss.model.drawing.core.dml.text.dmltextanchoringtype import DmlTextAnchoringType
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbody import DmlTextBody
    from aspose.words_foss.model.drawing.core.dml.common.dmltextpoints import DmlTextPoints
    from aspose.words_foss.model.drawing.core.dml.text.dmltextstrike import DmlTextStrike
    from dotnet.exceptions import ArgumentOutOfRangeException
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    DmlChartTx = _lazy_import(globals(), 'DmlChartTx', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx', 'DmlChartTx')
    DmlChartTxPr = _lazy_import(globals(), 'DmlChartTxPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxpr', 'DmlChartTxPr')
    DmlExtensionListSource = _lazy_import(globals(), 'DmlExtensionListSource', 'aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource', 'DmlExtensionListSource')
    DmlParagraph = _lazy_import(globals(), 'DmlParagraph', 'aspose.words_foss.model.drawing.core.dml.text.dmlparagraph', 'DmlParagraph')
    DmlRun = _lazy_import(globals(), 'DmlRun', 'aspose.words_foss.model.drawing.core.dml.text.dmlrun', 'DmlRun')
    DmlRunProperties = _lazy_import(globals(), 'DmlRunProperties', 'aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties', 'DmlRunProperties')
    DmlTextAnchoringType = _lazy_import(globals(), 'DmlTextAnchoringType', 'aspose.words_foss.model.drawing.core.dml.text.dmltextanchoringtype', 'DmlTextAnchoringType')
    DmlTextBody = _lazy_import(globals(), 'DmlTextBody', 'aspose.words_foss.model.drawing.core.dml.text.dmltextbody', 'DmlTextBody')
    DmlTextPoints = _lazy_import(globals(), 'DmlTextPoints', 'aspose.words_foss.model.drawing.core.dml.common.dmltextpoints', 'DmlTextPoints')
    DmlTextStrike = _lazy_import(globals(), 'DmlTextStrike', 'aspose.words_foss.model.drawing.core.dml.text.dmltextstrike', 'DmlTextStrike')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartmanuallayout import DmlChartManualLayout
    from aspose.words_foss.model.drawing.charts.core.dmlcharttitle import DmlChartTitle
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties import DmlTextBodyProperties
    from aspose.words_foss.model.drawing.shapetextorientation import ShapeTextOrientation


class DmlChartTitle_partial_part_1:

    @property
    def body_pr(self) -> DmlTextBodyProperties:
        tx = self.tx
        if tx is not None and tx.rich_text is not None:
            return tx.rich_text.properties

        return self.tx_pr.body_pr

    @property
    def body_pr_for_update(self) -> DmlTextBodyProperties:
        tx = self.tx
        if tx is not None and tx.rich_text is not None:
            return tx.rich_text.properties

        tx_pr = self.tx_pr
        tx_pr.ensure_body_pr_exists()
        return tx_pr.body_pr

    def clone(self) -> DmlChartTitle:
        lhs = copy.copy(self)

        self.copy_complex_properties_to(lhs)

        return lhs

    @property
    def collection_tx_pr(self) -> DmlChartTxPr:
        return None

    def copy_complex_properties_to(self, destination: DmlChartTitle) -> None:
        if self._DmlChartTitle__sp_pr is not None:
            destination._DmlChartTitle__sp_pr = self._DmlChartTitle__sp_pr.clone()

        if self._DmlChartTitle__tx is not None:
            destination._DmlChartTitle__tx = self._DmlChartTitle__tx.clone()

        if self._DmlChartTitle__tx_pr is not None:
            destination._DmlChartTitle__tx_pr = self._DmlChartTitle__tx_pr.clone()

        if self._DmlChartTitle__layout is not None:
            destination._DmlChartTitle__layout = self._DmlChartTitle__layout.clone()

        if self._DmlChartTitle__extensions is not None:
            destination._DmlChartTitle__extensions = DmlExtensionListSource.clone_extensions(
                self._DmlChartTitle__extensions
            )

    def create_empty_reach_tx(self) -> DmlTextBody:
        # Create new empty chart text.
        text_body = DmlTextBody()

        # Assign existing TxPr to preserve text formatting.
        if self._DmlChartTitle__tx_pr is not None and not self._DmlChartTitle__tx_pr.body_pr.is_empty:
            text_body.properties = self._DmlChartTitle__tx_pr.body_pr.clone()

        # There is an issue with Word 2016 charts if these properties are not set.
        if self.is_chart_ex:
            self.set_title_anchor(text_body.properties)

        run_properties = self.font_run_properties_source.general_run_properties
        if run_properties is None or run_properties.is_empty:
            tx_pr = self.tx_pr
            run_properties = tx_pr.run_pr if not tx_pr.is_empty else self.get_default_run_properties()

        paragraph = DmlParagraph(None, None)

        paragraph.properties.has_default_run_properties = True
        paragraph.properties.default_run_properties = run_properties.clone()

        run = DmlRun()
        paragraph.add_element(run)
        text_body.add_paragraph(paragraph)

        return text_body

    def ensure_initialized(self) -> None:
        if self._DmlChartTitle__tx is not None or len(self.tx_pr.paragraphs) > 0:
            return

        self.tx_pr.ensure_paragraph_exists()
        first_props = self.tx_pr.first_paragraph.properties
        first_props.default_run_properties = self.get_default_run_properties()
        first_props.has_default_run_properties = True
        self._DmlChartTitle__title_holder.chart_space.apply_chart_style(
            self.tx_pr, self._DmlChartTitle__title_holder.style_item
        )

    def ensure_tx_minimum(self) -> None:
        if self._DmlChartTitle__tx is None:
            self._DmlChartTitle__tx = DmlChartTx()

        if self._DmlChartTitle__tx.rich_text is None:
            self._DmlChartTitle__tx.rich_text = self.create_empty_reach_tx()

    @property
    def extensions(self) -> StringToObjDictionary[DmlExtension]:
        return self._DmlChartTitle__extensions

    @extensions.setter
    def extensions(self, value: StringToObjDictionary[DmlExtension]) -> None:
        self._DmlChartTitle__extensions = value

    def fetch_special_default_run_property_value(self, key: int) -> object:
        if key == fontattr.Size:
            return convertutilcore.point_to_half_point(self._DmlChartTitle__title_holder.default_font_size)

        if key == fontattr.Bold and not self.is_chart_ex:
            return AttrBoolEx.True_

        return None

    def generate_item_text(self) -> str:
        return self._DmlChartTitle__title_holder.default_title_text

    def get_default_run_properties(self) -> DmlRunProperties:
        if self._DmlChartTitle__title_holder.chart_space.dml_chart_style is None:
            run_properties = DmlRunProperties()
            run_properties.font_size = DmlTextPoints.from_points(
                self._DmlChartTitle__title_holder.default_displayed_font_size
            )
            run_properties.bold = False
            run_properties.italics = False
            run_properties.underline = Underline.None_
            run_properties.strikethrough = DmlTextStrike.No
            run_properties.kerning = DmlTextPoints(0 if self.is_chart_ex else 1200)
            run_properties.spacing = DmlTextPoints(0)
            run_properties.baseline = 0.0

            scheme_color = DmlSchemeColor(ThemeColor.Text1)
            l_mod = DmlLuminanceModulation()
            l_mod.value = 0.65
            l_off = DmlLuminanceOffset()
            l_off.value = 0.35
            scheme_color.color_modifiers.append(l_mod)
            scheme_color.color_modifiers.append(l_off)
            run_properties.fill = DmlSolidFill(scheme_color)

            return run_properties
        else:
            tx_pr = DmlChartTxPr()
            self._DmlChartTitle__title_holder.chart_space.apply_chart_style(
                tx_pr, self._DmlChartTitle__title_holder.style_item
            )
            return tx_pr.run_pr

    @staticmethod
    def get_first_element_properties(textBody: DmlTextBody) -> DmlRunProperties:
        for paragraph in textBody.paragraphs:
            for element in paragraph.elements:
                return element.run_properties

        if len(textBody.paragraphs) == 0:
            raise ArgumentOutOfRangeException()
        return textBody.paragraphs[0].end_paragraph_run_properties

    def get_relative_property_value(self, key: int, value: object) -> object:
        if value is not None and (key == fontattr.Size or key == fontattr.SizeBi):
            return self._DmlChartTitle__title_holder.get_relative_font_size(int(value))
        else:
            return value

    @property
    def is_chart_ex(self) -> bool:
        return self._DmlChartTitle__title_holder.chart_space.is_chart_ex

    @property
    def is_fill_supported(self) -> bool:
        return True

    @property
    def item_tx(self) -> DmlChartTx:
        return self.tx

    @property
    def item_tx_pr(self) -> DmlChartTxPr:
        return self.tx_pr

    @item_tx_pr.setter
    def item_tx_pr(self, value: DmlChartTxPr) -> None:
        self._DmlChartTitle__tx_pr = value

    @property
    def layout(self) -> DmlChartManualLayout:
        return self._DmlChartTitle__layout

    @layout.setter
    def layout(self, value: DmlChartManualLayout) -> None:
        self._DmlChartTitle__layout = value

    def materialize_sp_pr(self) -> None:
        # Do nothing for a title.
        pass

    @property
    def orientation(self) -> ShapeTextOrientation:
        return self.body_pr.text_orientation

    @orientation.setter
    def orientation(self, value: ShapeTextOrientation) -> None:
        self.body_pr_for_update.text_orientation = value

    @property
    def rotation(self) -> int:
        degrees = self.body_pr.rotation.value_in_degrees
        if math.isnan(degrees):
            return 0
        if math.isinf(degrees):
            return 2147483647 if degrees > 0 else -2147483648
        return max(-2147483648, min(2147483647, round(degrees)))

    @rotation.setter
    def rotation(self, value: int) -> None:
        self.body_pr_for_update.rotation = DmlAngle.from_degrees(value)

    @staticmethod
    def set_title_anchor(textBodyProperties: DmlTextBodyProperties) -> None:
        textBodyProperties.anchor = DmlTextAnchoringType.Center
        textBodyProperties.anchor_center = True

    @property
    def show(self) -> bool:
        return not self._DmlChartTitle__title_holder.title_deleted

    @property
    def text(self) -> str:
        if self.tx is None:
            return self._DmlChartTitle__title_holder.default_title_text
        return self.tx.get_text()

    @text.setter
    def text(self, value: str) -> None:
        # If no text is specified, the auto generated title will be shown.
        if not stringutil.has_chars(value):
            if self._DmlChartTitle__tx is None and (
                self._DmlChartTitle__tx_pr is None or self._DmlChartTitle__tx_pr.is_empty
            ):
                return

            # Keep the existing text format: just set the default title text.
            value = self._DmlChartTitle__title_holder.default_title_text

        self.ensure_tx_minimum()

        # Get properties of the first run or of paragraph end if there are no runs.
        run_properties = self.get_first_element_properties(self.tx.rich_text)

        # Remove all dml paragraphs except first one, to preserve formatting.
        paragraphs = self.tx.rich_text.paragraphs
        while len(paragraphs) != 1:
            del paragraphs[len(paragraphs) - 1]

        first_para = paragraphs[0]
        first_para.elements.clear()

        run = DmlRun(run_properties.clone())
        first_para.add_element(run)

        self.tx.str_ref = None
        run.text = value

    @property
    def tx(self) -> DmlChartTx:
        return self._DmlChartTitle__tx

    @tx.setter
    def tx(self, value: DmlChartTx) -> None:
        self._DmlChartTitle__tx = value

    @property
    def tx_pr(self) -> DmlChartTxPr:
        if self._DmlChartTitle__tx_pr is None:
            self._DmlChartTitle__tx_pr = DmlChartTxPr()

        return self._DmlChartTitle__tx_pr
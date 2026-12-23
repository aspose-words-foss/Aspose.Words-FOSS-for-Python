from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.foundation.common import randomutil
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs import DmlChartDataLabelAttrs
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx import DmlChartTx
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxtype import DmlChartTxType
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.core.dml import dmlextensionuri
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraph import DmlParagraph
    from aspose.words_foss.model.drawing.core.dml.text.dmlparagraphtextelementbase import DmlParagraphTextElementBase
    from aspose.words_foss.model.drawing.core.dml.text.dmlrun import DmlRun
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunpropertiesids import DmlRunPropertiesIds
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbody import DmlTextBody
    from aspose.words_foss.model.drawing.core.dml.text.dmltextfield import DmlTextField
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    randomutil = _lazy_import(globals(), 'randomutil', 'aspose.foundation.common', 'randomutil')
    DmlChartDataLabelAttrs = _lazy_import(globals(), 'DmlChartDataLabelAttrs', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelattrs', 'DmlChartDataLabelAttrs')
    DmlChartTx = _lazy_import(globals(), 'DmlChartTx', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttx', 'DmlChartTx')
    DmlChartTxType = _lazy_import(globals(), 'DmlChartTxType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlcharttxtype', 'DmlChartTxType')
    DmlExtension = _lazy_import(globals(), 'DmlExtension', 'aspose.words_foss.model.drawing.core.dml.dmlextension', 'DmlExtension')
    dmlextensionuri = _lazy_import(globals(), 'dmlextensionuri', 'aspose.words_foss.model.drawing.core.dml', 'dmlextensionuri')
    DmlParagraph = _lazy_import(globals(), 'DmlParagraph', 'aspose.words_foss.model.drawing.core.dml.text.dmlparagraph', 'DmlParagraph')
    DmlRun = _lazy_import(globals(), 'DmlRun', 'aspose.words_foss.model.drawing.core.dml.text.dmlrun', 'DmlRun')
    DmlRunPropertiesIds = _lazy_import(globals(), 'DmlRunPropertiesIds', 'aspose.words_foss.model.drawing.core.dml.text.dmlrunpropertiesids', 'DmlRunPropertiesIds')
    DmlTextBody = _lazy_import(globals(), 'DmlTextBody', 'aspose.words_foss.model.drawing.core.dml.text.dmltextbody', 'DmlTextBody')
    DmlTextField = _lazy_import(globals(), 'DmlTextField', 'aspose.words_foss.model.drawing.core.dml.text.dmltextfield', 'DmlTextField')


class DmlChartDataLabelPr_partial_part_1:
    @staticmethod
    def add_dml_field(paragraph: DmlParagraph, type: str, text: str, separator: str) -> None:
        if len(paragraph.elements) > 0:
            run = DmlRun()
            run.set_paragraph(paragraph)
            paragraph.elements.append(run)
            run.text = separator

        field = DmlTextField()
        field.set_paragraph(paragraph)
        paragraph.elements.append(field)

        field.type_ = type
        field.text = text
        field.id = randomutil.new_guid(len(paragraph.elements))

    def check_tx_run(self, elements: list[DmlParagraphTextElementBase], runIndex: int, expectedFieldType: str, expectedFieldText: str, separator: str) -> bool:
        if len(elements) <= runIndex:
            return False

        # Only the first field has no separator before it. Subsequent ones have.
        if runIndex > 0:
            run = elements[runIndex]
            if (
                not isinstance(run, DmlRun)
                or self.has_run_properties(run)
                or run.text != separator
            ):
                return False

            runIndex += 1
            if len(elements) <= runIndex:
                return False

        field = elements[runIndex]
        return (
            isinstance(field, DmlTextField)
            and field.type_ == expectedFieldType
            and field.text == expectedFieldText
            and not self.has_run_properties(field)
        )

    def create_unique_id_extension_if_none(self) -> None:
        extensions = self.get_or_create_extensions()
        extension = DmlExtension.get_or_create_extension(extensions, dmlextensionuri.UniqueId)

        if extension.data_label_id in (None, "", "00000000-0000-0000-0000-000000000000"):
            index = self.get_property(DmlChartDataLabelAttrs.Idx)
            if index is None:
                index = 0

            extension.data_label_id = randomutil.new_guid(52731 + int(index))

    def expand_parent_extension_properties(self, attributes: list[DmlChartDataLabelAttrs]) -> None:
        for attribute in attributes:
            if self.get_extension_property(attribute) is None:
                parent_value = self.get_property(attribute)
                if parent_value is not None:
                    self.set_extension_property(attribute, parent_value)

    def generate_tx(self, isCategoryAbscissa: bool) -> None:
        from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelpr import DmlChartDataLabelPr

        if self.get_direct_property(DmlChartDataLabelAttrs.Tx) is not None:
            return

        tx = DmlChartTx()
        self.set_property(DmlChartDataLabelAttrs.Tx, tx)

        reach_text = DmlTextBody()
        tx.rich_text = reach_text

        tx_pr = self.get_property(DmlChartDataLabelAttrs.TxPr)
        if tx_pr is not None:
            reach_text.properties = tx_pr.body_pr.clone()
            reach_text.text_list_styles = tx_pr.lst_style.clone()
            if len(tx_pr.paragraphs) > 0:
                reach_text.paragraphs.append(tx_pr.paragraphs[0].clone())

        if len(reach_text.paragraphs) == 0:
            reach_text.paragraphs.append(DmlParagraph())

        paragraph = reach_text.paragraphs[0]

        separator = self.get_property(DmlChartDataLabelAttrs.Separator)
        separator = ("" if separator is None else str(separator)) + " "

        if self.get_property(DmlChartDataLabelAttrs.ShowDataLabelsRange):
            self.add_dml_field(
                paragraph,
                DmlChartDataLabelPr._DmlChartDataLabelPr__cell_range_field_type,
                DmlChartDataLabelPr._DmlChartDataLabelPr__cell_range_field_code,
                separator,
            )

        if self.get_property(DmlChartDataLabelAttrs.ShowSerName):
            self.add_dml_field(
                paragraph,
                DmlChartDataLabelPr._DmlChartDataLabelPr__series_field_type,
                DmlChartDataLabelPr._DmlChartDataLabelPr__series_field_code,
                separator,
            )

        if self.get_property(DmlChartDataLabelAttrs.ShowCatName):
            if isCategoryAbscissa:
                self.add_dml_field(
                    paragraph,
                    DmlChartDataLabelPr._DmlChartDataLabelPr__category_field_type,
                    DmlChartDataLabelPr._DmlChartDataLabelPr__category_field_code,
                    separator,
                )
            else:
                self.add_dml_field(
                    paragraph,
                    DmlChartDataLabelPr._DmlChartDataLabelPr__x_value_field_type,
                    DmlChartDataLabelPr._DmlChartDataLabelPr__x_value_field_code,
                    separator,
                )

        if self.get_property(DmlChartDataLabelAttrs.ShowVal):
            self.add_dml_field(
                paragraph,
                DmlChartDataLabelPr._DmlChartDataLabelPr__value_field_type,
                DmlChartDataLabelPr._DmlChartDataLabelPr__value_field_code,
                separator,
            )

        if self.get_property(DmlChartDataLabelAttrs.ShowBubbleSize):
            self.add_dml_field(
                paragraph,
                DmlChartDataLabelPr._DmlChartDataLabelPr__bubble_size_field_type,
                DmlChartDataLabelPr._DmlChartDataLabelPr__bubble_size_field_code,
                separator,
            )

        if self.get_property(DmlChartDataLabelAttrs.ShowPercent):
            self.add_dml_field(
                paragraph,
                DmlChartDataLabelPr._DmlChartDataLabelPr__percentage_field_type,
                DmlChartDataLabelPr._DmlChartDataLabelPr__percentage_field_code,
                separator,
            )

    def get_extension_property(self, attr: DmlChartDataLabelAttrs) -> object:
        extension_properties = self._DmlChartDataLabelPr__property_bag.extension_properties
        if extension_properties is None:
            return None
        return extension_properties.get_direct_property(int(attr))

    @property
    def has_non_default_formatting(self) -> bool:
        from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelpr import DmlChartDataLabelPr

        property_bag = self._DmlChartDataLabelPr__property_bag
        attributes_to_ignore = IntList()

        attributes_to_ignore.add(int(DmlChartDataLabelAttrs.Idx))  # ignore since each label has such property defined
        attributes_to_ignore.add(int(DmlChartDataLabelAttrs.Tx))  # checked separately below
        attributes_to_ignore.add(int(DmlChartDataLabelAttrs.Extensions))  # checked separately below

        # Ignore empty leader lines properties.
        leader_lines = self.get_direct_property(DmlChartDataLabelAttrs.LeaderLines)
        if leader_lines is not None and leader_lines.is_empty:
            attributes_to_ignore.add(int(DmlChartDataLabelAttrs.LeaderLines))

        # Ignore empty SpPr properties.
        sp_pr = self.get_direct_property(DmlChartDataLabelAttrs.SpPr)
        if sp_pr is not None and sp_pr.is_empty:
            attributes_to_ignore.add(int(DmlChartDataLabelAttrs.SpPr))

        # Ignore empty TxPr properties.
        tx_pr = self.get_direct_property(DmlChartDataLabelAttrs.TxPr)
        if tx_pr is not None and tx_pr.is_empty:
            attributes_to_ignore.add(int(DmlChartDataLabelAttrs.TxPr))

        if property_bag.has_non_default_formatting(attributes_to_ignore.to_array(), None):
            return True

        # If ShowDataLabelsRange is ON, MS Word generates and writes Tx object with fields for each ShowXXX
        # property set to On. Let's recognize such Tx values and treat as default formatting.
        tx = self.get_direct_property(DmlChartDataLabelAttrs.Tx)
        if tx is not None:
            # It seems Word generates Tx only if ShowDataLabelsRange is On.
            if not self.get_property(DmlChartDataLabelAttrs.ShowDataLabelsRange):
                return True

            # If Tx is defined in parent, this Tx may override it, at this case the collection has non-default
            # formatting.
            parent_tx = property_bag.parent_bag_provider.parent_bag.get_direct_property(int(DmlChartDataLabelAttrs.Tx))
            if parent_tx is not None and tx is not parent_tx:  # Equals checks references only.
                return True

            if not self.is_default_tx(tx):
                return True

        extension_properties = property_bag.extension_properties
        parent_extension_properties = property_bag.parent_bag_provider.parent_bag.extension_properties
        if (
            extension_properties is not None
            and extension_properties.has_non_default_formatting(
                DmlChartDataLabelPr._DmlChartDataLabelPr__extension_attributes_to_ignore,
                parent_extension_properties,
            )
        ):
            return True

        extensions = self.get_direct_property(DmlChartDataLabelAttrs.Extensions)
        if extensions is not None:
            for uri in extensions.keys:
                # Ignore UniqueId since it seems it has no any useful information.
                # Ignore DataLabels since it is mPropertyBag.ExtensionProperties: already compared.
                # If another extension exists, just consider that the extensions are different (no way to
                # compare them now).
                if (
                    not stringutil.equals_ordinal_ignore_case(uri, dmlextensionuri.DataLabels)
                    and not stringutil.equals_ordinal_ignore_case(uri, dmlextensionuri.UniqueId)
                ):
                    return True

        return False

    @staticmethod
    def has_run_properties(element: DmlParagraphTextElementBase) -> bool:
        properties = element.run_properties
        return (
            (properties.effects is not None and properties.effects.count > 0)
            or (properties.extensions is not None and properties.extensions.count > 0)
            # Word may write these properties into chart XML, let's just ignore them for now.
            or properties.has_non_default_formatting(
                [int(DmlRunPropertiesIds.Baseline), int(DmlRunPropertiesIds.Language)]
            )
            or not mathutil.are_equal(properties.baseline, 0)
        )

    def is_default_tx(self, tx: DmlChartTx) -> bool:
        from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartdatalabelpr import DmlChartDataLabelPr

        reach_text = tx.rich_text
        if (
            tx.tx_type != DmlChartTxType.RichText
            or tx.str_ref is not None
            or tx.formula is not None
            or not reach_text.properties.is_empty
            or not reach_text.text_list_styles.is_empty
            or len(reach_text.paragraphs) != 1
        ):
            return False

        separator = self.get_property(DmlChartDataLabelAttrs.Separator)
        separator = ("" if separator is None else str(separator)) + " "
        paragraph = reach_text.paragraphs[0]
        run_index = 0

        if self.get_property(DmlChartDataLabelAttrs.ShowDataLabelsRange):
            if not self.check_tx_run(
                paragraph.elements,
                run_index,
                DmlChartDataLabelPr._DmlChartDataLabelPr__cell_range_field_type,
                DmlChartDataLabelPr._DmlChartDataLabelPr__cell_range_field_code,
                separator,
            ):
                return False
            run_index += (1 if run_index == 0 else 2)

        if self.get_property(DmlChartDataLabelAttrs.ShowSerName):
            if not self.check_tx_run(
                paragraph.elements,
                run_index,
                DmlChartDataLabelPr._DmlChartDataLabelPr__series_field_type,
                DmlChartDataLabelPr._DmlChartDataLabelPr__series_field_code,
                separator,
            ):
                return False
            run_index += (1 if run_index == 0 else 2)

        if self.get_property(DmlChartDataLabelAttrs.ShowCatName):
            if not self.check_tx_run(
                paragraph.elements,
                run_index,
                DmlChartDataLabelPr._DmlChartDataLabelPr__x_value_field_type,
                DmlChartDataLabelPr._DmlChartDataLabelPr__x_value_field_code,
                separator,
            ) and not self.check_tx_run(
                paragraph.elements,
                run_index,
                DmlChartDataLabelPr._DmlChartDataLabelPr__category_field_type,
                DmlChartDataLabelPr._DmlChartDataLabelPr__category_field_code,
                separator,
            ):
                return False
            run_index += (1 if run_index == 0 else 2)

        if self.get_property(DmlChartDataLabelAttrs.ShowVal):
            if not self.check_tx_run(
                paragraph.elements,
                run_index,
                DmlChartDataLabelPr._DmlChartDataLabelPr__value_field_type,
                DmlChartDataLabelPr._DmlChartDataLabelPr__value_field_code,
                separator,
            ):
                return False
            run_index += (1 if run_index == 0 else 2)

        if self.get_property(DmlChartDataLabelAttrs.ShowBubbleSize):
            if not self.check_tx_run(
                paragraph.elements,
                run_index,
                DmlChartDataLabelPr._DmlChartDataLabelPr__bubble_size_field_type,
                DmlChartDataLabelPr._DmlChartDataLabelPr__bubble_size_field_code,
                separator,
            ):
                return False
            run_index += (1 if run_index == 0 else 2)

        if self.get_property(DmlChartDataLabelAttrs.ShowPercent):
            if not self.check_tx_run(
                paragraph.elements,
                run_index,
                DmlChartDataLabelPr._DmlChartDataLabelPr__percentage_field_type,
                DmlChartDataLabelPr._DmlChartDataLabelPr__percentage_field_code,
                separator,
            ):
                return False
            run_index += (1 if run_index == 0 else 2)

        return len(paragraph.elements) == run_index

    def set_extension_property(self, attr: DmlChartDataLabelAttrs, value: object) -> None:
        self.create_extension_property_bag_if_none()
        self._DmlChartDataLabelPr__property_bag.extension_properties.set_property(int(attr), value)
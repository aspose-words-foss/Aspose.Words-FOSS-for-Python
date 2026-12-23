from __future__ import annotations

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.tables.preferredwidth import PreferredWidth
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.reader.commonborder.bordersinfo import BordersInfo
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.rw.html.reader.commonborder.paragraphborderspair import ParagraphBordersPair
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    ParagraphBordersPair = _lazy_import(globals(), 'ParagraphBordersPair', 'aspose.words_foss.rw.html.reader.commonborder.paragraphborderspair', 'ParagraphBordersPair')


class CommonBorderContainer:

    def __init__(self, parentContainer: CommonBorderContainer, borders: BordersInfo) -> None:

        self.__parent: CommonBorderContainer = parentContainer
        self.__container_borders: BordersInfo = borders
        self.__paragraph_borders_pairs: list[ParagraphBordersPair] = []
        self.__first_table: Table = None
        self.__first_table_borders: BordersInfo = None
        self.__is_multiple_tables_added: bool = False

    def add(self, node: CompositeNode, borders: BordersInfo) -> None:
        current_container: CommonBorderContainer | None = self

        # Find a parent with borders.
        while current_container is not None and not current_container.__container_borders.has_padding_or_visible_borders:
            current_container = current_container.__parent

        # If there is a parent with borders, add the node there.
        if current_container is not None:
            if isinstance(node, Paragraph):
                current_container.add_paragraph(node, borders)
            elif isinstance(node, Table):
                current_container.add_table(node, borders)

    def add_paragraph(self, paragraph: Paragraph, borders: BordersInfo) -> None:

        if self.__first_table is not None:
            return

        paragraph_borders_pair = ParagraphBordersPair(paragraph, borders)

        index = 0
        while index < len(self.__paragraph_borders_pairs):
            current_pair = self.__paragraph_borders_pairs[index]
            if current_pair.Paragraph is paragraph_borders_pair.Paragraph:
                break
            index += 1

        if index < len(self.__paragraph_borders_pairs):
            # Due to logic of DocumentBuilder and HtmlCommonBorderResolver
            # last added paragraph will have actual information about borders.
            self.__paragraph_borders_pairs.pop(index)
        self.__paragraph_borders_pairs.append(paragraph_borders_pair)

    def add_table(self, table: Table, borders: BordersInfo) -> None:

        if self.__first_table is None:
            self.__first_table = table
            self.__first_table_borders = borders
        elif not self.__is_multiple_tables_added and not table.is_ancestor_node(self.__first_table):
            self.__is_multiple_tables_added = True

    def apply_common_border_for_multiple_paragraphs_if_needed(self) -> None:
        # Here, if container borders are invisible, the container element has only padding declarations. The following
        # code is designed to work with visible common borders so we just exit.
        if not self.__container_borders.is_visible:
            return

        count = self.paragraphs_count
        first_para = self.get_paragraph(0)
        first_para_borders = self.get_para_borders(0)

        # AW paragraph border to text distance and after\before spacing are converted into CSS padding property during
        # HTML export. We need to find the common paragraph borders saved in HTML and to restore the original border
        # properties during HTML import. We ignore common HTML borders that cannot be represented in AW.
        # Please see CssParagraphWriter.PaddingsToCss(...) function to find how common borders are exported into HTML.
        last_para_borders = self.get_para_borders(count - 1)
        has_common_horizontal_border = first_para_borders.Bottom.is_visible
        common_top_distance_from_text = first_para_borders.Top.padding
        common_bottom_distance_from_text = last_para_borders.Bottom.padding
        common_space_after = (first_para_borders.Bottom.padding - common_top_distance_from_text
                              if has_common_horizontal_border
                              else first_para_borders.Bottom.padding)
        common_horizontal_border = first_para_borders.Bottom if has_common_horizontal_border else None

        is_common_border_representable = True
        # There are should be no other nodes between the paragraphs.
        for i in range(count):
            if i != count - 1 and self.get_paragraph(i).next_non_annotation_sibling is not self.get_paragraph(i + 1):
                is_common_border_representable = False
                break

        if not is_common_border_representable:
            return

        # All paragraphs should belong to the same list and list level.
        for i in range(1, count):
            para = self.get_paragraph(i)
            if (para.list_format.list_id != first_para.list_format.list_id or
                    para.list_format.list_level_number_original != first_para.list_format.list_level_number_original):
                is_common_border_representable = False
                break

        for i in range(count):
            para_borders = self.get_para_borders(i)

            # Ignore common border if an inner paragraph has own border.
            if para_borders.Top.is_visible or para_borders.Right.is_visible or para_borders.Left.is_visible:
                is_common_border_representable = False
                break

            # There is no reason to compare the first paragraph borders with itself.
            if i == 0:
                continue

            # Ignore common border if we cannot emulate horizontal border correctly.
            if (i != count - 1 and has_common_horizontal_border and
                    (not para_borders.Bottom.is_visible or
                     common_horizontal_border.line_style != para_borders.Bottom.line_style)):
                is_common_border_representable = False
                break

            para_padding_top = para_borders.Top.padding
            para_padding_bottom = para_borders.Bottom.padding
            if i == count - 1:
                if has_common_horizontal_border and not mathutil.are_equal(para_padding_top, common_top_distance_from_text):
                    is_common_border_representable = False
                if not mathutil.are_equal(para_padding_bottom, common_bottom_distance_from_text):
                    is_common_border_representable = False
            else:
                if not has_common_horizontal_border:
                    if not mathutil.are_equal(para_padding_bottom, common_space_after):
                        is_common_border_representable = False
                else:
                    if not mathutil.are_equal(para_padding_top, common_top_distance_from_text):
                        is_common_border_representable = False
                    if not mathutil.are_equal(para_padding_bottom, common_space_after + common_top_distance_from_text):
                        is_common_border_representable = False

            if not is_common_border_representable:
                break

        if not is_common_border_representable:
            return

        for i in range(count):
            pf = self.get_paragraph(i).paragraph_format

            if has_common_horizontal_border:
                common_horizontal_border.apply_border_properties_to(pf.borders.horizontal)
                pf.borders.horizontal.set_distance_from_text_safe(common_top_distance_from_text)

            self.__container_borders.apply_border_properties_to(pf.borders)
            pf.borders.top.set_distance_from_text_safe(common_top_distance_from_text)
            pf.borders.bottom.set_distance_from_text_safe(common_bottom_distance_from_text)

    def apply_common_border_for_single_paragraph_if_needed(self) -> None:
        # We copy container borders to paragraph 'as is' if there is one inner paragraph in the container.
        first_para = self.get_paragraph(0)

        first_para_borders = self.get_para_borders(0)

        # WORDSNET-19178 Do not apply the common border to an empty paragraph after multiple tables.
        # However, we should apply borders single empty paragraphs inside conatiners with borders.
        if not first_para_borders.is_visible and (
                first_para.get_child_nodes(NodeType.Any, False).count > 0 or not self.__is_multiple_tables_added):
            # Note that container borders can be invisible here. In that case we apply only padding values to the child
            # paragraph.
            self.__container_borders.apply_border_properties_to(first_para.paragraph_format.borders)
            self.__container_borders.apply_padding_to(first_para.paragraph_format.borders)

        # WORDSNET-11086 A div element around a single paragraph may be a special div we have created during export
        # to hold paragraph's border and shading in case the paragraph has a hanging indent. Such paragraphs may also be
        # enclosed in a div with common paragraph borders so they should be reprocessed at a higher level.
        if self.__parent is not None:
            self.__parent.add(first_para, self.__container_borders)

    def apply_common_border_for_single_table_if_needed(self) -> None:
        # Here, if container borders are invisible, the container element has only padding declarations. We don't apply
        # padding to child tables so we just exit.
        if not self.__container_borders.is_visible:
            return

        # For proper output apply container's borders only to tables with "width:100%" style.
        if not self.__first_table.preferred_width.equals(PreferredWidth.from_percent(100)):
            return

        # Due to logic of DocumentBuilder and HtmlCommonBorderResolver
        # sometimes one paragraph is added even if container doesn't contain any.
        if self.paragraphs_count > 0 and self.get_paragraph(0).first_run is not None:
            return

        if not self.__first_table_borders.is_visible:
            for i in range(self.__first_table.rows.count):
                self.__container_borders.apply_border_properties_to(self.__first_table.rows[i].row_format.borders)

    def apply_common_border_if_needed(self) -> None:
        # Nothing to apply if the current container doesn't have visible borders.
        if not self.__container_borders.has_padding_or_visible_borders:
            return

        if self.__first_table is None and len(self.__paragraph_borders_pairs) == 0:
            return

        if self.__first_table is not None and not self.__is_multiple_tables_added:
            self.apply_common_border_for_single_table_if_needed()
        elif len(self.__paragraph_borders_pairs) == 1:
            self.apply_common_border_for_single_paragraph_if_needed()
        else:
            self.apply_common_border_for_multiple_paragraphs_if_needed()

    def get_para_borders(self, index: int) -> BordersInfo:
        if not (0 <= index < len(self.__paragraph_borders_pairs)):
            raise ArgumentOutOfRangeException()
        return self.__paragraph_borders_pairs[index].Borders

    def get_paragraph(self, index: int) -> Paragraph:
        if not (0 <= index < len(self.__paragraph_borders_pairs)):
            raise ArgumentOutOfRangeException()
        return self.__paragraph_borders_pairs[index].Paragraph

    @property
    def paragraphs_count(self) -> int:
        return len(self.__paragraph_borders_pairs)
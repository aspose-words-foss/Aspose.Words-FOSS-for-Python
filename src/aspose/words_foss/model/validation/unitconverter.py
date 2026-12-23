from __future__ import annotations

from typing import overload

from aspose.words_foss.model.sections.body import Body
from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.sections.headerfooter import HeaderFooter
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.formatting.iparaattrsource import IParaAttrSource
    from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
    from aspose.words_foss.model.text.linespacingrule import LineSpacingRule
    from aspose.words_foss.model.nodes.nodecollection import NodeCollection
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.sections.sectionlayoutmode import SectionLayoutMode
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.document.visitoraction import VisitorAction
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text import inlinehelper
    from aspose.words_foss.model.formatting import paraattr
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    IInline = _lazy_import(globals(), 'IInline', 'aspose.words_foss.model.text.iinline', 'IInline')
    LineSpacingRule = _lazy_import(globals(), 'LineSpacingRule', 'aspose.words_foss.model.text.linespacingrule', 'LineSpacingRule')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    SectionLayoutMode = _lazy_import(globals(), 'SectionLayoutMode', 'aspose.words_foss.model.sections.sectionlayoutmode', 'SectionLayoutMode')
    VisitorAction = _lazy_import(globals(), 'VisitorAction', 'aspose.words_foss.model.document.visitoraction', 'VisitorAction')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    inlinehelper = _lazy_import(globals(), 'inlinehelper', 'aspose.words_foss.model.text', 'inlinehelper')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')


class UnitConverter(DocumentVisitor):
    __default_twips_per_line: int = 12
    __unit_keys: list[int] = [1205, 1225, 1155, 1165, 1175]

    def __init__(self) -> None:
        super().__init__()
        self.__twips_per_line_unit: int = convertutilcore.point_to_twip(self.__default_twips_per_line)
        self.__twips_per_character_unit: int = 100

    @staticmethod
    def apply_hanging_to_left_indent(paraPr: ParaPr, firstLineIndent: int) -> None:
        # Note that LeftIndent must be updated before FirstLineIndent update.
        if firstLineIndent < 0:
            # It seems that Word ignores 0 value.
            has_left_indent_units = int(paraPr.fetch_attr(paraattr.LeftIndentUnits)) != 0

            # If there is no left indent units then left indent twips was not updated.
            left_indent = paraPr.left_indent if has_left_indent_units else 0
            paraPr.set_attr(paraattr.LeftIndent, left_indent + (-firstLineIndent))

    @staticmethod
    def get_inherited_value_safe(paraAttrSource: IParaAttrSource, key: int) -> object:
        val: object = None
        try:
            val = paraAttrSource.fetch_inherited_para_attr(key)
        except Exception:
            # Do nothing.
            pass

        return val

    @staticmethod
    def get_twips_key(unitsKey: int) -> int:
        if unitsKey == paraattr.SpaceBeforeUnits:
            return paraattr.SpaceBefore
        if unitsKey == paraattr.SpaceAfterUnits:
            return paraattr.SpaceAfter
        if unitsKey == paraattr.RightIndentUnits:
            return paraattr.RightIndent
        if unitsKey == paraattr.LeftIndentUnits:
            return paraattr.LeftIndent
        if unitsKey == paraattr.FirstLineIndentUnits:
            return paraattr.FirstLineIndent

        raise InvalidOperationException("Unexpected key value.")

    @staticmethod
    def get_twips_per_character_unit(doc: Document) -> int:
        # Character unit is Normal style font size.
        # Do not modify style collection to avoid side effects.
        style_normal = doc.styles.get_by_sti(StyleIdentifier.Normal, False)

        font_size = (
            int(style_normal.get_font_attr(fontattr.Size, True))
            if style_normal is not None
            else int(RunPr.fetch_default_attr(fontattr.Size))
        )

        # Font size is half points, hence divide by 2 (C# division truncates toward zero).
        twips = convertutilcore.point_to_twip(font_size)
        return twips // 2 if twips >= 0 else -((-twips) // 2)

    @overload
    def update_twips_from_units(self, style: Style, /) -> None: ...
    @overload
    def update_twips_from_units(self, para: Paragraph, unitsKey: int, /) -> bool: ...
    @overload
    def update_twips_from_units(self, runAttrSource: IRunAttrSource, paraPr: ParaPr, childNodes: NodeCollection, unitsKey: int, /) -> bool: ...
    def update_twips_from_units(self, style: Style | Paragraph | IRunAttrSource, unitsKey: int | ParaPr = ..., childNodes: NodeCollection = ..., unitsKey_4: int = ..., /) -> None | bool:
        if unitsKey_4 is not Ellipsis:
            # Four-argument form: UpdateTwipsFromUnits(IRunAttrSource, ParaPr, NodeCollection, int).
            run_attr_source = style
            para_pr = unitsKey
            child_nodes = childNodes
            units_key = unitsKey_4

            twips_key = self.get_twips_key(units_key)

            val = para_pr[units_key]

            # WORDSNET-27416 Spacing attributes are not updated from units because of inherited spacing presence.
            if para_pr.line_spacing_rule == LineSpacingRule.Exactly and (
                (units_key == paraattr.SpaceBeforeUnits and para_pr.space_before > 0)
                or (units_key == paraattr.SpaceAfterUnits and para_pr.space_after > 0)
            ):
                return False

            if val is None:
                return False

            units = int(val)

            # It seems that Word ignores 0 value for paragraphs.
            if units == 0 and isinstance(run_attr_source, Paragraph):
                return False

            # twips per unit.
            tpu = 0

            if units_key == paraattr.SpaceBeforeUnits or units_key == paraattr.SpaceAfterUnits:
                tpu = self.__twips_per_line_unit
            elif units_key == paraattr.RightIndentUnits or units_key == paraattr.LeftIndentUnits:
                tpu = self.__twips_per_character_unit
            elif units_key == paraattr.FirstLineIndentUnits:
                # Start with paragraph break size for empty paragraph case.
                tpu = int(inlinehelper.fetch_attr(run_attr_source, fontattr.Size)) * 10

                if child_nodes is not None:
                    for node in child_nodes:
                        inline = node if isinstance(node, IInline) else None

                        if inline is not None:
                            # Scale/Spacing are not taken into account here (WORDSNET-19367).
                            tpu = int(inlinehelper.fetch_attr(inline, fontattr.Size)) * 10
                            break

            # Math.Round rounds half to even; the cast to int saturates.
            twips = min(max(round(float(units) / 100 * tpu), -2147483648), 2147483647)
            para_pr.set_attr(twips_key, twips)

            return True

        if unitsKey is Ellipsis:
            # Style form: UpdateTwipsFromUnits(Style).
            for key in self.__unit_keys:
                twip_key = self.get_twips_key(key)

                if style.para_pr.contains_key(twip_key):
                    continue

                self.update_twips_from_units(style, style.para_pr, None, key)

                # AM. Found strange MS Word logic.
                # It removes inherited value for styles after indent calculation, at for FirstLineIndent.
                if key == paraattr.FirstLineIndentUnits:
                    inh_value = self.get_inherited_value_safe(style, paraattr.FirstLineIndent)

                    if inh_value == style.para_pr[paraattr.FirstLineIndent]:
                        style.para_pr.remove(paraattr.FirstLineIndent)

            return None

        # Paragraph form: UpdateTwipsFromUnits(Paragraph, int).
        para = style
        return self.update_twips_from_units(
            para,
            para.para_pr,
            para.get_child_nodes(NodeType.Any, False),
            unitsKey,
        )

    def visit_body_start(self, body: Body) -> VisitorAction:
        grid_type = body.parent_section.sect_pr.grid_type

        # If document uses "document grid" feature line unit size is specified by LinePitch section property.
        # Otherwise, line unit size is 12 pt.
        self.__twips_per_line_unit = (
            convertutilcore.point_to_twip(self.__default_twips_per_line)
            if grid_type == SectionLayoutMode.Default
            else body.parent_section.sect_pr.line_pitch
        )

        return VisitorAction.Continue

    def visit_document_start(self, doc: Document) -> VisitorAction:
        # WORDSNET-28431 Update indents from characters units in styles.
        for style in doc.styles:
            self.update_twips_from_units(style)

        self.__twips_per_character_unit = self.get_twips_per_character_unit(doc)
        return VisitorAction.Continue

    def visit_header_footer_start(self, headerFooter: HeaderFooter) -> VisitorAction:
        # WORDSNET-26551 Word always uses default value for header/footer content.
        self.__twips_per_line_unit = convertutilcore.point_to_twip(self.__default_twips_per_line)

        return VisitorAction.Continue

    def visit_paragraph_start(self, para: Paragraph) -> VisitorAction:
        self.update_twips_from_units(para, paraattr.SpaceBeforeUnits)
        self.update_twips_from_units(para, paraattr.SpaceAfterUnits)
        self.update_twips_from_units(para, paraattr.RightIndentUnits)

        left_updated = self.update_twips_from_units(para, paraattr.LeftIndentUnits)
        first_line_updated = self.update_twips_from_units(para, paraattr.FirstLineIndentUnits)

        # WORDSNET-19909 Update left indent using hanging even if "FirstLineIndentUnits" is not specified.
        if first_line_updated or left_updated:
            self.apply_hanging_to_left_indent(
                para.para_pr,
                int(para.fetch_para_attr(paraattr.FirstLineIndent)),
            )

        return VisitorAction.Continue